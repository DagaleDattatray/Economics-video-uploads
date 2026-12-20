// Statistics in plain words, Episode 1: What an average hides. Master composition: scenes on the voice timeline,
// transitions, captions, brand and source tags. Audio is mixed separately and muxed after render.
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Fonts, Captions, Tags, NAVY, Word} from '../kit/kit';
import {T, SEC, FPS, R, Bg, Grain} from './lib';
import {Hook, Series, Survey, Mean} from './scenesA';
import {Glasses, Bars3D} from './scenes3d';
import {Cricket, Mode, Compare} from './scenesB';
import {Groups, FactSheet, Tools, Headline, Gauge, Takeaway} from './scenesC';

type Sc = {from: number; to: number; C: React.FC<{t: number}>; src: string; tr: 'fade' | 'push' | 'whip' | 'rise'};
const HCES = 'Source: MoSPI, Household Consumption Expenditure Survey 2023-24 (fact sheet, 27 Dec 2024)';
export const SCENES: Sc[] = [
  {from: 1, to: 1, C: Hook, src: HCES, tr: 'fade'},
  {from: 2, to: 2, C: Series, src: '', tr: 'push'},
  {from: 3, to: 4, C: Survey, src: HCES, tr: 'whip'},
  {from: 5, to: 5, C: Mean, src: 'Made-up example', tr: 'rise'},
  {from: 6, to: 7, C: Glasses, src: 'Made-up example', tr: 'push'},
  {from: 8, to: 12, C: Cricket, src: 'Made-up example', tr: 'whip'},
  {from: 13, to: 13, C: Mode, src: 'Made-up example', tr: 'rise'},
  {from: 14, to: 15, C: Compare, src: '', tr: 'push'},
  {from: 16, to: 16, C: Bars3D, src: HCES, tr: 'fade'},
  {from: 17, to: 23, C: Groups, src: HCES, tr: 'fade'},
  {from: 24, to: 24, C: FactSheet, src: HCES, tr: 'whip'},
  {from: 25, to: 25, C: Tools, src: '', tr: 'rise'},
  {from: 26, to: 26, C: Headline, src: 'Made-up example', tr: 'push'},
  {from: 27, to: 27, C: Gauge, src: HCES, tr: 'whip'},
  {from: 28, to: 28, C: Takeaway, src: '', tr: 'rise'},
];
export const sceneWindow = (s: Sc) => ({a: SEC(s.from).a, b: SEC(s.to).b});
const XF = 0.45;   // transition length (s)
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

export const Ep1: React.FC = () => {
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
export const EP1_FRAMES = Math.ceil(T.dur * FPS);
