import { useMemo, useRef, useEffect } from "react";
import * as THREE from "three";
import { useFrame, useThree } from "@react-three/fiber";
import grassVertexShader from "../shaders/vertex.glsl";
import grassFragmentShader from "../shaders/fragment.glsl";
import { useControls } from "leva";

// Reused while building blade matrices at startup, so we never create one per blade
const dummy = new THREE.Object3D();

// Metres of slack on the LOD boundary, so patches sitting on it stop flip-flopping
const LOD_HYSTERESIS = 1;

export const InstancedGrass = ({ count = 200000, fieldSize = 60, grassScale = 0.8, LODDistance = 20, patchSize = 4, lowDetailSegments = 3 }) => {
  const patchRefs = useRef([]);
  const { camera, clock } = useThree();
  const halfWidth = 0.06;
  const height = 1;
  const taper = 0.005;

  const { tipColor, baseColor, fogColor, showLowDetail, blendLOD, applyFog } = useControls({
    showLowDetail: false,
    blendLOD: true,
    applyFog: false,
    tipColor: "#c8be9c",
    baseColor: "#404709",
    fogColor: "#e6ebef",
  });

  // Grass geometry generator
  const createGrassGeometry = (segments) => {
    const positions = [];

    for (let i = 0; i < segments - 1; i++) {
      const y0 = (i / segments) * height;
      const y1 = ((i + 1) / segments) * height;

      positions.push(
        -halfWidth + taper * i, y0, 0,
        halfWidth - taper * i, y0, 0,
        -halfWidth + taper * (i + 1), y1, 0,

        -halfWidth + taper * (i + 1), y1, 0,
        halfWidth - taper * i, y0, 0,
        halfWidth - taper * (i + 1), y1, 0
      );
    }

    // tip triangle
    positions.push(
      -halfWidth + taper * (segments - 1), ((segments - 1) / segments) * height, 0,
      halfWidth - taper * (segments - 1), ((segments - 1) / segments) * height, 0,
      0, height, 0
    );

    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(positions), 3));
    geo.computeVertexNormals();
    return geo;
  };

  // A patch swaps on the distance to its CENTRE, so its nearest blade can be up to half a
  // patch closer. Finishing the blend before that point keeps the swap invisible.
  // A patch swaps on the distance to its CENTRE, so the nearest blade of a patch that has
  // just gone low can be half a patch DIAGONAL closer than LODDistance. Blades must be
  // fully blended by then, or a low patch sits next to an unblended high one. That margin
  // is the only thing costing us range, and it shrinks with patchSize - not LODDistance.
  const lodFadeEnd = Math.max(LODDistance - patchSize * Math.SQRT1_2, 1);
  const lodFadeStart = lodFadeEnd * 0.75;

  const highDetailGeo = useMemo(() => createGrassGeometry(7), []);
  const lowDetailGeo = useMemo(() => createGrassGeometry(lowDetailSegments), [lowDetailSegments]);

  const material = useMemo(() => {
    return new THREE.ShaderMaterial({
      vertexShader: grassVertexShader,
      fragmentShader: grassFragmentShader,
      uniforms: {
        uFrequency: { value: new THREE.Vector2(5, 5) },
        uTime: { value: 0 },
        uSpeed: { value: 3 },
        uTipColor: { value: new THREE.Color(tipColor) },
        uBaseColor: { value: new THREE.Color(baseColor) },
        uFogColor: { value: new THREE.Color(fogColor) },
        uApplyFog: { value: 1 },
        uHalfWidth: { value: halfWidth },
        uBladeHeight: { value: height },
        uLODFadeStart: { value: lodFadeStart },
        uLODFadeEnd: { value: lodFadeEnd },
        uBlendLOD: { value: 1 },
        uLowSegments: { value: lowDetailSegments },
        uTaper: { value: taper },
      },
      side: THREE.DoubleSide,
    });
  }, []);

  // Debug material: flags which patches are drawing low detail blades
  const testMat = useMemo(() => {
    return new THREE.MeshStandardMaterial({
      color: "#ff0000",
      side: THREE.DoubleSide,
      transparent: true,
      opacity: 0.5,
    });
  }, []);

  // Update uTime each frame
  useFrame(() => {
    material.uniforms.uTime.value = clock.getElapsedTime();
  });

  // Update colors from Leva controls
  useEffect(() => {
    if (material) {
      material.uniforms.uTipColor.value.set(tipColor);
      material.uniforms.uBaseColor.value.set(baseColor);
      material.uniforms.uFogColor.value.set(fogColor);
      material.uniforms.uApplyFog.value = applyFog ? 1 : 0;
      material.uniforms.uBlendLOD.value = blendLOD ? 1 : 0;
      material.uniforms.uLODFadeStart.value = lodFadeStart;
      material.uniforms.uLODFadeEnd.value = lodFadeEnd;
      material.uniforms.uLowSegments.value = lowDetailSegments;
    }
  }, [tipColor, baseColor, fogColor, applyFog, blendLOD,
      lodFadeStart, lodFadeEnd, lowDetailSegments, material]);

  // Split the field into square patches. Each patch owns its blades, generated once.
  const patches = useMemo(() => {
    const patchesPerSide = Math.ceil(fieldSize / patchSize);
    const bladesPerPatch = Math.floor(count / (patchesPerSide * patchesPerSide));
    const fieldStart = -fieldSize / 2;
    const list = [];

    for (let row = 0; row < patchesPerSide; row++) {
      for (let column = 0; column < patchesPerSide; column++) {
        const centerX = fieldStart + (column + 0.5) * patchSize;
        const centerZ = fieldStart + (row + 0.5) * patchSize;
        const matrices = new Float32Array(bladesPerPatch * 16);

        for (let i = 0; i < bladesPerPatch; i++) {
          dummy.position.set(
            centerX + (Math.random() - 0.5) * patchSize,
            0,
            centerZ + (Math.random() - 0.5) * patchSize
          );
          dummy.scale.set(grassScale, grassScale, grassScale);
          dummy.rotation.y = Math.random() * Math.PI * 2;
          dummy.updateMatrix();
          dummy.matrix.toArray(matrices, i * 16);
        }

        list.push({ centerX, centerZ, matrices });
      }
    }

    return { list, bladesPerPatch };
  }, [count, fieldSize, patchSize, grassScale]);

  // Send each patch's matrices to the GPU once. They are never written again.
  useEffect(() => {
    patches.list.forEach((patch, i) => {
      const mesh = patchRefs.current[i];
      if (!mesh) return;

      mesh.instanceMatrix.array.set(patch.matrices);
      mesh.instanceMatrix.needsUpdate = true;

      // Blades bend and sway past the flat patch bounds, so give the cull sphere room
      mesh.boundingSphere = new THREE.Sphere(
        new THREE.Vector3(patch.centerX, height * 0.5, patch.centerZ),
        patchSize
      );
    });
  }, [patches, patchSize]);

  // Pick a detail level per patch: a few dozen distance checks instead of 200,000,
  // and not a single matrix is copied.
  useFrame(() => {
    const cameraX = camera.position.x;
    const cameraZ = camera.position.z;
    const enterHighSquared = LODDistance * LODDistance;
    // A patch parked exactly on the threshold swaps geometry every frame as the
    // camera breathes, churning VAOs for nothing. Only let go of high detail a
    // little past the distance that earned it. Widening outward is free: the
    // blades are already fully morphed by lodFadeEnd, so a high patch held past
    // LODDistance draws the same silhouette the low one would.
    const stayHigh = LODDistance + LOD_HYSTERESIS;
    const stayHighSquared = stayHigh * stayHigh;

    for (let i = 0; i < patches.list.length; i++) {
      const mesh = patchRefs.current[i];
      if (!mesh) continue;

      const patch = patches.list[i];
      const distanceX = patch.centerX - cameraX;
      const distanceZ = patch.centerZ - cameraZ;
      const distanceSquared = distanceX * distanceX + distanceZ * distanceZ;

      const wasHighDetail = mesh.geometry === highDetailGeo;
      const isHighDetail =
        distanceSquared < (wasHighDetail ? stayHighSquared : enterHighSquared);
      const wantedGeometry = isHighDetail ? highDetailGeo : lowDetailGeo;
      const wantedMaterial = showLowDetail && !isHighDetail ? testMat : material;

      if (mesh.geometry !== wantedGeometry) mesh.geometry = wantedGeometry;
      if (mesh.material !== wantedMaterial) mesh.material = wantedMaterial;
    }
  });

  return (
    <>
      {patches.list.map((patch, i) => (
        <instancedMesh
          key={i}
          ref={(mesh) => (patchRefs.current[i] = mesh)}
          args={[lowDetailGeo, material, patches.bladesPerPatch]}
        />
      ))}
    </>
  );
};
