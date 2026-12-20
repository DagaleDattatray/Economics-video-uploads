// 3D scenes (Remotion + three.js): sections 6-7 glasses and jug (the mean as sharing), section 16 spending bars.
import React, {useMemo} from 'react';
import {Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Environment, Lightformer, ContactShadows} from '@react-three/drei';
import {EffectComposer, Bloom, Vignette} from '@react-three/postprocessing';
import * as THREE from 'three';
import {AMBER, AMBER_L, NAVY, WHITE, MUTED, font, camAt, project, CamKey} from '../kit/kit';
import {W, SS, SEC, R, cl, lerp, inr, Lbl, Example, PANEL, SLATE} from './lib';
import {URBAN, SHARE} from './data';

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

// ================= glasses and jug =================
const GN = 9, GX = (i: number) => (i - 4) * 1.02, GR = 0.31, GH = 1.3;
const LV = [0.25, 0.45, 0.35, 0.6, 0.3, 0.5, 0.4, 0.75, 0.2];           // made-up levels
const MEAN0 = LV.reduce((a, b) => a + b, 0) / GN;                       // 0.422
const FULL = 7, MEAN1 = (MEAN0 * 8 + 1.0) / 9;                          // one glass topped up to the brim, then shared again
const JX = 0, JZ = -3.0, JR = 1.05, JH = 2.3, JY = 0.6;
const AREA = (GR - 0.03) ** 2 / JR ** 2;                                // volume of a glass-height in jug height units
function glassCues() {
  const s6 = SEC(6).s, tIm = W(6, 'Imagine'), tPourAll = W(6, 'pour', 1), tShare = W(6, 'share'), tLevel = W(6, 'level');
  const tFull = W(7, 'full'), tUp = W(7, 'goes'), tWeak = W(7, 'weakness');
  return {s6, tIm, tPourAll, tShare, tLevel, tFull, tUp, tWeak};
}
// water level of glass i (0..1 of glass height) and jug level (jug height units) at time t
function levels(t: number) {
  const c = glassCues();
  const lv = LV.map((v, i) => {
    let x = v * R(t, c.tIm + 0.4 + i * 0.12, 0.7);                       // fill
    const pe = R(t, c.tPourAll + 0.1 + i * 0.16, 0.45, Easing.inOut(Easing.quad));   // pour out one by one
    x = x * (1 - pe);
    const sh = R(t, c.tShare + 0.1 + i * 0.05, 0.9, Easing.inOut(Easing.cubic));
    x = lerp(x, MEAN0, sh);
    if (i === FULL) x = lerp(x, 1.02, R(t, c.tFull - 0.6, 0.9, Easing.inOut(Easing.cubic)));
    return x;
  });
  const up = R(t, c.tUp - 0.2, 1.2, Easing.inOut(Easing.cubic));
  const lv2 = lv.map((x, i) => (up > 0 ? lerp(x, MEAN1, up) : x));
  const poured = LV.reduce((a, v, i) => a + v * R(t, c.tPourAll + 0.1 + i * 0.16, 0.45, Easing.inOut(Easing.quad)), 0);
  const shared = R(t, c.tShare + 0.1, 0.95, Easing.inOut(Easing.cubic));
  const jug = poured * GH * AREA * (1 - shared);
  return {lv: lv2, jug};
}
const Glass: React.FC<{x: number; level: number; glow: number}> = ({x, level, glow}) => {
  const h = Math.max(0.001, Math.min(level, 1) * GH);
  return (
    <group position={[x, 0, 0]}>
      <mesh position={[0, GH / 2, 0]} castShadow>
        <cylinderGeometry args={[GR, GR * 0.9, GH, 48, 1, true]} />
        <meshPhysicalMaterial color="#cfe0ff" transparent opacity={0.22} roughness={0.05} metalness={0} side={THREE.DoubleSide} clearcoat={1} envMapIntensity={1.6} />
      </mesh>
      <mesh position={[0, 0.03, 0]} receiveShadow><cylinderGeometry args={[GR * 0.9, GR * 0.9, 0.06, 48]} />
        <meshPhysicalMaterial color="#cfe0ff" transparent opacity={0.35} roughness={0.1} /></mesh>
      <mesh position={[0, 0.06 + h / 2, 0]}>
        <cylinderGeometry args={[GR * 0.9 - 0.025 + (GR * 0.1) * Math.min(level, 1), GR * 0.9 - 0.025, h, 48]} />
        <meshStandardMaterial color="#4FA8E8" emissive="#1d5c9a" emissiveIntensity={0.35 + glow} roughness={0.15} transparent opacity={0.88} />
      </mesh>
      {level > 1.0 && <mesh position={[GR * 0.95, GH * 0.5, 0.05]}><cylinderGeometry args={[0.025, 0.02, GH, 12]} />
        <meshStandardMaterial color="#7cc4ff" emissive="#3b8fd6" emissiveIntensity={0.6} transparent opacity={0.8} /></mesh>}
    </group>
  );
};
const Arcs: React.FC<{t: number}> = ({t}) => {
  const c = glassCues();
  const drops: [number, number, number][] = [];
  for (let i = 0; i < GN; i++) {
    const a = c.tPourAll + 0.1 + i * 0.16;
    for (let k = 0; k < 14; k++) {
      const u = (t - a - k * 0.035) / 0.6; if (u < 0 || u > 1) continue;
      const x = lerp(GX(i), JX, u), z = lerp(0, JZ, u), y = GH + 0.1 + Math.sin(Math.PI * u) * 1.4 + (JH + JY - GH) * u;
      drops.push([x, y, z]);
    }
    const b = c.tShare + 0.1 + i * 0.05;
    for (let k = 0; k < 14; k++) {
      const u = (t - b - k * 0.035) / 0.6; if (u < 0 || u > 1) continue;
      const x = lerp(JX, GX(i), u), z = lerp(JZ, 0, u), y = JH + JY + 0.1 + Math.sin(Math.PI * u) * 1.2 + (GH - JH - JY) * u;
      drops.push([x, y, z]);
    }
  }
  return <>{drops.map((p, i) => <mesh key={i} position={p}><sphereGeometry args={[0.05, 10, 10]} />
    <meshStandardMaterial color="#9ad4ff" emissive="#4aa3f0" emissiveIntensity={1.4} /></mesh>)}</>;
};
const GKEYS = (): CamKey[] => {
  const c = glassCues();
  return [
    {t: c.s6 - 0.5, p: [0, 2.6, 9.6], l: [0, 0.9, -0.6], f: [0, 0, 0]},
    {t: c.tPourAll - 0.6, p: [0.6, 2.4, 8.6], l: [0, 0.9, -0.6], f: [0, 0, 0]},
    {t: c.tPourAll + 0.6, p: [0.0, 4.2, 10.6], l: [0, 1.4, -1.6], f: [0, 0, 0]},
    {t: c.tShare + 0.6, p: [-0.3, 4.0, 10.4], l: [0, 1.3, -1.4], f: [0, 0, 0]},
    {t: c.tLevel + 1.5, p: [0.6, 2.0, 7.6], l: [0, 0.7, 0], f: [0, 0, 0]},
    {t: c.tFull + 0.6, p: [3.2, 1.7, 5.6], l: [2.6, 0.8, 0], f: [0, 0, 0]},
    {t: c.tWeak + 2.0, p: [0, 2.2, 8.4], l: [0, 0.75, 0], f: [0, 0, 0]},
  ];
};
export const Glasses: React.FC<{t: number}> = ({t}) => {
  const c = glassCues(); const keys = useMemo(GKEYS, []);
  const {lv, jug} = levels(t);
  const jugIn = R(t, c.tPourAll - 0.6, 0.6) * (1 - R(t, c.tLevel, 0.6));
  const meanY = (lvl: number) => 0.06 + lvl * GH;
  const mProj = project(keys, FOV, t, [GX(8) + 0.6, meanY(R(t, c.tUp - 0.2, 1.2) > 0 ? lerp(MEAN0, MEAN1, R(t, c.tUp - 0.2, 1.2, Easing.inOut(Easing.cubic))) : MEAN0), 0], 1920, 1080);
  const fProj = project(keys, FOV, t, [GX(FULL), GH + 0.45, 0], 1920, 1080);
  const jProj = project(keys, FOV, t, [JX, JY + JH + 0.35, JZ], 1920, 1080);
  const shareDone = R(t, c.tShare + 1.1, 0.4);
  return (
    <>
      <ThreeCanvas width={1920} height={1080} shadows dpr={1} gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: FOV, position: [0, 2, 10]}}>
        <Rig keys={keys} t={t} />
        <Stage spot={[0, 7, 3]}>
          {lv.map((l, i) => <Glass key={i} x={GX(i)} level={l} glow={i === FULL ? 0.6 * R(t, c.tFull - 0.6, 0.6) : 0} />)}
          <group position={[JX, JY, JZ]} scale={Math.max(0.0001, jugIn)}>
            <mesh position={[0, -JY / 2, 0]} castShadow receiveShadow><cylinderGeometry args={[JR * 1.15, JR * 1.25, JY, 56]} />
              <meshStandardMaterial color="#13213D" roughness={0.5} metalness={0.2} emissive={AMBER} emissiveIntensity={0.05} /></mesh>
            <mesh position={[0, JH + 0.01, 0]}><torusGeometry args={[JR, 0.03, 12, 64]} /><meshStandardMaterial color={AMBER} emissive={AMBER} emissiveIntensity={1.2} /></mesh>
            <mesh position={[0, JH / 2, 0]}><cylinderGeometry args={[JR, JR * 0.92, JH, 56, 1, true]} />
              <meshPhysicalMaterial color="#cfe0ff" transparent opacity={0.22} roughness={0.05} side={THREE.DoubleSide} clearcoat={1} envMapIntensity={1.6} /></mesh>
            <mesh position={[0, 0.04 + Math.max(0.001, jug) / 2, 0]}><cylinderGeometry args={[JR * 0.92 - 0.02, JR * 0.92 - 0.02, Math.max(0.001, jug), 56]} />
              <meshStandardMaterial color="#4FA8E8" emissive="#1d5c9a" emissiveIntensity={0.45} roughness={0.15} transparent opacity={0.9} /></mesh>
          </group>
          <Arcs t={t} />
          {/* the shared level */}
          <mesh position={[0, meanY(lv[0]) + 0.004, 0]} visible={shareDone > 0.01}>
            <boxGeometry args={[GX(8) - GX(0) + 1.1, 0.02, 0.02]} />
            <meshStandardMaterial color={AMBER} emissive={AMBER} emissiveIntensity={2 * shareDone} transparent opacity={shareDone} />
          </mesh>
        </Stage>
      </ThreeCanvas>
      <Example t={t} at={c.tIm} until={c.tWeak + 2} />
      <Lbl x={Math.min(mProj.x + 20, 1580)} y={mProj.y} anchor="l" size={40} w="K" color={AMBER} text="THE MEAN" o={shareDone} />
      <Lbl x={jProj.x + 190} y={jProj.y + 60} anchor="l" size={34} w="X" color={AMBER_L} text="ONE BIG JUG" o={jugIn * R(t, c.tPourAll, 0.4)} />
      <Lbl x={960} y={150} size={44} w="X" color={WHITE} text="pour it all together…" o={R(t, c.tPourAll, 0.4) * (1 - R(t, c.tShare - 0.2, 0.3))} />
      <Lbl x={960} y={150} size={44} w="X" color={WHITE} text="…then share it out equally" o={R(t, c.tShare, 0.4) * (1 - R(t, SEC(7).s, 0.3))} />
      <Lbl x={960} y={150} size={50} w="K" color={AMBER_L} text="EVERY VALUE COUNTS" o={R(t, W(7, 'Every'), 0.4) * (1 - R(t, c.tFull - 0.7, 0.3))} />
      <Lbl x={fProj.x} y={fProj.y - 30} size={34} w="X" color={WHITE} text="one very full glass" o={R(t, c.tFull - 0.3, 0.4) * (1 - R(t, c.tWeak, 0.3))} />
      <Lbl x={960} y={150} size={50} w="K" color={AMBER_L} text="…AND THE SHARED LEVEL RISES" o={R(t, c.tUp, 0.4) * (1 - R(t, c.tWeak - 0.2, 0.3))} />
      <Lbl x={960} y={150} size={50} w="K" color={WHITE} text="ITS STRENGTH IS ALSO ITS WEAKNESS" o={R(t, c.tWeak - 0.2, 0.4)} />
    </>
  );
};

