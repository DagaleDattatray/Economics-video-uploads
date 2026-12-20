import React, {useMemo, useRef, useLayoutEffect} from 'react';
import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Environment, Lightformer, ContactShadows} from '@react-three/drei';
import {EffectComposer, Bloom, Vignette, Noise, DepthOfField} from '@react-three/postprocessing';
import * as THREE from 'three';
import {WORDS} from './words';

// ---------- palette (house style) ----------
const NAVY = '#070D1A', AMBER = '#F5A524', AMBER_L = '#FFCF6B', WHITE = '#F4F6FA', MUTED = '#8A9BB8';
const PILL_COLS = ['#F5A524', '#F4F6FA', '#F4F6FA', '#3CC6B8', '#FF6B6B', '#6D8BD6', '#FFCF6B'];
const PILE_X = -3.3, COIN_X = 3.6, PILE_H = 2.1, PILE_R = 2.3;

// ---------- deterministic random ----------
const rng = (seed: number) => () => {
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};

// ---------- camera path: keyframes [t, pos, target, focus] ----------
type K = {t: number; p: [number, number, number]; l: [number, number, number]; f: [number, number, number]};
const KEYS: K[] = [
  {t: 0.0, p: [-4.6, 0.55, 4.2], l: [-3.3, 0.5, 0], f: [-3.3, 0.5, 0]},
  {t: 2.6, p: [-3.9, 1.6, 6.6], l: [-3.3, 1.1, 0], f: [-3.3, 1.1, 0]},
  {t: 4.9, p: [-3.0, 2.0, 7.6], l: [-3.0, 1.2, 0], f: [-3.3, 1.2, 0]},
  {t: 5.9, p: [3.0, 0.75, 3.6], l: [3.6, 0.3, 0], f: [3.6, 0.2, 0]},
  {t: 7.6, p: [3.3, 0.9, 3.9], l: [3.6, 0.3, 0], f: [3.6, 0.2, 0]},
  {t: 8.6, p: [0.2, 2.8, 10.8], l: [0.2, 0.9, 0], f: [-2.2, 0.9, 0]},
  {t: 10.2, p: [-0.4, 2.7, 10.4], l: [0.0, 0.9, 0], f: [-2.6, 0.9, 0]},
  {t: 14.6, p: [-2.6, 2.2, 8.8], l: [-0.8, 0.9, 0], f: [-3.0, 0.9, 0]},
];
const ease = Easing.bezier(0.65, 0, 0.35, 1);
const lerp3 = (a: number[], b: number[], k: number) => a.map((v, i) => v + (b[i] - v) * k) as [number, number, number];
function camAt(t: number) {
  let i = 0;
  while (i < KEYS.length - 2 && t > KEYS[i + 1].t) i++;
  const a = KEYS[i], b = KEYS[i + 1];
  const k = ease(Math.min(1, Math.max(0, (t - a.t) / (b.t - a.t))));
  // tiny handheld drift
  const w = [Math.sin(t * 0.9) * 0.03, Math.sin(t * 1.3 + 1) * 0.02, 0];
  return {p: lerp3(lerp3(a.p, b.p, k), [0, 0, 0], 0).map((v, j) => v + w[j]) as [number, number, number],
    l: lerp3(a.l, b.l, k), f: lerp3(a.f, b.f, k)};
}
const FOV = 38;

// ---------- capsule pile data ----------
const N = 560;
function usePile() {
  return useMemo(() => {
    const r = rng(7), items: {x: number; y: number; z: number; rx: number; ry: number; rz: number; c: string; d: number}[] = [];
    while (items.length < N) {
      const x = (r() * 2 - 1) * PILE_R, z = (r() * 2 - 1) * PILE_R, d = Math.hypot(x, z);
      if (d > PILE_R) continue;
      const top = PILE_H * Math.pow(1 - d / PILE_R, 1.25);
      const y = 0.09 + r() * top;
      items.push({x: PILE_X + x, y, z: z * 0.8, rx: r() * 6.28, ry: r() * 6.28, rz: r() * 6.28,
        c: PILL_COLS[Math.floor(r() * PILL_COLS.length)], d: r()});
    }
    items.sort((a, b) => a.y - b.y);
    return items;
  }, []);
}
const dropStart = (i: number) => 0.15 + (i / N) * 3.2;
const DROP = 0.75;
const bounce = (x: number) => {
  // fall with gravity, one small bounce
  if (x < 0.72) return (x / 0.72) ** 2;
  const u = (x - 0.72) / 0.28;
  return 1 - 0.08 * Math.sin(Math.PI * u);
};

