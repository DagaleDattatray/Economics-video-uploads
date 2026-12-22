// The two price lines (cereals, vegetables) on one chart, drawn month by month, with optional overlays.
import React from 'react';
import {AMBER, AMBER_L, MUTED, WHITE, font} from '../kit/kit';
import {cl, lerp, TEAL, CORAL, SLATE} from './lib';
import {CER, VEG, LABELS, MC, MV, SC, SV} from './data';

export type ChartBox = {x0: number; x1: number; y0: number; y1: number; lo: number; hi: number};
export const BOX: ChartBox = {x0: 250, x1: 1670, y0: 250, y1: 820, lo: -30, hi: 45};
export const X = (i: number, b = BOX) => b.x0 + (i / 23) * (b.x1 - b.x0);
export const Y = (v: number, b = BOX) => b.y0 + ((b.hi - v) / (b.hi - b.lo)) * (b.y1 - b.y0);
export const VEGC = AMBER, CERC = TEAL;

function path(vals: number[], k: number, b: ChartBox) {
  // k: how many months drawn (fractional)
  const n = Math.max(0, Math.min(23, k)); const pts: string[] = [];
  for (let i = 0; i <= Math.floor(n); i++) pts.push(`${X(i, b)},${Y(vals[i], b)}`);
  const f = n - Math.floor(n);
  if (f > 0 && Math.floor(n) < 23) { const i = Math.floor(n); pts.push(`${lerp(X(i, b), X(i + 1, b), f)},${lerp(Y(vals[i], b), Y(vals[i + 1], b), f)}`); }
  return pts.length > 1 ? 'M' + pts.join(' L') : '';
}
export const Chart: React.FC<{t: number; o?: number; drawV?: number; drawC?: number; b?: ChartBox; meanV?: number; meanC?: number;
  bandV?: number; bandC?: number; dimV?: number; dimC?: number; axis?: number; dots?: number; years?: number}> =
  ({o = 1, drawV = 24, drawC = 24, b = BOX, meanV = 0, meanC = 0, bandV = 0, bandC = 0, dimV = 0, dimC = 0, axis = 1, dots = 0, years = 1}) => {
  const ticks = [-20, 0, 20, 40];
  return (
    <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: o}}>
      <g opacity={axis}>
        {ticks.map((v) => <g key={v}>
          <line x1={b.x0 - 20} x2={b.x1 + 20} y1={Y(v, b)} y2={Y(v, b)} stroke={v === 0 ? '#5B6F94' : '#22324F'} strokeWidth={v === 0 ? 2.5 : 1.5} />
          <text x={b.x0 - 34} y={Y(v, b) + 9} textAnchor="end" fill={MUTED} style={{fontFamily: font('S'), fontSize: 24}}>{v > 0 ? `+${v}%` : `${v}%`}</text>
        </g>)}
        {years > 0 && [0, 12].map((i) => <text key={i} x={X(i, b) + (X(11, b) - X(0, b)) / 2} y={b.y1 + 54} textAnchor="middle" fill={MUTED} opacity={years}
          style={{fontFamily: font('X'), fontSize: 26, letterSpacing: 3}}>{i === 0 ? '2024' : '2025'}</text>)}
        <line x1={(X(11, b) + X(12, b)) / 2} x2={(X(11, b) + X(12, b)) / 2} y1={b.y0 - 10} y2={b.y1 + 20} stroke="#22324F" strokeWidth={2} strokeDasharray="6 8" />
      </g>
      {bandV > 0 && <rect x={b.x0} y={Y(MV + SV, b)} width={(b.x1 - b.x0) * bandV} height={Y(MV - SV, b) - Y(MV + SV, b)} fill={VEGC} opacity={0.13} />}
      {bandC > 0 && <rect x={b.x0} y={Y(MC + SC, b)} width={(b.x1 - b.x0) * bandC} height={Y(MC - SC, b) - Y(MC + SC, b)} fill={CERC} opacity={0.2} />}
      <path d={path(CER, drawC - 1, b)} fill="none" stroke={CERC} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" opacity={1 - dimC * 0.75} />
      <path d={path(VEG, drawV - 1, b)} fill="none" stroke={VEGC} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" opacity={1 - dimV * 0.75} />
      {dots > 0 && CER.map((v, i) => i < drawC && <circle key={'c' + i} cx={X(i, b)} cy={Y(v, b)} r={6} fill={CERC} opacity={dots * (1 - dimC * 0.75)} />)}
      {dots > 0 && VEG.map((v, i) => i < drawV && <circle key={'v' + i} cx={X(i, b)} cy={Y(v, b)} r={6} fill={VEGC} opacity={dots * (1 - dimV * 0.75)} />)}
      {meanC > 0 && <line x1={b.x0} x2={lerp(b.x0, b.x1, meanC)} y1={Y(MC, b)} y2={Y(MC, b)} stroke={CERC} strokeWidth={3.5} strokeDasharray="14 10" />}
      {meanV > 0 && <line x1={b.x0} x2={lerp(b.x0, b.x1, meanV)} y1={Y(MV, b)} y2={Y(MV, b)} stroke={AMBER_L} strokeWidth={3.5} strokeDasharray="14 10" />}
    </svg>
  );
};
// legend chips at top left of the chart
export const Legend: React.FC<{o: number; x?: number; y?: number}> = ({o, x = 250, y = 190}) => (
  <div style={{position: 'absolute', left: x, top: y, display: 'flex', gap: 34, opacity: o, fontFamily: font('X'), fontSize: 26, letterSpacing: 2}}>
    <span style={{color: VEGC}}>■ VEGETABLES</span><span style={{color: CERC}}>■ CEREALS</span>
  </div>
);
export const monthIdx = (lab: string) => LABELS.indexOf(lab);
export {CORAL, SLATE, WHITE, cl};
