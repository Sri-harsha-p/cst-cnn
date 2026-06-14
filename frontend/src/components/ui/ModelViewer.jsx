import { Canvas, useThree } from "@react-three/fiber";
import { OrbitControls, Environment, useGLTF } from "@react-three/drei";
import { Suspense, useEffect, useRef } from "react";
import * as THREE from "three";

function Model({ url }) {
  const { scene } = useGLTF(url);
  const groupRef = useRef();
  const { camera } = useThree();

  useEffect(() => {
    if (!groupRef.current) return;

scene.traverse((child) => {
  if (child.isMesh) {
    if (Array.isArray(child.material)) {
      child.material.forEach((mat) => {
        mat.color.set("#52525B");
      });
    } else {
      child.material.color.set("#52525B");;
    }
  }
});
    // Compute from scene directly — reliable regardless of timing
    const box = new THREE.Box3().setFromObject(scene);
    const center = box.getCenter(new THREE.Vector3());
    const size = box.getSize(new THREE.Vector3());
    const maxDim = Math.max(size.x, size.y, size.z);
    if (maxDim === 0) return;

    // Normalize to 2 units
    const scale = 2 / maxDim;
    groupRef.current.scale.setScalar(scale);
    groupRef.current.position.set(
      -center.x * scale,
      -center.y * scale,
      -center.z * scale
    );

    // Fit camera
    const fovRad = (camera.fov * Math.PI) / 180;
    const fitDist = (1 / Math.tan(fovRad / 2)) * 1.5; // 1.5 instead of 1.4 = slightly more padding
    camera.position.set(fitDist * 0.4, fitDist * 0.3, fitDist); // slight angle instead of dead-front
    camera.near = 0.01;
    camera.far = 1000;
    camera.lookAt(0, 0, 0);
    camera.updateProjectionMatrix();
  }, [scene, camera]);

  return (
    <group ref={groupRef}>
      <primitive object={scene} />
    </group>
  );
}

function Spinner() {
  return (
    <mesh>
      <torusGeometry args={[0.6, 0.08, 8, 32]} />
      <meshStandardMaterial color="#fbbf24" wireframe />
    </mesh>
  );
}

function SceneContent({ url }) {
  return (
    <>
      <ambientLight intensity={1.5} />
      <directionalLight position={[5, 5, 5]} intensity={1.5} />
      <directionalLight position={[-3, -3, -3]} intensity={0.4} />
      <Environment preset="city" />
      <Suspense fallback={<Spinner />}>
        <Model url={url} />
      </Suspense>
      <OrbitControls
        enablePan={false}
        minDistance={1}
        maxDistance={30}
      />
    </>
  );
}

export default function ModelViewer({ modelName }) {
  if (!modelName) return null;

  const url = `/models/${modelName}.glb`;
  useGLTF.preload(url);

  return (
    <div style={{ width: "100%", height: "420px", background: "#09090b" }}>
      <Canvas
        camera={{ position: [0, 0, 5], fov: 45, near: 0.01, far: 1000 }}
        gl={{ antialias: true, alpha: false }}
      >
        <SceneContent url={url} />
      </Canvas>
    </div>
  );
}