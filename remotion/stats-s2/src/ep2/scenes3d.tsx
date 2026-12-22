// Episode 2 3D scenes (Remotion + three.js): section 6 the two price roller coasters, section 19 the one-standard-deviation bands.
import React, {useMemo} from 'react';
import {Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Environment, Lightformer, ContactShadows} from '@react-three/drei';
import {EffectComposer, Bloom, Vignette} from '@react-three/postprocessing';
import * as THREE from 'three';
import {AMBER, AMBER_L, NAVY, WHITE, MUTED, font, camAt, project, CamKey} from '../kit/kit';
import {W, SS, SEC, R, cl, lerp, inr, Lbl, Example, PANEL, SLATE} from './lib';
import {CER, VEG, MC, MV, SC, SV, LABELS} from './data';

const FOV = 36;
const Rig: React.FC<{keys: CamKey[]; t: number}> = ({keys, t}) => {
  const {camera} = useThree(); const c = camAt(keys, t);
  camera.position.set(...c.p); camera.lookAt(...c.l); (camera as THREE.PerspectiveCamera).fov = FOV; camera.updateProjectionMatrix();
  return null;
};
const Stage: React.FC<{children: React.ReactNode; spot?: [number, number, number]}> = ({children, spot = [0, 7, 3]}) => (
  <>
    <color attach="background" args={[NAVY]} />
    <fog attach="fog" args={[NAVY, 9, 24]} />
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


// ================= the two price tracks =================
const K = 0.07, BASE = 2.4, ZC = 1.3, ZV = -1.3;
const TX = (i: number) => (i - 11.5) * 0.62;
const H = (v: number) => BASE + v * K;
function curve(vals: number[], z: number) {
  return new THREE.CatmullRomCurve3(vals.map((v, i) => new THREE.Vector3(TX(i), H(v), z)), false, 'catmullrom', 0.3);
}
const Track: React.FC<{vals: number[]; z: number; color: string; k: number; band?: number; mean: number; sd: number}> = ({vals, z, color, k, band = 0, mean, sd}) => {
  const cv = useMemo(() => curve(vals, z), [vals, z]);
  const tube = useMemo(() => new THREE.TubeGeometry(cv, 300, 0.07, 10, false), [cv]);
  const n = tube.index ? tube.index.count : 0;
  const shown = Math.floor(n * cl(k) / 6) * 6;
  return (
    <group>
      <mesh geometry={tube} castShadow>
        <meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.35} roughness={0.35} metalness={0.4} />
      </mesh>
      {/* supports every month */}
      {vals.map((v, i) => i / 23 <= k + 0.001 && (
        <mesh key={i} position={[TX(i), H(v) / 2, z]} castShadow><cylinderGeometry args={[0.025, 0.035, H(v), 8]} />
          <meshStandardMaterial color="#2A3B5C" roughness={0.6} metalness={0.3} /></mesh>))}
      {/* mean line */}
      <mesh position={[0, H(mean), z]} rotation-z={Math.PI / 2}><cylinderGeometry args={[0.015, 0.015, TX(23) - TX(0) + 0.6, 6]} />
        <meshStandardMaterial color={AMBER_L} emissive={AMBER_L} emissiveIntensity={0.8 * Math.min(1, band * 3 + 0.2)} transparent opacity={0.5 + 0.5 * cl(band * 3)} /></mesh>
      {/* one-standard-deviation band */}
      {band > 0 && <mesh position={[0, H(mean), z]}>
        <boxGeometry args={[(TX(23) - TX(0) + 0.6) * band, 2 * sd * K, 0.5]} />
        <meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.6} transparent opacity={0.16} depthWrite={false} /></mesh>}
      {/* hide not-yet-drawn part by drawing range */}
    </group>
  );
};
// tube drawn progressively: geometry draw range
const DrawTube: React.FC<{vals: number[]; z: number; color: string; k: number}> = ({vals, z, color, k}) => {
  const cv = useMemo(() => curve(vals, z), [vals, z]);
  const tube = useMemo(() => new THREE.TubeGeometry(cv, 300, 0.07, 10, false), [cv]);
  const n = tube.index ? tube.index.count : 0;
  tube.setDrawRange(0, Math.floor((n * cl(k)) / 60) * 60);
  return <mesh geometry={tube} castShadow><meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.35} roughness={0.35} metalness={0.4} /></mesh>;
};
const Cart: React.FC<{vals: number[]; z: number; color: string; u: number}> = ({vals, z, color, u}) => {
  const cv = useMemo(() => curve(vals, z), [vals, z]);
  const uu = Math.min(0.999, Math.max(0.001, u));
  const p = cv.getPointAt(uu), tg = cv.getTangentAt(uu);
  const ang = Math.atan2(tg.y, tg.x);
  return <group position={[p.x, p.y + 0.2, p.z]} rotation-z={ang}>
    <mesh castShadow><boxGeometry args={[0.46, 0.24, 0.36]} /><meshStandardMaterial color={color} roughness={0.3} metalness={0.5} emissive={color} emissiveIntensity={0.25} /></mesh>
    <mesh position={[0.1, 0.2, 0]} castShadow><sphereGeometry args={[0.1, 16, 12]} /><meshStandardMaterial color={WHITE} roughness={0.5} /></mesh>
  </group>;
};
const pctS = (v: number) => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(1) + '%';

