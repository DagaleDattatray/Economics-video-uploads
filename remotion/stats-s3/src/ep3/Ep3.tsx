// Statistics in plain words, Episode 3: The shape of a billion ages (histograms).
// Master composition: scenes on the voice timeline, transitions, captions, brand and source tags.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Fonts, Captions, Tags, NAVY, Word} from '../kit/kit';
import {T, SEC, FPS, R, Bg, Grain} from './lib';
import {Hook, Series, Marks, VsBar, BinWidth, Shape, Spikes, Rounding, LastDigit, TwoPics, Analysts, Mistake, Quiz, Takeaway} from './scenes';
import {Skyline, Merge} from './scenes3d';
import {SRC} from './data';

type Sc = {from: number; to: number; C: React.FC<{t: number}>; src: string; tr: 'fade' | 'push' | 'whip' | 'rise'};
const EX = 'Made-up example';
export const SCENES: Sc[] = [
  {from: 1, to: 1, C: Hook, src: SRC, tr: 'fade'},
  {from: 2, to: 2, C: Series, src: '', tr: 'push'},
  {from: 3, to: 3, C: Marks, src: EX, tr: 'whip'},
  {from: 4, to: 4, C: VsBar, src: EX, tr: 'rise'},
  {from: 5, to: 5, C: BinWidth, src: EX, tr: 'push'},
  {from: 6, to: 6, C: Skyline, src: SRC, tr: 'fade'},
  {from: 7, to: 7, C: Shape, src: SRC, tr: 'fade'},
  {from: 8, to: 8, C: Spikes, src: SRC, tr: 'push'},
  {from: 9, to: 9, C: Rounding, src: 'Illustration', tr: 'whip'},
  {from: 10, to: 10, C: LastDigit, src: SRC, tr: 'rise'},
  {from: 11, to: 11, C: Merge, src: SRC, tr: 'fade'},
  {from: 12, to: 12, C: TwoPics, src: SRC, tr: 'push'},
  {from: 13, to: 13, C: Analysts, src: 'Illustration', tr: 'whip'},
  {from: 14, to: 14, C: Mistake, src: SRC, tr: 'rise'},
  {from: 15, to: 15, C: Quiz, src: EX, tr: 'push'},
  {from: 16, to: 16, C: Takeaway, src: '', tr: 'rise'},
];
export const sceneWindow = (s: Sc) => ({a: SEC(s.from).a, b: SEC(s.to).b});
const XF = 0.45;
const WORDS: Word[] = T.words.map((w) => [w[0], w[1], w[2]]);
const Wrap: React.FC<{s: Sc; t: number}> = ({s, t}) => {
  const {a, b} = sceneWindow(s);
  if (t < a - XF || t > b + XF) return null;
  const inK = a <= 0.01 ? 1 : R(t, a - XF, XF), outK = R(t, b, XF);
  const o = inK * (1 - outK);
  let tf = '';
  if (s.tr === 'push') tf = `scale(${1.06 - 0.06 * inK + 0.05 * outK})`;
  if (s.tr === 'whip') tf = `translateX(${(1 - inK) * 260 - outK * 260}px)`;
  if (s.tr === 'rise') tf = `translateY(${(1 - inK) * 60 - outK * 40}px)`;
  const blur = s.tr === 'whip' ? (1 - inK + outK) * 14 : 0;
  return <AbsoluteFill style={{opacity: o, transform: tf, filter: blur > 0.3 ? `blur(${blur}px)` : undefined}}><s.C t={t} /></AbsoluteFill>;
};
export const Ep3: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const cur = SCENES.find((s) => { const w = sceneWindow(s); return t >= w.a && t < w.b; }) ?? SCENES[SCENES.length - 1];
  const fadeEnd = 1 - R(t, T.dur - 1.2, 1.0);
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <Fonts />
      <AbsoluteFill style={{opacity: fadeEnd}}>
        <Bg t={t} />
        {SCENES.map((s, i) => <Wrap key={i} s={s} t={t} />)}
        <Tags source={cur.src} />
        <Captions t={t} words={WORDS} />
        <Grain t={t} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
export const EP3_FRAMES = Math.ceil(T.dur * FPS);
