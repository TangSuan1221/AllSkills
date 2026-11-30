# 🌿 Grass Shader using GLSL in React Three Fiber

Instanced grass rendering system using **React Three Fiber**, custom GLSL shaders, and procedural geometry. It supports over 400,000 grass blades animated by **Perlin Noise** as wind, with tip-to-base color gradients.


https://github.com/user-attachments/assets/5091f912-e9ef-40c3-b3b9-d93948778467

---

## ✅ Features

- Renders 400,000+ animated grass blades using `instancedMesh`
- Custom grass blade geometry with adjustable segment count
- Custom vertex and fragment shaders for animation and coloring
- Real-time tip and base color customization via Leva UI
- Smooth wind animation and subtle blade bending
- Full control of lighting and normals for realistic shading

---

## 🌱 Blade Geometry

Each grass blade is constructed procedurally inside a `useMemo()` hook.

- **Height**: `1` unit
- **Width**: approximately `0.12` unit (tapered as it rises)
- **Segments**: Usually `7`, but can be reduced to `3` for far-away instances
- **Taper**: Each segment's top vertices move closer together to simulate a natural blade shape
- **Final tip**: A triangle connects both top vertices to the center tip

The geometry is manually generated using triangles (2 per rectangular segment), and one final triangle for the blade tip. Normals are computed using `computeVertexNormals()` for accurate lighting.

<img width="1280" alt="Screenshot 2025-06-17 at 10 29 57 PM" src="https://github.com/user-attachments/assets/e8f2ef93-d4a2-4461-9ede-4179e54c35ca" />

```jsx
// Grass geometry generator
  const createGrassGeometry = (segments) => {
    const taper = 0.005;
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
```

---

## 📏 Level of Detail (LOD) system

The field is not one giant mesh. It is split into a grid of square **patches** (`patchSize`, default `4` units), and each patch is its own `instancedMesh` owning its own blades. LOD is then decided **per patch**, not per blade: a few dozen distance checks per frame instead of 200,000, and not a single instance matrix is ever copied.

**Per frame, for each patch:**

- Measure the squared XZ distance from the camera to the patch **centre** (squared, so no `sqrt`).
- If it is inside `LODDistance`, point the mesh at the high-detail geometry (`7` segments); otherwise at the low-detail one (`lowDetailSegments`, default `3`).
- Swapping is just reassigning `mesh.geometry` — the matrices, the bounding sphere and the material stay put.

**Hysteresis.** A patch parked exactly on the threshold would swap geometry every frame as the camera breathes, churning Vertex Array Objects (VAOs) for nothing. A patch only *enters* high detail at `LODDistance`, but is allowed to *stay* high until `LODDistance + LOD_HYSTERESIS` (`1` unit). Widening outward is free, because the blades are already fully morphed by the time they get there.

https://github.com/user-attachments/assets/36f82a15-9e05-446b-860f-787a2ed0b6c5

```jsx
const patchRefs = useRef([]);
//...//
const highDetailGeo = useMemo(() => createGrassGeometry(7), []);
const lowDetailGeo = useMemo(() => createGrassGeometry(lowDetailSegments), [lowDetailSegments]);
//...//
useFrame(() => {
  const enterHighSquared = LODDistance * LODDistance;
  const stayHigh = LODDistance + LOD_HYSTERESIS;
  const stayHighSquared = stayHigh * stayHigh;

  for (let i = 0; i < patches.list.length; i++) {
    const mesh = patchRefs.current[i];
    if (!mesh) continue;

    const patch = patches.list[i];
    const distanceX = patch.centerX - camera.position.x;
    const distanceZ = patch.centerZ - camera.position.z;
    const distanceSquared = distanceX * distanceX + distanceZ * distanceZ;

    // Already high? Hold on until the wider radius. Otherwise earn it at LODDistance.
    const wasHighDetail = mesh.geometry === highDetailGeo;
    const isHighDetail =
      distanceSquared < (wasHighDetail ? stayHighSquared : enterHighSquared);

    const wantedGeometry = isHighDetail ? highDetailGeo : lowDetailGeo;
    if (mesh.geometry !== wantedGeometry) mesh.geometry = wantedGeometry;
  }
});
```

### Hiding the swap: geometry morphing in the vertex shader

Dropping from 7 segments to 3 is visible as a pop if you just do it. So the swap never happens on a shape that is still changing — **the high-detail blade is morphed into the exact shape the low-detail blade will draw, before the patch is allowed to switch.**

Two uniforms drive the fade, and `lodBlend` goes `0 → 1` across them:

