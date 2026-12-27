// Episode 3 3D scenes (Remotion + three.js): section 6 the census skyline, one bar per age; section 11 the bars merge into five-year bins.
import React, {useMemo} from 'react';
import {Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Environment, Lightformer, ContactShadows} from '@react-three/drei';
import {EffectComposer, Bloom, Vignette} from '@react-three/postprocessing';
import * as THREE from 'three';
import {AMBER, AMBER_L, NAVY, WHITE, MUTED, font, camAt, project, CamKey} from '../kit/kit';
import {W, SEC, R, cl, lerp, Lbl, SLATE, TEAL} from './lib';
import {AGES, AGE_MAX, FIVE, crore} from './data';

const FOV = 36;
const Rig: React.FC<{keys: CamKey[]; t: number}> = ({keys, t}) => {
  const {camera} = useThree(); const c = camAt(keys, t);
  camera.position.set(...c.p); camera.lookAt(...c.l); (camera as THREE.PerspectiveCamera).fov = FOV; camera.updateProjectionMatrix();
  return null;
};
const Stage: React.FC<{children: React.ReactNode; spot?: [number, number, number]}> = ({children, spot = [0, 7, 3]}) => (
  <>
    <color attach="background" args={[NAVY]} />
    <fog attach="fog" args={[NAVY, 14, 34]} />
    <ambientLight intensity={0.25} />
    <directionalLight position={[-4, 9, 7]} intensity={1.6} castShadow shadow-mapSize={[1536, 1536]}
      shadow-camera-left={-9} shadow-camera-right={9} shadow-camera-top={9} shadow-camera-bottom={-9} shadow-bias={-0.0004} />
    <spotLight position={spot} angle={0.7} penumbra={0.85} intensity={26} color={AMBER_L} />
    <pointLight position={[-3, 4, -6]} intensity={12} color="#3D5A88" />
    <Environment resolution={128} frames={1}>
      <Lightformer intensity={2.4} position={[0, 5, -6]} scale={[12, 3, 1]} color="#ffffff" />
      <Lightformer intensity={1.2} position={[-6, 2, 2]} rotation-y={Math.PI / 2} scale={[8, 2, 1]} color="#9fb5e0" />
      <Lightformer intensity={1.5} position={[6, 2, 2]} rotation-y={-Math.PI / 2} scale={[8, 2, 1]} color={AMBER_L} />
    </Environment>
    <mesh rotation-x={-Math.PI / 2} receiveShadow>
      <planeGeometry args={[80, 80]} />
      <meshStandardMaterial color="#060C1C" roughness={0.9} metalness={0} envMapIntensity={0.05} />
    </mesh>
    <ContactShadows position={[0, 0.002, 0]} opacity={0.5} scale={22} blur={2.4} far={3} frames={1} />
    {children}
    <EffectComposer multisampling={4}>
      <Bloom luminanceThreshold={0.82} intensity={0.5} mipmapBlur />
      <Vignette offset={0.25} darkness={0.72} />
    </EffectComposer>
  </>
);


const SX = 0.13, HMAX = 4.2;
const bx = (a: number) => (a - 50) * SX;
const bh = (v: number) => Math.max(0.002, (v / AGE_MAX) * HMAX);
const Bar: React.FC<{x: number; h: number; w: number; color: string; glow?: number}> = ({x, h, w, color, glow = 0}) => (
  <mesh position={[x, h / 2, 0]} castShadow receiveShadow>
    <boxGeometry args={[w, h, 0.55]} />
    <meshStandardMaterial color={color} roughness={0.42} metalness={0.15} emissive={color} emissiveIntensity={0.08 + glow * 0.5} />
  </mesh>
);