const Pills: React.FC<{t: number}> = ({t}) => {
  const items = usePile();
  const ref = useRef<THREE.InstancedMesh>(null);
  const dummy = useMemo(() => new THREE.Object3D(), []);
  useLayoutEffect(() => {
    if (!ref.current) return;
    items.forEach((it, i) => ref.current!.setColorAt(i, new THREE.Color(it.c)));
    ref.current.instanceColor!.needsUpdate = true;
  }, [items]);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return;
    items.forEach((it, i) => {
      const k = Math.min(1, Math.max(0, (t - dropStart(i)) / DROP));
      const fall = bounce(k);
      const y = it.y + (1 - fall) * (5.5 + it.d * 2);
      const spin = (1 - Math.min(1, k * 1.2)) * 4;
      dummy.position.set(it.x, y, it.z);
      dummy.rotation.set(it.rx + spin, it.ry + spin * 0.6, it.rz);
      dummy.scale.setScalar(k <= 0 ? 0.0001 : 1);
      dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix);
    });
    m.instanceMatrix.needsUpdate = true;
  }, [t, items, dummy]);
  return (
    <instancedMesh ref={ref} args={[undefined as any, undefined as any, N]} castShadow receiveShadow frustumCulled={false}>
      <capsuleGeometry args={[0.085, 0.2, 6, 14]} />
      <meshPhysicalMaterial roughness={0.28} metalness={0} clearcoat={0.6} clearcoatRoughness={0.25} />
    </instancedMesh>
  );
};

const Coins: React.FC<{t: number}> = ({t}) => {
  const coins = [0, 1, 2];
  return (
    <group position={[COIN_X, 0, 0]}>
      {coins.map((i) => {
        const k = Math.min(1, Math.max(0, (t - 5.6 - i * 0.18) / 0.45));
        const y = 0.04 + i * 0.075 + (1 - bounce(k)) * 2.2;
        return (
          <mesh key={i} position={[0, y, 0]} rotation={[0, i * 0.7 + t * 0.15, 0]} castShadow receiveShadow scale={k <= 0 ? 0.0001 : 1}>
            <cylinderGeometry args={[0.3, 0.3, 0.07, 48]} />
            <meshStandardMaterial color="#F2B33D" metalness={0.55} roughness={0.3} emissive="#5a3a05" emissiveIntensity={0.5} />
          </mesh>
        );
      })}
    </group>
  );
};

const Dust: React.FC<{t: number}> = ({t}) => {
  const pos = useMemo(() => {
    const r = rng(11), a = new Float32Array(450 * 3);
    for (let i = 0; i < 450; i++) { a[i * 3] = (r() * 2 - 1) * 12; a[i * 3 + 1] = r() * 6; a[i * 3 + 2] = (r() * 2 - 1) * 8 - 2; }
    return a;
  }, []);
  return (
    <points position={[Math.sin(t * 0.2) * 0.3, t * 0.04, 0]}>
      <bufferGeometry><bufferAttribute attach="attributes-position" args={[pos, 3]} /></bufferGeometry>
      <pointsMaterial size={0.035} color={AMBER_L} transparent opacity={0.32} depthWrite={false} />
    </points>
  );
};

const Rig: React.FC<{t: number}> = ({t}) => {
  const {camera} = useThree();
  const c = camAt(t);
  camera.position.set(...c.p);
  camera.lookAt(...c.l);
  (camera as THREE.PerspectiveCamera).fov = FOV;
  camera.updateProjectionMatrix();
  return null;
};