```glsl
float lodBlend = smoothstep(
    uLODFadeStart, uLODFadeEnd, distance(cameraPosition.xz, instanceMatrix[3].xz)) * uBlendLOD;
```

The fade has to **finish before** the nearest blade of a patch can swap. A patch swaps on the distance to its *centre*, so its closest blade can be up to half a patch diagonal nearer than `LODDistance` — that margin is what sets the fade window, and it shrinks with `patchSize`, not with `LODDistance`:

```jsx
const lodFadeEnd = Math.max(LODDistance - patchSize * Math.SQRT1_2, 1);
const lodFadeStart = lodFadeEnd * 0.75;
```

Two things are morphed:

- **The bend / sway / wind curves.** Between its vertex levels the low-detail blade is just straight lines. Each smooth curve is blended toward the exact polyline that blade would draw — `lowDetailBracket()` returns the two levels bracketing a height and how far between them it sits, and the bend, sway and wind profiles are all `mix()`ed toward that piecewise-linear target by `lodBlend`.
- **The blade width.** The low-detail blade is close to a plain triangle, so its half width shrinks straight to zero at the tip, while the high-detail blade stays much wider further up. At the swap distance that difference is still about a pixel across — enough to read as a seam — so the width is pulled onto the same profile via `lowDetailHalfWidth()`.

```glsl
vec3 morphedPosition = position;
float bakedHalfWidth = abs(position.x);
if (bakedHalfWidth > 0.0001) {
    float lowHalfWidth = lowDetailHalfWidth(position.y / uBladeHeight);
    morphedPosition.x = position.x * mix(1.0, lowHalfWidth / bakedHalfWidth, lodBlend);
}
```

By `lodFadeEnd` the two silhouettes are identical, so the geometry swap is invisible.

**Leva toggles:** `blendLOD` turns the morph off so you can see the raw pop, and `showLowDetail` paints every low-detail patch in a translucent red debug material.

---

## 🌾 Instancing

Grass blades are rendered with `instancedMesh`, which collapses hundreds of thousands of blades into a handful of draw calls. Rather than one mesh for the whole field, there is **one `instancedMesh` per patch** — that is what makes per-patch LOD and per-patch frustum culling possible in the first place.

Each patch gets `count / patchesPerSide²` blades. Each instance:

- Is randomly positioned inside its own patch (not across the whole field)
- Receives a random Y-axis rotation and the uniform `grassScale`
- Has its matrix written **once** into a per-patch `Float32Array` at startup

<img width="1280" alt="Screenshot 2025-06-17 at 10 49 58 PM" src="https://github.com/user-attachments/assets/c8002c07-2dc9-420a-b730-bd7c601bc676" />

```jsx
// Reused while building blade matrices at startup, so we never create one per blade
const dummy = new THREE.Object3D();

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
```

**The matrices are uploaded once and never written again.** All animation — wind, bending, billboarding, the LOD morph — happens in the vertex shader, so there is no per-frame CPU work touching instance data at all:

```jsx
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
```

Each patch also carries its **own bounding sphere**, deliberately padded, since blades sway and bend outside the flat footprint of the patch. Because the spheres are small and local, three.js can frustum-cull whole patches that are behind or beside the camera — something a single field-sized mesh could never do.

---

## 🎨 Shaders

## Vertex Shader

### Features:
- **Blade bending**: The shader bends each grass blade in its `local Z-direction` (typically forward in the mesh model), and applies a varying curvature starting at a certain height using a `bezier interpolation` for smoother, more natural bending.
  ```glsl
  // Bend direction in local space
  vec3 instanceZ = normalize(vec3(0.0, 0.0, instanceMatrix[0].z));

  float hash = rand(vec2(instanceMatrix[3].x, instanceMatrix[3].z));

  float bendStrength = mix(0.3, 0.6, hash);
  float bendStart = 0.2;
  float t = clamp((pos.y / 2.0 - bendStart) / (1.0 - bendStart), 0.0, 1.0);
  float topBendFactor = bezier(t, 0.1);
  ```
- **Gentle Wind**: Waving effect where each blade sways in the `xz` plane using sin() function.


https://github.com/user-attachments/assets/afabcda2-b187-489e-b0cf-03c7d105d9c7


  ```glsl
  float gentleSway = sin(uTime * uSpeed * 0.8 + hash * 10.0) * 0.1;
  vec3 gentleDir = normalize(vec3(1.0, 0.0, 1.0));
  vec3 gentleOffset = gentleDir * gentleSway * t;
  ```
- **StrongWind**: Strong waves generated using classic perlin noise `cnoise()`.



https://github.com/user-attachments/assets/f1dd00c9-42fb-4ba6-9000-8b28bc32f862