export const Coaster: React.FC<{t: number}> = ({t}) => {
  const s = SEC(6).s, tCer = W(6, 'Cereals'), tZero = W(6, 'zero'), tVeg = W(6, 'Vegetables'), tOct = W(6, 'October'), tFeb = W(6, 'February'), tLow = W(6, 'low'), e = SEC(6).e;
  const kC = R(t, s, 1.6, Easing.inOut(Easing.quad)), kV = R(t, s + 0.5, 1.8, Easing.inOut(Easing.quad));
  const uC = R(t, tCer - 0.2, Math.max(1.5, tZero - tCer + 0.6), Easing.inOut(Easing.quad));
  const uV = R(t, tVeg - 0.2, Math.max(2, e - tVeg - 0.2), Easing.inOut(Easing.sin));
  const keys: CamKey[] = [
    {t: s - 0.5, p: [0, 4.2, 14.5], l: [0, 2.4, 0], f: [0, 2, 0]},
    {t: tCer, p: [-4, 3.4, 9.5], l: [-2, 2.6, 0.5], f: [0, 2, 0]},
    {t: tVeg, p: [-5, 4.6, 8], l: [-2.5, 3.4, -1], f: [0, 2, 0]},
    {t: tOct + 0.4, p: [-1, 5.2, 9], l: [0, 3.6, -1], f: [0, 2, 0]},
    {t: tFeb, p: [4, 3.4, 9], l: [3, 2.0, -1], f: [0, 2, 0]},
    {t: e + 0.6, p: [1, 4.4, 13.5], l: [0, 2.4, 0], f: [0, 2, 0]},
  ];
  const pk = project(keys, FOV, t, [TX(9), H(VEG[9]) + 0.45, ZV], 1920, 1080);
  const lo = project(keys, FOV, t, [TX(21), H(VEG[21]) - 0.35, ZV], 1920, 1080);
  const c0 = project(keys, FOV, t, [TX(0) - 0.4, H(CER[0]) + 0.3, ZC], 1920, 1080);
  const c1 = project(keys, FOV, t, [TX(23) + 0.4, H(CER[23]) + 0.3, ZC], 1920, 1080);
  return (
    <>
      <ThreeCanvas width={1920} height={1080} shadows dpr={1} gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: FOV, position: [0, 4, 14]}}>
        <Rig keys={keys} t={t} />
        <Stage spot={[0, 9, 4]}>
          <DrawTube vals={CER} z={ZC} color={'#3CC6B8'} k={kC} />
          <DrawTube vals={VEG} z={ZV} color={AMBER} k={kV} />
          {[{v: CER, z: ZC, k: kC}, {v: VEG, z: ZV, k: kV}].map((tr, j) => tr.v.map((v, i) => i / 23 <= tr.k + 0.001 && (
            <mesh key={j + '-' + i} position={[TX(i), H(v) / 2, tr.z]} castShadow><cylinderGeometry args={[0.025, 0.035, H(v), 8]} />
              <meshStandardMaterial color="#2A3B5C" roughness={0.6} metalness={0.3} /></mesh>)))}
          {t > tCer - 0.3 && <Cart vals={CER} z={ZC} color={'#3CC6B8'} u={uC} />}
          {t > tVeg - 0.3 && <Cart vals={VEG} z={ZV} color={AMBER} u={uV} />}
        </Stage>
      </ThreeCanvas>
      <Lbl x={c0.x} y={c0.y - 20} text="CEREALS ~8%" size={30} w="K" color={'#3CC6B8'} o={R(t, tCer, 0.4) * (1 - R(t, tVeg, 0.4))} />
      <Lbl x={c1.x} y={c1.y - 20} text="~0%" size={30} w="K" color={'#3CC6B8'} o={R(t, tZero - 0.3, 0.4) * (1 - R(t, tVeg, 0.4))} />
      <Lbl x={pk.x} y={Math.max(175, pk.y - 30)} text={'+42.2%  Oct 2024'} size={36} w="K" color={AMBER} o={R(t, tOct + 0.2, 0.4)} />
      <Lbl x={lo.x} y={lo.y + 40} text={'−27.6%  Oct 2025'} size={36} w="K" color={'#FF6B6B'} o={R(t, tLow, 0.4)} />
      <Lbl x={160} y={130} anchor="l" text="Vegetables and cereals: % change on a year earlier, month by month" size={28} w="X" color={MUTED} o={R(t, s, 0.5) * (1 - R(t, tOct - 0.6, 0.4))} />
    </>
  );
};

