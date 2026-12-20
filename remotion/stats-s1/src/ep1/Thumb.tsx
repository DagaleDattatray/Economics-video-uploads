// Thumbnail, 1280x720: three lines, one amber box, one object (glasses, one overflowing), EP 01 badge.
import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Fonts, NAVY, AMBER, AMBER_L, WHITE, MUTED, font} from '../kit/kit';

const LV = [0.32, 0.4, 0.36, 0.45, 0.38, 1.0];
export const Thumb: React.FC = () => (
  <AbsoluteFill style={{background: `radial-gradient(900px 600px at 70% 45%, #1A2D52 0%, #0B1528 55%, ${NAVY} 100%)`}}>
    <Fonts />
    <div style={{position: 'absolute', left: 54, top: 46, fontFamily: font('K'), fontSize: 34, letterSpacing: 4, color: NAVY, background: AMBER, padding: '6px 16px', borderRadius: 10}}>EP 01</div>
    <div style={{position: 'absolute', left: 54, top: 132, lineHeight: 1.02}}>
      <div style={{fontFamily: font('K'), fontSize: 112, color: WHITE}}>MOST ARE</div>
      <div style={{fontFamily: font('K'), fontSize: 112, color: WHITE}}>BELOW</div>
      <div style={{fontFamily: font('K'), fontSize: 112, color: NAVY, background: AMBER, display: 'inline-block', padding: '0 18px', borderRadius: 16, marginTop: 8}}>AVERAGE</div>
    </div>
    <div style={{position: 'absolute', left: 58, top: 560, fontFamily: font('X'), fontSize: 40, color: AMBER_L}}>₹6,996 a month?</div>
    <svg width={1280} height={720} style={{position: 'absolute', inset: 0}}>
      {LV.map((l, i) => { const x = 700 + i * 92, top = 300, h = 300, w = 70; const full = i === 5;
        return <g key={i}>
          <rect x={x} y={top + h * (1 - Math.min(l, 1))} width={w} height={h * Math.min(l, 1)} rx={6} fill={full ? '#62B8F0' : '#4FA8E8'} opacity={0.95} />
          <rect x={x - 4} y={top - 6} width={w + 8} height={h + 10} rx={10} fill="none" stroke="#cfe0ff" strokeWidth={5} opacity={0.75} />
          {full && <path d={`M${x + w + 2},${top + 4} q16,40 6,110 q-6,60 10,200`} stroke="#8fd0ff" strokeWidth={9} fill="none" strokeLinecap="round" />}
        </g>; })}
      <line x1={680} x2={1250} y1={300 + 300 * (1 - 0.485)} y2={300 + 300 * (1 - 0.485)} stroke={AMBER} strokeWidth={7} strokeDasharray="20 12" />
    </svg>
    <div style={{position: 'absolute', left: 700, top: 640, fontFamily: font('X'), fontSize: 30, letterSpacing: 3, color: MUTED}}>STATISTICS IN PLAIN WORDS</div>
  </AbsoluteFill>
);