https://github.com/user-attachments/assets/558ce143-09f4-4aa7-b508-8e17b91aff09

  ```glsl
  vec3 worldPos = (instanceMatrix * vec4(pos, 1.0)).xyz;
  float wave = cnoise(worldPos.xz * 0.3 + vec2(uTime * uSpeed * 0.2, 0.0));
  float strongWind = wave * 0.65;
  vec3 strongDir = normalize(vec3(0.0, 0.0, 1.0));
  float y = pos.y;
  vec3 strongOffset = strongDir * strongWind * pow(y, 2.0);
  ```
- **BillBoarding**: Blades try to rotate towards the camera, creating a more lusher scene without any unnecessary instancing of the blades.

```glsl
// Billboard
vec3 camPos = inverse(viewMatrix)[3].xyz;
vec3 bladeWorldPos = instanceMatrix[3].xyz;
vec2 toCamera2D = normalize(camPos.xz - bladeWorldPos.xz);
float angleToCamera = atan(toCamera2D.y, toCamera2D.x);
mat3 billboardRot = rotationY(angleToCamera);
localPosition = billboardRot * localPosition;
```


https://github.com/user-attachments/assets/14950c88-a4f9-4158-841a-542432bff293


- **Normal calculation**: Normals are manually calculated using offset positions to preserve lighting realism even with deformed geometry.

Attributes:
- `position`: The position of each vertex (from the grass blade geometry).
- `normal`: The normal vector of the vertex for lighting.

Uniforms:
- `uTime`: elapsed time, used for wave simulation
- `uSpeed`: controls the wind animation speed
- `uFrequency`: controls wave repetition
- `uBladeHeight`: helps normalize `vElevation`
- `uHalfWidth`: half of blade's width, used to compute gradient across the blade.
- `modelMatrix`, `viewMatrix`, `projectionMatrix`,`instanceMatrix`: Standard matrices to place the grass in world and camera space.

Varyings (to be used by Fragment shader):
- `vElevation`: Y coordinate of `position`
- `vSideGradient`: Gradient (1.0 -> 0.0) across left to right end of the blade
- `vNormal`:Since we've changed the shape of the grass blades (bent them), we can't rely on the original normals. The shader recalculates them using a basic trick:
    - It samples points slightly offset from the current vertex in X and Y.
    - It calculates two vectors from these points.
    - Then it uses a cross product to compute the new normal vector.
<img width="1280" alt="Screenshot 2025-06-17 at 11 03 09 PM" src="https://github.com/user-attachments/assets/1950bae8-2164-48e8-a2de-8763eea01197" />

- `vFakeNormal`: Combining `vNormal` with its inverse through `vSideGradient` to simulate a curved surface.
<img width="1280" alt="Screenshot 2025-06-17 at 11 02 38 PM" src="https://github.com/user-attachments/assets/7b2bc9c3-f232-4f72-9bd3-72d8dd109cac" />

- `vPosition`: where on the grass blade this pixel lies in world space.

## Fragment Shader

### Features:
- **Vertical gradient coloring**: Mixes `uBaseColor` and `uTipColor` based on `vElevation` using `smoothstep` for a soft gradient.
  <img width="1280" alt="Screenshot 2025-06-17 at 11 05 32 PM" src="https://github.com/user-attachments/assets/a7b9c6d0-85b2-454d-b591-600f265d222a" />

  ```glsl
  float gradient = smoothstep(0.2, 1.0, vElevation);
  vec3 finalColor = mix(uBaseColor, uTipColor, gradient);
  ```
- **Lighting**: Uses the `vFakeNormal` to calculate basic Lambertian lighting against a directional light source.
<img width="1280" alt="Screenshot 2025-06-17 at 11 06 34 PM" src="https://github.com/user-attachments/assets/51fa103f-8f87-4afd-9625-e885ddbcf7ba" />



https://github.com/user-attachments/assets/282af595-aca9-4ced-b9e3-d21bd2d976ff


  ```glsl
  vec3 directionalLight(vec3 lightColor,float lightIntensity,vec3 normal,vec3 lightPosition,vec3 viewDirection, float specularPower){

  vec3 lightDirection = normalize(lightPosition);
  vec3 lightReflection = reflect(-lightDirection, normal);

  //Shading
  float shading = dot(normal, lightDirection);
  shading = max(0.0,shading);

  //Specular
  float specular = - dot(lightReflection,viewDirection);
  specular = max(0.0,specular);
  specular = pow(specular,specularPower) * shading;


  return lightColor * lightIntensity * (shading + specular);
  }
  ```

Key uniforms:
- `uBaseColor`: color near the root of the blade
- `uTipColor`: color at the top of the blade

---