// ================= 3D spending bars (cities) =================
const BW = SHARE.map((s) => s * 0.115), BX: number[] = []; { let x = -6.9; BW.forEach((w) => { BX.push(x + w / 2); x += w + 0.06; }); }
const BH = (v: number) => (v / 20310) * 4.6;
export function barCues() {
  const s = SEC(16).s, tLines = W(16, 'lines'), tGroups = W(16, 'groups'), tPoor = W(16, 'poorest'), tTwo = W(16, 'two'),
    tRich = W(16, 'richest'), tTw = W(16, 'twenty'), tEight = W(16, 'eight'), b = SEC(16).b;
  return {s, tLines, tGroups, tPoor, tTwo, tRich, tTw, tEight, b};
}
const BKEYS = (): CamKey[] => {
  const c = barCues();
  return [
    {t: c.s - 0.4, p: [-1.2, 5.2, 13.5], l: [-0.6, 1.6, 0], f: [0, 0, 0]},
    {t: c.tGroups + 0.5, p: [-2.0, 3.6, 11.0], l: [-0.8, 1.5, 0], f: [0, 0, 0]},
    {t: c.tPoor + 0.2, p: [-6.6, 1.2, 4.6], l: [-6.2, 0.7, 0], f: [0, 0, 0]},
    {t: c.tTwo + 2.2, p: [-6.0, 1.3, 5.0], l: [-5.6, 0.8, 0], f: [0, 0, 0]},
    {t: c.tRich + 0.5, p: [4.4, 2.2, 7.0], l: [6.0, 2.6, 0], f: [0, 0, 0]},
    {t: c.tTw + 2.0, p: [3.8, 2.6, 8.2], l: [5.6, 2.8, 0], f: [0, 0, 0]},
    {t: c.b + 0.3, p: [0, 2.6, 15.2], l: [0, 2.3, 0], f: [0, 0, 0]},
  ];
};
export const Bars3D: React.FC<{t: number}> = ({t}) => {
  const c = barCues(); const keys = useMemo(BKEYS, []);
  const g = (i: number) => R(t, c.tLines + i * 0.22, 0.8, Easing.out(Easing.back(1.4)));
  const p0 = project(keys, FOV, t, [BX[0], BH(URBAN[0]) * g(0) + 0.35, 0], 1920, 1080);
  const p11 = project(keys, FOV, t, [BX[11], BH(URBAN[11]) * g(11) + 0.35, 0], 1920, 1080);
  const hl0 = R(t, c.tPoor - 0.2, 0.4), hl11 = R(t, c.tRich - 0.2, 0.4);
  return (
    <>
      <ThreeCanvas width={1920} height={1080} shadows dpr={1} gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: FOV, position: [0, 3, 14]}}>
        <Rig keys={keys} t={t} />
        <Stage spot={[5.5, 9, 4]}>
          {URBAN.map((v, i) => { const h = Math.max(0.001, BH(v) * g(i)); const hot = (i === 0 && hl0 > 0) || (i === 11 && hl11 > 0);
            return <group key={i}>
              <mesh position={[BX[i], h / 2, 0]} castShadow receiveShadow>
                <boxGeometry args={[BW[i], h, 1.1]} />
                <meshStandardMaterial color={i === 11 ? AMBER : i === 0 ? '#9fb5e0' : SLATE} roughness={0.35} metalness={0.15}
                  emissive={i === 11 ? '#7a4a00' : i === 0 ? '#2b3e66' : '#0b1530'} emissiveIntensity={hot ? 0.9 : 0.35} />
              </mesh>
              <mesh position={[BX[i], h + 0.012, 0]}><boxGeometry args={[BW[i], 0.02, 1.1]} />
                <meshStandardMaterial color="#ffffff" emissive="#ffffff" emissiveIntensity={0.25} transparent opacity={0.5} /></mesh>
            </group>; })}
          {/* floor line: share of people, 0 to 100% */}
          <mesh position={[0, 0.01, 0.75]}><boxGeometry args={[14.6, 0.02, 0.03]} /><meshStandardMaterial color={MUTED} /></mesh>
        </Stage>
      </ThreeCanvas>
      <Lbl x={960} y={150} size={44} w="X" color={WHITE} text="Cities: everyone lined up by spending, in 12 groups" o={R(t, c.tGroups - 0.2, 0.5) * (1 - R(t, c.tPoor - 0.4, 0.3))} />
      <Lbl x={p0.x} y={p0.y - 40} size={60} w="K" color={WHITE} text={inr(URBAN[0])} o={R(t, c.tTwo - 0.1, 0.4) * (1 - R(t, c.tRich - 0.3, 0.3))} />
      <Lbl x={p0.x} y={p0.y + 20} size={28} w="X" color={MUTED} text="POOREST 5%" o={hl0 * (1 - R(t, c.tRich - 0.3, 0.3))} />
      <Lbl x={Math.min(p11.x - 30, 1500)} y={p11.y - 40} size={70} w="K" color={AMBER} text={inr(URBAN[11])} anchor="r" o={R(t, c.tTw - 0.1, 0.4)} />
      <Lbl x={Math.min(p11.x - 30, 1500)} y={p11.y + 22} size={28} w="X" color={AMBER_L} text="RICHEST 5%" anchor="r" o={hl11} />
      <div style={{position: 'absolute', left: 700, top: 300, transform: `translate(-50%,0) scale(${0.85 + 0.15 * R(t, c.tEight - 0.2, 0.5)})`, opacity: R(t, c.tEight - 0.2, 0.4),
        fontFamily: font('K'), fontSize: 64, color: '#070D1A', background: AMBER, padding: '8px 30px', borderRadius: 18}}>ABOUT 8.5 TIMES AS MUCH</div>
      <Lbl x={960} y={880} size={24} w="S" color={MUTED} text="Bar width = share of people · height = average spending per person a month" o={R(t, c.tGroups, 0.5)} />
    </>
  );
};
