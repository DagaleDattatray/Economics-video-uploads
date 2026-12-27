// Episode 3 thumbnail, 1280x720: EP 03 badge, three lines, one strong object (the age histogram 20-70 with spikes), house navy and amber.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Fonts, NAVY, AMBER, AMBER_L, WHITE, MUTED, font} from '../kit/kit';
import {AGES} from './data';
export const Thumb3: React.FC = () => {
  const from = 20, to = 70, x0 = 640, x1 = 1250, yb = 600, h = 470, bw = (x1 - x0) / (to - from + 1);
  const max = Math.max(...AGES.slice(from, to + 1));
  return (
    <AbsoluteFill style={{background: `radial-gradient(900px 600px at 70% 40%, #13213D, ${NAVY})`}}>
      <Fonts />
      <svg width={1280} height={720} style={{position: 'absolute', inset: 0}}>
        {AGES.slice(from, to + 1).map((v, j) => { const a = from + j, hh = (v / max) * h;
          return <rect key={a} x={x0 + j * bw + 1} y={yb - hh} width={bw - 2} height={hh} rx={2} fill={a % 10 === 0 ? AMBER : a % 5 === 0 ? '#3CC6B8' : '#3D5A88'} />; })}
        <line x1={x0} x2={x1} y1={yb} y2={yb} stroke="#2A3B5C" strokeWidth={3} />
        {[30, 40, 50, 60].map((a) => <text key={a} x={x0 + (a - from + 0.5) * bw} y={yb + 40} fill={AMBER_L} fontSize={30} fontFamily={font('K')} textAnchor="middle">{a}</text>)}
      </svg>
      <div style={{position: 'absolute', left: 50, top: 40, fontFamily: font('K'), fontSize: 34, letterSpacing: 5, color: NAVY, background: AMBER, padding: '6px 16px', borderRadius: 10}}>EP 03</div>
      <div style={{position: 'absolute', left: 50, top: 170, fontFamily: font('K'), fontSize: 92, lineHeight: 1.04, color: WHITE}}>WHY SO<br />MANY<br />
        <span style={{background: AMBER, color: NAVY, padding: '0 14px', borderRadius: 14}}>AGE 30?</span></div>
      <div style={{position: 'absolute', left: 54, top: 560, fontFamily: font('X'), fontSize: 34, color: AMBER_L}}>India's ages, Census 2011</div>
      <div style={{position: 'absolute', left: 54, top: 610, fontFamily: font('S'), fontSize: 26, color: MUTED}}>Statistics in plain words</div>
    </AbsoluteFill>
  );
};