export const Bands: React.FC<{t: number}> = ({t}) => {
  const s = SEC(19).s, tDraw = W(19, 'Draw'), tCer = W(19, 'cereals'), tVeg = W(19, 'vegetables'), tMore = W(19, 'More'), tRest = W(19, 'rest'), e = SEC(19).e;
  const bC = R(t, tDraw, 1.2, Easing.inOut(Easing.cubic)), bV = R(t, tDraw + 0.3, 1.2, Easing.inOut(Easing.cubic));
  const keys: CamKey[] = [
    {t: s - 0.5, p: [0, 3.2, 15], l: [0, 2.6, 0], f: [0, 2, 0]},
    {t: tCer, p: [-2, 3.0, 10.5], l: [-1, 2.6, 1], f: [0, 2, 0]},
    {t: tVeg, p: [0, 4.0, 12.5], l: [0, 2.8, -1], f: [0, 2, 0]},
    {t: e + 0.6, p: [0, 3.6, 15.5], l: [0, 2.6, 0], f: [0, 2, 0]},
  ];
  const outV = VEG.map((v) => Math.abs(v - MV) > SV), outC = CER.map((v) => Math.abs(v - MC) > SC);
  const glow = R(t, tRest - 0.2, 0.6);
  const lab = (v: number, z: number) => project(keys, FOV, t, [TX(23) + 0.9, H(v), z], 1920, 1080);
  const clampX = (q: {x: number; y: number}) => ({x: Math.min(q.x, 1690), y: q.y});
  const cTop = lab(MC + SC, ZC), cBot = lab(MC - SC, ZC), vTop = lab(MV + SV, ZV), vBot = lab(MV - SV, ZV);
  return (
    <>
      <ThreeCanvas width={1920} height={1080} shadows dpr={1} gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: FOV, position: [0, 3, 15]}}>
        <Rig keys={keys} t={t} />
        <Stage spot={[0, 9, 4]}>
          <Track vals={CER} z={ZC} color={'#3CC6B8'} k={1} band={bC} mean={MC} sd={SC} />
          <Track vals={VEG} z={ZV} color={AMBER} k={1} band={bV} mean={MV} sd={SV} />
          {[{v: VEG, z: ZV, o: outV, c: AMBER}, {v: CER, z: ZC, o: outC, c: '#3CC6B8'}].map((tr, j) => tr.v.map((v, i) => (
            <mesh key={j + 'd' + i} position={[TX(i), H(v), tr.z]}><sphereGeometry args={[0.11 + (tr.o[i] ? 0.06 * glow : 0), 16, 12]} />
              <meshStandardMaterial color={tr.o[i] && glow > 0 ? '#FF6B6B' : tr.c} emissive={tr.o[i] && glow > 0 ? '#FF6B6B' : tr.c} emissiveIntensity={0.4 + (tr.o[i] ? 1.2 * glow : 0)} /></mesh>)))}
        </Stage>
      </ThreeCanvas>
      <Lbl x={clampX(cTop).x} y={cTop.y} anchor="l" text={pctS(MC + SC)} size={30} w="K" color={'#3CC6B8'} o={R(t, tCer, 0.4)} />
      <Lbl x={clampX(cBot).x} y={cBot.y} anchor="l" text={pctS(MC - SC)} size={30} w="K" color={'#3CC6B8'} o={R(t, tCer, 0.4)} />
      <Lbl x={clampX(vTop).x} y={vTop.y} anchor="l" text={pctS(MV + SV)} size={30} w="K" color={AMBER} o={R(t, tVeg, 0.4)} />
      <Lbl x={clampX(vBot).x} y={vBot.y} anchor="l" text={pctS(MV - SV)} size={30} w="K" color={AMBER} o={R(t, tVeg, 0.4)} />
      <Lbl x={160} y={130} anchor="l" text="Band = average ± one standard deviation" size={30} w="X" color={MUTED} o={R(t, s, 0.5)} />
      <Lbl x={160} y={182} anchor="l" text="inside the band: 15 of 24 months for cereals, 13 of 24 for vegetables" size={30} w="X" color={WHITE} o={R(t, tMore - 0.2, 0.5)} />
    </>
  );
};
