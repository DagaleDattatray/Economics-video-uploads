// Series kit (20 Dec 2026): house-style pieces for Remotion videos. Reuse in every series video.
import React from 'react';
import {interpolate, spring, staticFile, useVideoConfig, Easing} from 'remotion';
import * as THREE from 'three';

export const NAVY = '#070D1A', AMBER = '#F5A524', AMBER_L = '#FFCF6B', WHITE = '#F4F6FA', MUTED = '#8A9BB8';
export type Word = [string, number, number];

// camera keyframes: [time, position, look-at, focus point], eased between keys, tiny handheld drift
export type CamKey = {t: number; p: [number, number, number]; l: [number, number, number]; f: [number, number, number]};
const ease = Easing.bezier(0.65, 0, 0.35, 1);
const lerp3 = (a: number[], b: number[], k: number) => a.map((v, i) => v + (b[i] - v) * k) as [number, number, number];
export function camAt(keys: CamKey[], t: number) {
  let i = 0;
  while (i < keys.length - 2 && t > keys[i + 1].t) i++;
  const a = keys[i], b = keys[i + 1];
  const k = ease(Math.min(1, Math.max(0, (t - a.t) / (b.t - a.t))));
  const w = [Math.sin(t * 0.9) * 0.03, Math.sin(t * 1.3 + 1) * 0.02, 0];
  return {p: lerp3(a.p, b.p, k).map((v, j) => v + w[j]) as [number, number, number], l: lerp3(a.l, b.l, k), f: lerp3(a.f, b.f, k)};
}
// screen position of a 3D point, so 2D labels can follow 3D objects
export function project(keys: CamKey[], fov: number, t: number, p: [number, number, number], W: number, H: number) {
  const c = camAt(keys, t);
  const cam = new THREE.PerspectiveCamera(fov, W / H, 0.1, 100);
  cam.position.set(...c.p); cam.lookAt(...c.l); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  const v = new THREE.Vector3(...p).project(cam);
  return {x: (v.x * 0.5 + 0.5) * W, y: (1 - (v.y * 0.5 + 0.5)) * H};
}
// words.json from the voice 4 job -> [word, start, end]
export const wordsFrom = (j: {words: {w: string; s: number; e: number}[]}, from = 0, to = 1e9): Word[] =>
  j.words.filter((w) => w.s >= from && w.s < to).map((w) => [w.w, w.s - from, w.e - from]);
// ---------- projection for 2D labels that follow 3D points ----------

export const font = (w: string) => `'Inter${w}', sans-serif`;
export const Fonts = () => (
  <style>{`
  @font-face{font-family:'InterB';src:url(${staticFile('Inter-Bold.ttf')})}
  @font-face{font-family:'InterX';src:url(${staticFile('Inter-ExtraBold.ttf')})}
  @font-face{font-family:'InterK';src:url(${staticFile('Inter-Black.ttf')})}
  @font-face{font-family:'InterS';src:url(${staticFile('Inter-SemiBold.ttf')})}`}</style>
);

export const BigStat: React.FC<{t: number; at: number; until: number; x: number; y: number; big: string; small: string; color: string}> =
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

export const Chip: React.FC<{t: number; at: number; text: string; y: number; tone: string}> = ({t, at, text, y, tone}) => {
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

// captions: chunks of up to 6 words, current word lit in amber (house style)
export function chunks(words: Word[]) {
  // caption lines: up to 6 words (or 50 characters); a sentence end of one or two words stays on its line when it fits
  const out: Word[][] = []; let cur: Word[] = [];
  const len = (ws: Word[]) => ws.map((x) => x[0]).join(' ').length;
  words.forEach((w, i) => {
    cur.push(w); const next = words[i + 1];
    if (!next || next[1] - w[2] > 0.5 || /[.?]$/.test(w[0]) || (/,$/.test(w[0]) && cur.length >= 3)) { out.push(cur); cur = []; return; }
    let tail: Word[] = [];
    if (/[.?]$/.test(next[0])) tail = [next];
    else if (words[i + 2] && /[.?]$/.test(words[i + 2][0]) && words[i + 2][1] - next[2] <= 0.5) tail = [next, words[i + 2]];
    const keep = tail.length > 0 && len([...cur, ...tail]) <= 52;
    if ((cur.length >= 6 && !keep) || len([...cur, next]) > 52) { out.push(cur); cur = []; }
  });
  return out;
}
export const Captions: React.FC<{t: number; words: Word[]}> = ({t, words}) => {
  const {fps} = useVideoConfig();
  // the newest line that has started wins, so the next line shows as soon as its first word is spoken
  const all = React.useMemo(() => chunks(words), [words]);
  const ch = [...all].reverse().find((c) => t >= c[0][1] - 0.15 && t < c[c.length - 1][2] + 0.35);
  if (!ch) return null;
  const s = spring({frame: (t - ch[0][1] + 0.15) * fps, fps, config: {damping: 16, stiffness: 220}});
  return (
    <div style={{position: 'absolute', bottom: 70, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
      <div style={{display: 'flex', gap: 14, padding: '14px 26px', borderRadius: 16, background: 'rgba(7,13,26,0.72)',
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
export const Tags: React.FC<{source: string}> = ({source}) => (
  <>
    <div style={{position: 'absolute', left: 60, top: 40, fontFamily: font('X'), fontSize: 20, letterSpacing: 3, color: WHITE, opacity: 0.85}}>
      <span style={{color: AMBER}}>▮▮▮ </span>ECONOMICS IN PLAIN WORDS</div>
    <div style={{position: 'absolute', right: 60, top: 42, fontFamily: font('S'), fontSize: 17, color: MUTED}}>{source}</div>
  </>
);
