import { ContactShadows, Environment, Grid, Lightformer } from '@react-three/drei';

/** Workshop lighting: warm key, cool rim, local light-formers for reflections (no network HDRIs). */
export function StudioLights() {
  return (
    <>
      <ambientLight intensity={0.25} />
      <directionalLight
        position={[3.5, 6, 4]}
        intensity={2.1}
        color="#fff1e2"
        castShadow
        shadow-mapSize={[2048, 2048]}
        shadow-camera-left={-4}
        shadow-camera-right={4}
        shadow-camera-top={4}
        shadow-camera-bottom={-4}
        shadow-bias={-0.0004}
      />
      <directionalLight position={[-4, 3, -4]} intensity={1.4} color="#6fdcff" />
      <pointLight position={[0, 0.6, 3]} intensity={3} distance={6} color="#ff8a3d" />
      <Environment resolution={256} frames={1}>
        <Lightformer intensity={1.6} position={[0, 5, -6]} scale={[12, 5, 1]} />
        <Lightformer intensity={1.1} color="#ffb27a" position={[-6, 2, 1]} rotation-y={Math.PI / 2} scale={[8, 3, 1]} />
        <Lightformer intensity={0.9} color="#7ad8ff" position={[6, 2, 1]} rotation-y={-Math.PI / 2} scale={[8, 3, 1]} />
        <Lightformer intensity={0.6} position={[0, 6, 0]} rotation-x={Math.PI / 2} scale={[6, 6, 1]} />
      </Environment>
    </>
  );
}

export function WorkshopFloor({ grid = true }: { grid?: boolean }) {
  return (
    <>
      {grid && (
        <Grid
          infiniteGrid
          cellSize={0.25}
          sectionSize={1}
          cellThickness={0.6}
          sectionThickness={1}
          cellColor="#2b2e35"
          sectionColor="#454a54"
          fadeDistance={16}
          fadeStrength={1.4}
          position={[0, -0.001, 0]}
        />
      )}
      <ContactShadows position={[0, 0, 0]} opacity={0.55} scale={9} blur={2.4} far={3.2} resolution={512} />
    </>
  );
}