const World: React.FC<{t: number}> = ({t}) => {
  const c = camAt(t);
  return (
    <>
      <Rig t={t} />
      <color attach="background" args={[NAVY]} />
      <fog attach="fog" args={[NAVY, 7, 19]} />
      <ambientLight intensity={0.18} />
      <directionalLight position={[-4, 9, 6]} intensity={1.7} castShadow shadow-mapSize={[2048, 2048]}
        shadow-camera-left={-9} shadow-camera-right={9} shadow-camera-top={9} shadow-camera-bottom={-9} shadow-bias={-0.0004} />
      <spotLight position={[PILE_X, 6, 2.5]} angle={0.55} penumbra={0.8} intensity={30} color={AMBER_L} castShadow />
      <pointLight position={[-2, 4, -6]} intensity={14} color="#3D5A88" />
      <spotLight position={[COIN_X, 4, 2]} angle={0.35} penumbra={0.9} intensity={12} color="#FFE3A3" />
      <Environment resolution={256} frames={1}>
        <Lightformer intensity={2.5} position={[0, 5, -6]} scale={[12, 3, 1]} color="#ffffff" />
        <Lightformer intensity={1.2} position={[-6, 2, 2]} rotation-y={Math.PI / 2} scale={[8, 2, 1]} color="#9fb5e0" />
        <Lightformer intensity={1.6} position={[6, 2, 2]} rotation-y={-Math.PI / 2} scale={[8, 2, 1]} color={AMBER_L} />
      </Environment>
      <mesh rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[80, 80]} />
        <meshStandardMaterial color="#060C1C" roughness={0.92} metalness={0} envMapIntensity={0.05} />
      </mesh>
      {/* plinths */}
      <mesh position={[COIN_X, -0.02, 0]} receiveShadow>
        <cylinderGeometry args={[0.55, 0.6, 0.05, 64]} />
        <meshStandardMaterial color="#0B1530" roughness={0.6} metalness={0.1} emissive="#F5A524" emissiveIntensity={0.04} />
      </mesh>
      <ContactShadows position={[0, 0.002, 0]} opacity={0.55} scale={20} blur={2.4} far={3} frames={1} />
      <Dust t={t} />
      <Pills t={t} />
      <Coins t={t} />
      <EffectComposer multisampling={4}>
        <DepthOfField target={c.f} focalLength={0.03} bokehScale={4.5} height={540} />
        <Bloom luminanceThreshold={0.85} intensity={0.55} mipmapBlur />
        <Vignette offset={0.25} darkness={0.75} />
        <Noise opacity={0.045} />
      </EffectComposer>
    </>
  );
};

// ---------- projection for 2D labels that follow 3D points ----------
function project(t: number, p: [number, number, number], W: number, H: number) {
  const c = camAt(t);
  const cam = new THREE.PerspectiveCamera(FOV, W / H, 0.1, 100);
  cam.position.set(...c.p); cam.lookAt(...c.l); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  const v = new THREE.Vector3(...p).project(cam);
  return {x: (v.x * 0.5 + 0.5) * W, y: (1 - (v.y * 0.5 + 0.5)) * H};
}

const font = (w: string) => `'Inter${w}', sans-serif`;
const Fonts = () => (
  <style>{`
  @font-face{font-family:'InterB';src:url(${staticFile('Inter-Bold.ttf')})}
  @font-face{font-family:'InterX';src:url(${staticFile('Inter-ExtraBold.ttf')})}
  @font-face{font-family:'InterK';src:url(${staticFile('Inter-Black.ttf')})}
  @font-face{font-family:'InterS';src:url(${staticFile('Inter-SemiBold.ttf')})}`}</style>
);

