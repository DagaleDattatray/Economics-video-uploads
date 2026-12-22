// Episode 2 helpers: timing from timeline.json, easing, background, reusable 2D parts (house style).
import React from 'react';
import {Easing, interpolate, spring, Img, staticFile} from 'remotion';
import TL from './timeline.json';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, font} from '../kit/kit';

export const FPS = 30;
export const T = TL as {dur: number; sections: {a: number; s: number; e: number; b: number}[];
  sentences: {s: number; e: number; sec: number}[]; words: [string, number, number, number][]};
export const SEC = (k: number) => T.sections[k - 1];
export const SLATE = '#3D5A88', TEAL = '#3CC6B8', CORAL = '#FF6B6B', PANEL = 'rgba(19,33,61,0.86)';
const norm = (w: string) => w.toLowerCase().replace(/[^a-z0-9]/g, '');
// start time of the nth occurrence of a word inside section k (falls back to the section start)
export function W(k: number, word: string, nth = 0, end = false): number {
  const sents = new Set(T.sentences.map((s, i) => (s.sec === k ? i : -1)).filter((i) => i >= 0));
  const hits = T.words.filter((w) => sents.has(w[3]) && norm(w[0]) === norm(word));
  const h = hits[Math.min(nth, hits.length - 1)];
  if (!h) { if (typeof window !== 'undefined') console.warn('cue missing', k, word); return SEC(k).s; }
  return end ? h[2] : h[1];
}
// start of the jth sentence inside section k
export function SS(k: number, j = 0) {
  const ss = T.sentences.filter((s) => s.sec === k); return ss[Math.min(j, ss.length - 1)].s;
}
export const cl = (x: number) => Math.min(1, Math.max(0, x));
export const ease = Easing.bezier(0.33, 1, 0.68, 1);       // ease-out
export const inout = Easing.bezier(0.65, 0, 0.35, 1);
// 0..1 progress from time a over d seconds (eased)
export const R = (t: number, a: number, d = 0.6, e = ease) => e(cl((t - a) / d));
// pop-in spring value from time a
export const pop = (t: number, a: number, damping = 13) =>
  t < a ? 0 : spring({frame: (t - a) * FPS, fps: FPS, config: {damping, stiffness: 170, mass: 0.8}});
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const inr = (n: number) => '₹' + Math.round(n).toLocaleString('en-IN');

// ---------- background: navy gradient, slow light, grain, floating dust ----------
export const Bg: React.FC<{t: number; hue?: number}> = ({t}) => {
  const x = 50 + Math.sin(t * 0.07) * 18, y = 38 + Math.cos(t * 0.05) * 10;
  return (
    <>
      <div style={{position: 'absolute', inset: 0, background: `radial-gradient(1200px 800px at ${x}% ${y}%, #13213D 0%, #0B1528 55%, ${NAVY} 100%)`}} />
      <Dust t={t} />
      <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.45) 100%)'}} />
    </>
  );
};
const DUST = Array.from({length: 46}, (_, i) => ({x: (i * 397) % 1920, y: (i * 613) % 1080, r: 1 + (i % 4) * 0.7, s: 6 + (i % 7) * 3, o: 0.08 + (i % 5) * 0.035}));
const Dust: React.FC<{t: number}> = ({t}) => (
  <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
    {DUST.map((d, i) => <circle key={i} cx={(d.x + t * d.s) % 1960 - 20} cy={(d.y - t * d.s * 0.4 + 1100) % 1100 - 10} r={d.r} fill={AMBER_L} opacity={d.o} />)}
  </svg>
);
export const Grain: React.FC<{t: number}> = ({t}) => {
  const k = Math.floor(t * 12) % 8;   // pre-made noise frames (cheap to composite)
  return <Img src={staticFile(`grain${k}.png`)} style={{position: 'absolute', inset: 0, width: 1920, height: 1080, mixBlendMode: 'overlay', opacity: 0.13, pointerEvents: 'none'}} />;
};

