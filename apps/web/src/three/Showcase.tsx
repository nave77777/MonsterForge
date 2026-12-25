import { Suspense, useMemo } from 'react';
import { Canvas } from '@react-three/fiber';
import { Center, Html, OrbitControls, useGLTF } from '@react-three/drei';
import type { AssetRecord, PartInstance } from '@monsterforge/shared';
import { MonsterModel } from './MonsterModel';
import { StudioLights, WorkshopFloor } from './StudioStage';

function Preload({ urls }: { urls: string[] }) {
  useGLTF([...new Set(urls)]);
  return null;
}

/** Self-contained turntable render of a creature (home hero, part details). */
export function Showcase({
  parts,
  assets,
  target = [0, 1.1, 0],
  distance = 5.6,
  autoRotate = true,
  interactive = true,
  centered = false,
}: {
  centered?: boolean;
  parts: PartInstance[];
  assets: Record<string, AssetRecord>;
  target?: [number, number, number];
  distance?: number;
  autoRotate?: boolean;
  interactive?: boolean;
}) {
  const camera = useMemo(
    () => ({ position: [distance * 0.62, target[1] + distance * 0.28, distance * 0.78] as [number, number, number], fov: 34 }),
    [distance, target],
  );
  return (
    <Canvas shadows dpr={[1, 2]} camera={camera} gl={{ antialias: true, alpha: true }}>
      <StudioLights />
      <Suspense fallback={<Html center position={target}><span className="muted small" style={{ whiteSpace: 'nowrap' }}>Loading model…</span></Html>}>
        {/* Suspend this whole boundary until models load, so <Center> measures real geometry. */}
        <Preload urls={parts.map((p) => assets[p.assetId]?.modelUrl).filter((u): u is string => !!u)} />
        {centered ? (
          <Center top>
            <MonsterModel parts={parts} assets={assets} />
          </Center>
        ) : (
          <MonsterModel parts={parts} assets={assets} />
        )}
      </Suspense>
      <WorkshopFloor grid={false} />
      <OrbitControls
        target={target}
        autoRotate={autoRotate}
        autoRotateSpeed={0.8}
        enablePan={false}
        enableZoom={false}
        enableRotate={interactive}
        minPolarAngle={Math.PI * 0.25}
        maxPolarAngle={Math.PI * 0.5}
      />
    </Canvas>
  );
}
