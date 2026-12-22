// Statistics in plain words, Episode 2: Same average, very different ride (spread and standard deviation).
// Master composition: scenes on the voice timeline, transitions, captions, brand and source tags.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Fonts, Captions, Tags, NAVY, Word} from '../kit/kit';
import {T, SEC, FPS, R, Bg, Grain} from './lib';
import {Hook, Series, Source, Months, Means, Halves, Escalator} from './scenesA';
import {Coaster, Bands} from './scenes3d';
import {MilkA, MilkSD, WhySquare, Clouds} from './milk';
import {OneMonth, Numbers, Points, Ranges, WhySwing, SampleN, Analysts, Mistake, Quiz, Takeaway, Next} from './scenesC';
import {CPI_SRC} from './data';

type Sc = {from: number; to: number; C: React.FC<{t: number}>; src: string; tr: 'fade' | 'push' | 'whip' | 'rise'};
const EX = 'Made-up example';
export const SCENES: Sc[] = [
  {from: 1, to: 1, C: Hook, src: CPI_SRC, tr: 'fade'},
  {from: 2, to: 2, C: Series, src: '', tr: 'push'},
  {from: 3, to: 3, C: Source, src: CPI_SRC, tr: 'whip'},
  {from: 4, to: 4, C: Months, src: CPI_SRC, tr: 'rise'},
  {from: 5, to: 5, C: Means, src: CPI_SRC, tr: 'push'},
  {from: 6, to: 6, C: Coaster, src: CPI_SRC, tr: 'fade'},
  {from: 7, to: 7, C: Halves, src: CPI_SRC, tr: 'fade'},
  {from: 8, to: 8, C: Escalator, src: '', tr: 'rise'},
  {from: 9, to: 11, C: MilkA, src: EX, tr: 'whip'},
  {from: 12, to: 13, C: MilkSD, src: EX, tr: 'push'},
  {from: 14, to: 14, C: WhySquare, src: EX, tr: 'rise'},
  {from: 15, to: 15, C: Clouds, src: '', tr: 'fade'},
  {from: 16, to: 16, C: OneMonth, src: CPI_SRC, tr: 'whip'},
  {from: 17, to: 17, C: Numbers, src: CPI_SRC, tr: 'push'},
  {from: 18, to: 18, C: Points, src: '', tr: 'rise'},
  {from: 19, to: 19, C: Bands, src: CPI_SRC, tr: 'fade'},
  {from: 20, to: 20, C: Ranges, src: CPI_SRC, tr: 'fade'},
  {from: 21, to: 21, C: WhySwing, src: '', tr: 'whip'},
  {from: 22, to: 22, C: SampleN, src: CPI_SRC, tr: 'rise'},
  {from: 23, to: 23, C: Analysts, src: 'Illustration', tr: 'push'},
  {from: 24, to: 24, C: Mistake, src: CPI_SRC, tr: 'whip'},
  {from: 25, to: 25, C: Quiz, src: EX, tr: 'rise'},
  {from: 26, to: 26, C: Takeaway, src: '', tr: 'push'},
  {from: 27, to: 27, C: Next, src: '', tr: 'rise'},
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
export const Ep2: React.FC = () => {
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
export const EP2_FRAMES = Math.ceil(T.dur * FPS);