// ---------- text ----------
// kinetic line: words rise in one by one, optional amber highlight on one word
export const KLine: React.FC<{t: number; at: number; text: string; x?: number; y: number; size?: number; hi?: string[]; color?: string;
  until?: number; align?: 'center' | 'left'; gap?: number; weight?: string}> =
  ({t, at, text, x = 960, y, size = 64, hi = [], color = WHITE, until = 1e9, align = 'center', gap = 0.07, weight = 'K'}) => {
  if (t < at - 0.05) return null;
  const out = 1 - R(t, until, 0.35);
  const ws = text.split(' ');
  return (
    <div style={{position: 'absolute', left: align === 'center' ? 0 : x, width: align === 'center' ? 1920 : 1600, top: y,
      display: 'flex', justifyContent: align === 'center' ? 'center' : 'flex-start', flexWrap: 'wrap', gap: size * 0.28, opacity: out}}>
      {ws.map((w, i) => {
        const p = pop(t, at + i * gap, 14);
        const h = hi.includes(w.replace(/[^\w₹,%.]/g, '')) || hi.includes(w);
        return <span key={i} style={{fontFamily: font(weight), fontSize: size, lineHeight: 1.12, color: h ? NAVY : color, display: 'inline-block',
          background: h ? AMBER : 'transparent', borderRadius: size * 0.16, padding: h ? `0 ${size * 0.16}px` : 0,
          transform: `translateY(${(1 - p) * size * 0.6}px)`, opacity: cl(p * 1.4), textShadow: h ? 'none' : '0 6px 24px rgba(0,0,0,0.55)'}}>{w}</span>;
      })}
    </div>
  );
};
// small label
export const Lbl: React.FC<{x: number; y: number; text: string; size?: number; color?: string; o?: number; anchor?: 'l' | 'c' | 'r'; w?: string}> =
  ({x, y, text, size = 26, color = WHITE, o = 1, anchor = 'c', w = 'S'}) => (
  <div style={{position: 'absolute', left: x, top: y, transform: `translate(${anchor === 'c' ? -50 : anchor === 'r' ? -100 : 0}%, -50%)`, opacity: o,
    fontFamily: font(w), fontSize: size, color, whiteSpace: 'nowrap', textShadow: '0 3px 14px rgba(0,0,0,0.6)'}}>{text}</div>
);
// word card: TERM = meaning
export const TermCard: React.FC<{t: number; at: number; term: string; means: string; y?: number; until?: number; x?: number}> =
  ({t, at, term, means, y = 170, until = 1e9, x = 960}) => {
  const p = pop(t, at); if (p <= 0) return null; const o = 1 - R(t, until, 0.3);
  const sw = interpolate(t - at, [0.2, 0.9], [-20, 120], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,0) scale(${0.85 + 0.15 * p})`, opacity: p * o, display: 'flex',
      alignItems: 'center', gap: 22, padding: '16px 30px', borderRadius: 20, background: PANEL, border: `2px solid ${AMBER}55`, overflow: 'hidden',
      boxShadow: '0 24px 60px rgba(0,0,0,0.45)'}}>
      <span style={{fontFamily: font('K'), fontSize: 46, color: NAVY, background: AMBER, padding: '2px 16px', borderRadius: 12, letterSpacing: 2, whiteSpace: 'nowrap'}}>{term}</span>
      <span style={{fontFamily: font('S'), fontSize: 38, color: WHITE, whiteSpace: 'nowrap'}}>{means}</span>
      <div style={{position: 'absolute', top: 0, bottom: 0, left: `${sw}%`, width: 80, background: 'linear-gradient(90deg,transparent,rgba(255,255,255,0.18),transparent)', transform: 'skewX(-20deg)'}} />
    </div>
  );
};
// EXAMPLE tag (made-up examples)
export const Example: React.FC<{t: number; at: number; until?: number; x?: number; y?: number}> = ({t, at, until = 1e9, x = 70, y = 110}) => {
  const p = pop(t, at); if (p <= 0) return null;
  return <div style={{position: 'absolute', left: x, top: y, opacity: p * (1 - R(t, until, 0.3)), transform: `scale(${0.8 + 0.2 * p})`,
    fontFamily: font('K'), fontSize: 22, letterSpacing: 4, color: NAVY, background: AMBER_L, padding: '6px 14px', borderRadius: 8}}>EXAMPLE</div>;
};
// stat card
export const Stat: React.FC<{t: number; at: number; x: number; y: number; label: string; value: number; color?: string; until?: number; prefix?: string; w?: number}> =
  ({t, at, x, y, label, value, color = AMBER, until = 1e9, w = 520}) => {
  const p = pop(t, at); if (p <= 0) return null;
  const v = value * R(t, at, 1.1, Easing.out(Easing.cubic));
  return (
    <div style={{position: 'absolute', left: x, top: y, width: w, transform: `translate(-50%,-50%) scale(${0.8 + 0.2 * p})`, opacity: p * (1 - R(t, until, 0.3)),
      padding: '26px 30px', borderRadius: 26, background: PANEL, border: `2px solid ${color}66`, textAlign: 'center', boxShadow: '0 30px 70px rgba(0,0,0,0.5)'}}>
      <div style={{fontFamily: font('X'), fontSize: 30, letterSpacing: 4, color: MUTED}}>{label}</div>
      <div style={{fontFamily: font('K'), fontSize: 110, color, lineHeight: 1.05, textShadow: `0 0 40px ${color}55`}}>{inr(v)}</div>
    </div>
  );
};
// person icon (svg group)
export const Person: React.FC<{x: number; y: number; s?: number; c?: string; o?: number}> = ({x, y, s = 1, c = WHITE, o = 1}) => (
  <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
    <circle cx={0} cy={-58} r={13} fill={c} />
    <path d="M-17,-38 Q0,-46 17,-38 L20,-6 L11,-6 L9,0 L-9,0 L-11,-6 L-20,-6 Z" fill={c} />
  </g>
);
// source tag text per scene, and a mini source line (bottom-right style kept at top right by Tags)
export const NOTE: React.FC<{t: number; at: number; text: string; x?: number; y?: number; until?: number}> = ({t, at, text, x = 960, y = 900, until = 1e9}) => {
  const p = R(t, at, 0.5); if (p <= 0) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: 'translate(-50%,-50%)', opacity: p * (1 - R(t, until, 0.3)),
    fontFamily: font('S'), fontSize: 22, color: MUTED, letterSpacing: 1, whiteSpace: 'nowrap'}}>{text}</div>;
};