const BigStat: React.FC<{t: number; at: number; until: number; x: number; y: number; big: string; small: string; color: string}> =
  ({t, at, until, x, y, big, small, color}) => {
  const {fps} = useVideoConfig();
  const f = (t - at) * fps;
  if (f < 0) return null;
  const s = spring({frame: f, fps, config: {damping: 13, stiffness: 160, mass: 0.8}});
  const out = interpolate(t, [until, until + 0.35], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const letters = big.split('');
  const line = interpolate(f, [8, 22], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.7 + 0.3 * s})`, opacity: out, textAlign: 'center'}}>
      <div style={{display: 'flex', justifyContent: 'center'}}>
        {letters.map((ch, i) => {
          const sp = spring({frame: f - i * 2.5, fps, config: {damping: 12, stiffness: 180}});
          return <span key={i} style={{fontFamily: font('K'), fontSize: 190, lineHeight: 1, color, display: 'inline-block',
            transform: `translateY(${(1 - sp) * 70}px)`, opacity: sp, filter: `blur(${(1 - sp) * 10}px)`,
            textShadow: `0 10px 40px rgba(0,0,0,0.55), 0 0 60px ${color}55`}}>{ch}</span>;
        })}
      </div>
      <div style={{fontFamily: font('X'), fontSize: 40, letterSpacing: 8, color: WHITE, marginTop: 6, textShadow: '0 4px 20px rgba(0,0,0,0.6)'}}>{small}</div>
      <div style={{height: 6, width: 320 * line, background: color, margin: '12px auto 0', borderRadius: 3, boxShadow: `0 0 20px ${color}`}} />
    </div>
  );
};

const Gap: React.FC<{t: number; W: number; H: number}> = ({t, W, H}) => {
  if (t < 8.1) return null;
  const top = project(t, [PILE_X + 0.2, PILE_H + 0.05, 0], W, H);
  const coin = project(t, [COIN_X, 0.24, 0], W, H);
  const k = interpolate(t, [8.15, 8.9], [0, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const k2 = interpolate(t, [8.6, 9.3], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const fade = interpolate(t, [10.0, 10.4], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const x2 = top.x + (coin.x - top.x) * k;
  const yb = top.y + (coin.y - 24 - top.y) * k2;
  return (
    <svg width={W} height={H} style={{position: 'absolute', opacity: fade}}>
      <defs><filter id="g"><feGaussianBlur stdDeviation="4" /></filter></defs>
      <line x1={top.x} y1={top.y} x2={x2} y2={top.y} stroke={AMBER_L} strokeWidth={4} strokeDasharray="14 12" />
      {k2 > 0 && <line x1={coin.x} y1={top.y} x2={coin.x} y2={yb} stroke={AMBER} strokeWidth={8} filter="url(#g)" opacity={0.7} />}
      {k2 > 0 && <line x1={coin.x} y1={top.y} x2={coin.x} y2={yb} stroke={AMBER} strokeWidth={5} />}
      {k2 > 0.95 && <polygon points={`${coin.x - 16},${yb - 18} ${coin.x + 16},${yb - 18} ${coin.x},${yb + 4}`} fill={AMBER} />}
      <g opacity={k2} transform={`translate(${coin.x + 34}, ${(top.y + yb) / 2})`}>
        <rect x={0} y={-36} width={250} height={72} rx={14} fill={AMBER} />
        <text x={125} y={14} textAnchor="middle" fontFamily="InterK" fontSize={40} fill={NAVY} letterSpacing={3}>THE GAP</text>
      </g>
    </svg>
  );
};

const Chip: React.FC<{t: number; at: number; text: string; y: number; tone: string}> = ({t, at, text, y, tone}) => {
  const {fps} = useVideoConfig();
  const f = (t - at) * fps; if (f < 0) return null;
  const s = spring({frame: f, fps, config: {damping: 14, stiffness: 170}});
  const sweep = interpolate(f, [6, 26], [-30, 130], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 960, top: y, transform: `translate(-50%,0) scale(${0.85 + 0.15 * s}) rotate(${(1 - s) * -4}deg)`, opacity: s,
      padding: '18px 38px', borderRadius: 18, background: tone, overflow: 'hidden', boxShadow: '0 20px 60px rgba(0,0,0,0.5)'}}>
      <span style={{fontFamily: font('K'), fontSize: 50, letterSpacing: 3, color: NAVY, position: 'relative'}}>{text}</span>
      <div style={{position: 'absolute', top: 0, bottom: 0, left: `${sweep}%`, width: 90, background: 'linear-gradient(90deg,transparent,rgba(255,255,255,0.55),transparent)', transform: 'skewX(-20deg)'}} />
    </div>
  );
};

// captions: chunks of up to 6 words, current word lit in amber
const CHUNKS = (() => {
  const out: typeof WORDS[] = []; let cur: typeof WORDS = [];
  WORDS.forEach((w, i) => {
    cur.push(w);
    const next = WORDS[i + 1];
    if (cur.length >= 6 || /[.,]$/.test(w[0]) && cur.length >= 3 || !next || next[1] - w[2] > 0.5) { out.push(cur); cur = []; }
  });
  return out;
})();
const Captions: React.FC<{t: number}> = ({t}) => {
  const ch = CHUNKS.find((c) => t >= c[0][1] - 0.15 && t < c[c.length - 1][2] + 0.35);
  if (!ch) return null;
  const {fps} = useVideoConfig();
  const s = spring({frame: (t - ch[0][1] + 0.15) * fps, fps, config: {damping: 16, stiffness: 220}});
  return (
    <div style={{position: 'absolute', bottom: 70, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
      <div style={{display: 'flex', gap: 14, padding: '14px 26px', borderRadius: 16, background: 'rgba(7,13,26,0.72)', backdropFilter: 'blur(6px)',
        transform: `translateY(${(1 - s) * 20}px)`, opacity: s}}>
        {ch.map(([w, a, b], i) => {
          const on = t >= a && t < b + 0.05; const said = t >= a;
          return <span key={i} style={{fontFamily: font('X'), fontSize: 50, color: on ? NAVY : said ? WHITE : MUTED,
            background: on ? AMBER : 'transparent', borderRadius: 10, padding: '0 10px', transform: `scale(${on ? 1.06 : 1})`}}>{w}</span>;
        })}
      </div>
    </div>
  );
};

export const Medicine: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps, width: W, height: H} = useVideoConfig();
  const t = frame / fps;
  const pileLbl = project(t, [PILE_X, PILE_H + 1.25, 0], W, H);
  const coinLbl = project(t, [COIN_X, 1.25, 0], W, H);
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <Fonts />
      {process.env.REMOTION_NO_AUDIO ? null : <Audio src={staticFile('orig-audio.m4a')} />}
      <ThreeCanvas width={W} height={H} shadows dpr={1} gl={{antialias: true, preserveDrawingBuffer: true}} camera={{fov: FOV, position: [0, 2, 10]}}>
        <World t={t} />
      </ThreeCanvas>
      <BigStat t={t} at={2.75} until={5.45} x={Math.min(Math.max(pileLbl.x, 300), 1620)} y={Math.max(pileLbl.y, 250)} big="3RD" small="BY VOLUME" color={AMBER_L} />
      <BigStat t={t} at={6.1} until={7.95} x={Math.min(Math.max(coinLbl.x - 330, 300), 1620)} y={Math.max(coinLbl.y - 40, 260)} big="11TH" small="BY VALUE" color="#9DB4F0" />
      <Gap t={t} W={W} H={H} />
      <Chip t={t} at={10.55} text="A LOT OF MEDICINE" y={160} tone={WHITE} />
      <Chip t={t} at={13.1} text="MOSTLY CHEAP" y={270} tone={AMBER} />
      {/* brand + source tags (house style) */}
      <div style={{position: 'absolute', left: 60, top: 40, fontFamily: font('X'), fontSize: 20, letterSpacing: 3, color: WHITE, opacity: 0.85}}>
        <span style={{color: AMBER}}>▮▮▮ </span>ECONOMICS IN PLAIN WORDS</div>
      <div style={{position: 'absolute', right: 60, top: 42, fontFamily: font('S'), fontSize: 17, color: MUTED}}>
        Source: PIB backgrounder on India's medicine industry (21 Mar 2026)</div>
      <Captions t={t} />
    </AbsoluteFill>
  );
};
