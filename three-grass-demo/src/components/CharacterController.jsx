import { useRef, useState } from "react";
import Character from "./Character";
import { CapsuleCollider, RigidBody } from "@react-three/rapier";
import { useFrame } from "@react-three/fiber";
import { useKeyboardControls } from "@react-three/drei";
import { MathUtils, Vector3 } from "three";

// Reused by the follow camera so it allocates nothing per frame
const pivotWorld = new Vector3();
const targetWorld = new Vector3();

// Exponential smoothing rates passed to MathUtils.damp. 6.3 reproduces the feel
// of a 0.1 per-frame lerp at 60fps (-ln(0.9) * 60), but holds at any frame rate.
const CAMERA_LAMBDA = 6.3;
const ROTATION_LAMBDA = 6.3;

const CharacterController = ({ isOrbit = false }) => {
  const rb = useRef();
  const characterRef = useRef();
  const cameraTarget = useRef();
  const cameraPivot = useRef();

  const [animation, setAnimation] = useState("Idle");
  const [, getKeys] = useKeyboardControls();

  const direction = new Vector3();
  const forward = new Vector3();
  const side = new Vector3();
  const velocity = new Vector3();

  const WALK_SPEED = 2;
  const RUN_SPEED = 6;

  // Damp an angle along the shortest path so it never unwinds across +/-PI
  const dampAngle = (a, b, lambda, dt) => {
    const shortest =
      ((((b - a) % (2 * Math.PI)) + 3 * Math.PI) % (2 * Math.PI)) - Math.PI;
    return MathUtils.damp(a, a + shortest, lambda, dt);
  };

  useFrame(({ camera }, delta) => {
    const keys = getKeys();
    const isMoving = keys.forward || keys.backward || keys.left || keys.right;
    const speed = keys.run ? RUN_SPEED : WALK_SPEED;

    forward.set(0, 0, Number(keys.forward) - Number(keys.backward));
    side.set(Number(keys.left) - Number(keys.right), 0, 0);
    direction.copy(forward).add(side).normalize().multiplyScalar(speed);

    // Update velocity via rigidbody
    if (rb.current) {
      velocity.set(direction.x, rb.current.linvel().y, direction.z);
      rb.current.setLinvel(velocity, true);
    }

    // Smoothly rotate the character towards movement direction
    if (isMoving && characterRef.current) {
      const targetAngle = Math.atan2(direction.x, direction.z);
      characterRef.current.rotation.y = dampAngle(
        characterRef.current.rotation.y,
        targetAngle,
        ROTATION_LAMBDA,
        delta
      );
    }

    // Switch animations
    setAnimation(isMoving ? (speed === RUN_SPEED ? "Run" : "Walk") : "Idle");

    // Damp camera behind character
    if (cameraPivot.current && cameraTarget.current && characterRef.current) {
      cameraPivot.current.getWorldPosition(pivotWorld);
      camera.position.set(
        MathUtils.damp(camera.position.x, pivotWorld.x, CAMERA_LAMBDA, delta),
        MathUtils.damp(camera.position.y, pivotWorld.y, CAMERA_LAMBDA, delta),
        MathUtils.damp(camera.position.z, pivotWorld.z, CAMERA_LAMBDA, delta)
      );
      camera.lookAt(cameraTarget.current.getWorldPosition(targetWorld));
    }
  });

  return (
    <RigidBody colliders={false} lockRotations ref={rb} position={[0, 0, -20]}>
      <group>
        {/* Camera follow points */}
        {!isOrbit && (
          <>
            <group ref={cameraTarget} position={[0, 1.2, 0]} />
            <group ref={cameraPivot} position={[0, 3.0, -4]} />
          </>
        )}

        {/* Character */}
        <group ref={characterRef}>
          <Character scale={1} position-y={-0.25} animation={animation} />
        </group>
      </group>
      <CapsuleCollider args={[0.54, 0.2]} position={[0, 0.5, 0]} />
    </RigidBody>
  );
};

export default CharacterController;