// ================= section 6: the census skyline =================
export const Skyline: React.FC<{t: number}> = ({t}) => {
  const s = SEC(6).s, e = SEC(6).e, tDraw = W(6, 'draw'), tBars = W(6, 'bars');
  const keys: CamKey[] = [
    {t: s - 0.5, p: [bx(14), 2.8, 9.5], l: [bx(20), 2.2, 0], f: [0, 0, 0]},
    {t: tDraw + 0.5, p: [bx(30), 3.2, 11.8], l: [bx(36), 2.4, 0], f: [0, 0, 0]},
    {t: tBars, p: [bx(50), 3.3, 14.5], l: [bx(50), 2.3, 0], f: [0, 0, 0]},
    {t: e + 0.6, p: [bx(50), 3.5, 15.2], l: [bx(50), 2.3, 0], f: [0, 0, 0]},
  ];
  const grow = R(t, s + 0.2, tDraw + 2.5 - s, (x) => x);
  const lab = project(keys, FOV, t, [bx(30), bh(AGES[30]) + 0.25, 0], 1920, 1080);
  return (
    <>
      <ThreeCanvas width={1920} height={1080} shadows dpr={1} gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: FOV, position: [0, 3, 12]}}>
        <Rig keys={keys} t={t} />
        <Stage spot={[bx(30), 8, 4]}>
          {AGES.map((v, a) => { const k = cl(grow * 1.15 * 101 / 20 - a / 20); if (k <= 0) return null;
            return <Bar key={a} x={bx(a)} h={bh(v) * (1 - Math.pow(1 - k, 3))} w={SX * 0.86} color={a === 30 ? AMBER : '#4A6EA8'} glow={a === 30 ? 1 : 0} />; })}
        </Stage>
      </ThreeCanvas>
      <Lbl x={lab.x} y={lab.y - 30} text="age 30" size={32} w="K" color={AMBER_L} o={R(t, tDraw + 2.4) * (lab.y > 160 ? 1 : 0)} />
      <Lbl x={960} y={200} text="one bar for each age, 0 to 100" size={44} w="K" o={R(t, tDraw, 0.5) * (1 - R(t, tBars - 0.3, 0.3))} />
      <Lbl x={960} y={200} text="101 bars · about 121 crore people" size={44} w="K" color={AMBER_L} o={R(t, tBars, 0.5)} />
    </>
  );
};

// ================= section 11: single years merge into five-year bins =================
export const Merge: React.FC<{t: number}> = ({t}) => {
  const s = SEC(11).s, e = SEC(11).e, tRe = W(11, 'redraw'), tVan = W(11, 'vanish'), tEach = W(11, 'Each'), tStair = W(11, 'staircase'), t13 = W(11, 'thirteen');
  const keys: CamKey[] = [
    {t: s - 0.5, p: [bx(40), 3.4, 14.2], l: [bx(40), 2.1, 0], f: [0, 0, 0]},
    {t: tVan, p: [bx(40), 3.2, 13.4], l: [bx(40), 2.1, 0], f: [0, 0, 0]},
    {t: tStair, p: [bx(40), 3.5, 14.4], l: [bx(40), 2.1, 0], f: [0, 0, 0]},
    {t: e + 0.6, p: [bx(40), 3.6, 14.8], l: [bx(40), 2.1, 0], f: [0, 0, 0]},
  ];
  const m = R(t, tRe + 0.8, 2.2);   // 0 single years, 1 five-year bins (height = count per year of age, same scale)
  const N = 80;
  const lab = (g: number) => project(keys, FOV, t, [bx(g * 5 + 2), bh(FIVE[g] / 5) + 0.3, 0], 1920, 1080);
  const l10 = lab(2), l55 = lab(11);
  return (
    <>
      <ThreeCanvas width={1920} height={1080} shadows dpr={1} gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: FOV, position: [0, 3, 12]}}>
        <Rig keys={keys} t={t} />
        <Stage spot={[bx(40), 8, 4]}>
          {Array.from({length: N}, (_, a) => {
            const g = Math.floor(a / 5); const h = lerp(bh(AGES[a]), bh(FIVE[g] / 5), m);
            const spike = a % 5 === 0 && a >= 20;
            const col = spike && m < 0.5 ? AMBER : m > 0.5 ? TEAL : '#4A6EA8';
            const w = lerp(SX * 0.86, SX * 1.0, m); const x = bx(a) + (g - 7.5) * 0.06 * m;
            return <Bar key={a} x={x} h={h} w={w} color={col} glow={spike && m < 0.5 ? 0.6 : 0} />;
          })}
        </Stage>
      </ThreeCanvas>
      <Lbl x={960} y={200} text="the same census, five-year bins" size={44} w="K" o={R(t, tRe, 0.5) * (1 - R(t, tVan - 0.3, 0.3))} />
      <Lbl x={960} y={200} text="the spikes vanish" size={50} w="K" color={AMBER_L} o={R(t, tVan, 0.5) * (1 - R(t, tEach - 0.3, 0.3))} />
      <Lbl x={960} y={200} text="each bin holds one age ending in 0 and one in 5" size={40} w="K" o={R(t, tEach, 0.5) * (1 - R(t, tStair - 0.3, 0.3))} />
      <Lbl x={960} y={200} text="a smooth staircase" size={50} w="K" color={TEAL} o={R(t, tStair, 0.5)} />
      <Lbl x={l10.x} y={l10.y - 30} text={`ages 10 to 14: ${crore(FIVE[2]).toFixed(1)} crore`} size={30} w="K" o={R(t, t13, 0.5)} />
      <Lbl x={l55.x + 40} y={l55.y - 60} text={`55 to 59: ${crore(FIVE[11]).toFixed(1)} crore`} size={30} w="K" o={R(t, t13 + 1.2, 0.5)} />
    </>
  );
};
