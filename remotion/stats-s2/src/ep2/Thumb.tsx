// Episode 2 thumbnail, 1280x720: EP 02 badge, three words, one strong object (two price lines), house navy and amber.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Fonts, NAVY, AMBER, AMBER_L, WHITE, MUTED, font} from '../kit/kit';
import {CER, VEG} from './data';
export const Thumb2: React.FC = () => {
  const X = (i: number) => 650 + i * 26.3, Y = (v: number) => 400 - v * 6.2;
  const p = (v: number[]) => 'M' + v.map((y, i) => `${X(i)},${Y(y)}`).join(' L');
  return (
    <AbsoluteFill style={{background: `radial-gradient(900px 600px at 70% 40%, #13213D, ${NAVY})`}}>
      <Fonts />
      <svg width={1280} height={720} style={{position: 'absolute', inset: 0}}>
        <line x1={640} x2={1255} y1={Y(0)} y2={Y(0)} stroke="#2A3B5C" strokeWidth={3} />
        <path d={p(CER)} fill="none" stroke="#3CC6B8" strokeWidth={12} strokeLinejoin="round" strokeLinecap="round" />
        <path d={p(VEG)} fill="none" stroke={AMBER} strokeWidth={14} strokeLinejoin="round" strokeLinecap="round" />
      </svg>
      <div style={{position: 'absolute', left: 50, top: 40, fontFamily: font('K'), fontSize: 34, letterSpacing: 5, color: NAVY, background: AMBER, padding: '6px 16px', borderRadius: 10}}>EP 02</div>
      <div style={{position: 'absolute', left: 50, top: 170, fontFamily: font('K'), fontSize: 96, lineHeight: 1.02, color: WHITE}}>SAME<br />AVERAGE<br />
        <span style={{background: AMBER, color: NAVY, padding: '0 14px', borderRadius: 14}}>WILD RIDE</span></div>
      <div style={{position: 'absolute', left: 54, top: 560, fontFamily: font('X'), fontSize: 34, color: AMBER_L}}>Vegetables vs cereals</div>
      <div style={{position: 'absolute', left: 54, top: 610, fontFamily: font('S'), fontSize: 26, color: MUTED}}>Statistics in plain words</div>
    </AbsoluteFill>
  );
};
