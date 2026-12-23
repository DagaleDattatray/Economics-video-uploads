// Episode 2 scenes, sections 1-5 and 7-8: hook, series card, source, the 24 months, the means, the two halves.
import React from 'react';
import {Easing} from 'remotion';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, font} from '../kit/kit';
import {W, SS, SEC, R, pop, cl, lerp, KLine, Lbl, TermCard, NOTE, PANEL, SLATE, TEAL, CORAL} from './lib';
import {Chart, Legend, X, Y, BOX, VEGC, CERC} from './chart';
import {CER, VEG, LABELS, MC, MV, MV24, MV25} from './data';

const pct = (v: number, d = 1) => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(d) + '%';
// a callout pinned to a chart point
export const Pin: React.FC<{t: number; at: number; x: number; y: number; text: string; sub?: string; color: string; dx?: number; dy?: number; until?: number}> =
  ({t, at, x, y, text, sub, color, dx = 0, dy = -90, until = 1e9}) => {
  const p = pop(t, at); if (p <= 0) return null; const o = cl(p) * (1 - R(t, until, 0.3));
  return (
    <>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: o}}>
        <circle cx={x} cy={y} r={13 * p} fill="none" stroke={color} strokeWidth={4} />
        <line x1={x} y1={y + (dy < 0 ? -14 : 14)} x2={x + dx * p} y2={y + dy * p * 0.72} stroke={color} strokeWidth={3} />
      </svg>
      <div style={{position: 'absolute', left: x + dx, top: y + dy, transform: `translate(-50%,-50%) scale(${0.8 + 0.2 * p})`, opacity: o, textAlign: 'center',
        background: PANEL, border: `2px solid ${color}88`, borderRadius: 16, padding: '10px 20px', whiteSpace: 'nowrap', boxShadow: '0 18px 40px rgba(0,0,0,0.45)'}}>
        <div style={{fontFamily: font('K'), fontSize: 44, color, lineHeight: 1.05}}>{text}</div>
        {sub && <div style={{fontFamily: font('S'), fontSize: 22, color: MUTED}}>{sub}</div>}
      </div>
    </>
  );
};
// a chip with a value
export const Chip: React.FC<{t: number; at: number; x: number; y: number; label: string; value: string; color: string; until?: number; size?: number}> =
  ({t, at, x, y, label, value, color, until = 1e9, size = 64}) => {
  const p = pop(t, at); if (p <= 0) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${0.8 + 0.2 * p})`, opacity: cl(p) * (1 - R(t, until, 0.3)),
    background: PANEL, border: `2px solid ${color}77`, borderRadius: 22, padding: '14px 30px', textAlign: 'center', boxShadow: '0 24px 60px rgba(0,0,0,0.5)'}}>
    <div style={{fontFamily: font('X'), fontSize: 24, letterSpacing: 4, color: MUTED}}>{label}</div>
    <div style={{fontFamily: font('K'), fontSize: size, color, lineHeight: 1.05}}>{value}</div>
  </div>;
};

// ---------- 1. hook ----------
export const Hook: React.FC<{t: number}> = ({t}) => {
  const tV = W(1, 'vegetables'), tF = W(1, 'forty'), tY = W(1, 'One'), tL = W(1, 'less'), tC = W(1, 'cereal'), tAv = W(1, 'average'), tH = W(1, 'How');
  const drawV = lerp(1, 10, R(t, tV - 0.3, 1.6)) + 14 * R(t, tY, 1.8, Easing.inOut(Easing.quad));
  const drawC = 24 * R(t, tC - 0.2, 2.0, Easing.inOut(Easing.quad));
  const q = R(t, tH - 0.4, 0.5);
  return (
    <>
      <div style={{position: 'absolute', inset: 0, opacity: 1 - q * 0.75, filter: q > 0.01 ? `blur(${q * 3}px)` : undefined}}>
        <Chart t={t} drawV={drawV} drawC={drawC} meanV={R(t, tAv, 0.8)} meanC={R(t, tAv + 0.2, 0.8)} axis={R(t, 0, 0.6)} />
        <Legend o={R(t, tV, 0.5)} />
        <Pin t={t} at={tF - 0.1} x={X(9)} y={Y(VEG[9])} text="+42.2%" sub="Oct 2024 vs a year before" color={VEGC} dx={-260} dy={10} />
        <Pin t={t} at={tL - 0.3} x={X(21)} y={Y(VEG[21])} text="−27.6%" sub="Oct 2025 vs a year before" color={CORAL} dx={-230} dy={40} />
        <Chip t={t} at={tAv + 0.1} x={1790} y={Y(MV) - 40} label="AVG" value={pct(MV)} color={AMBER_L} size={44} />
        <Chip t={t} at={tAv + 0.4} x={1790} y={Y(MC) + 60} label="AVG" value={pct(MC)} color={CERC} size={44} />
      </div>
      <KLine t={t} at={tH - 0.2} y={430} size={84} text="Same average." hi={['average.']} />
      <KLine t={t} at={tH + 0.2} y={560} size={70} text="So why does one feel worse?" color={AMBER_L} />
    </>
  );
};

// ---------- 2. series card ----------
export const Series: React.FC<{t: number}> = ({t}) => {
  const s = SEC(2).s, tLast = W(2, 'Last'), tSp = W(2, 'spread'), tSw = W(2, 'swing');
  const p = pop(t, s - 0.1);
  return (
    <>
      <div style={{position: 'absolute', left: 960, top: 330, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * p})`, opacity: cl(p), textAlign: 'center'}}>
        <div style={{display: 'inline-block', fontFamily: font('K'), fontSize: 30, letterSpacing: 6, color: NAVY, background: AMBER, padding: '6px 18px', borderRadius: 10}}>EP 02</div>
        <div style={{fontFamily: font('K'), fontSize: 120, color: WHITE, letterSpacing: 2, marginTop: 18}}>STATISTICS</div>
        <div style={{fontFamily: font('X'), fontSize: 42, color: AMBER_L, letterSpacing: 10}}>IN PLAIN WORDS</div>
      </div>
      <Chip t={t} at={tLast - 0.1} x={600} y={680} label="LAST TIME, EP 01" value="the average" color={MUTED} size={46} until={tSp - 0.6} />
      <KLine t={t} at={tSp - 0.3} y={620} size={130} text="spread" hi={['spread']} />
      <KLine t={t} at={tSw - 0.3} y={800} size={46} text="how much numbers swing around their average" color={MUTED} weight="X" />
    </>
  );
};

// ---------- 3. where the numbers come from ----------
export const Source: React.FC<{t: number}> = ({t}) => {
  const s = SEC(3).s, tTr = W(3, 'tracks'), tGr = W(3, 'group'), tYr = W(3, 'yearly');
  const items = ['rice', 'milk', 'vegetables', 'cooking gas', 'rent', 'bus fares', 'medicines', 'school fees'];
  const tile = (x: number, lab: string, idx: number, c: string, at: number) => {
    const p = pop(t, at); if (p <= 0) return null;
    return <div style={{position: 'absolute', left: x, top: 640, transform: `translate(-50%,-50%) scale(${0.8 + 0.2 * p})`, opacity: cl(p), width: 360, padding: '22px 0',
      borderRadius: 22, background: PANEL, border: `2px solid ${c}88`, textAlign: 'center'}}>
      <div style={{fontFamily: font('X'), fontSize: 26, color: MUTED, letterSpacing: 3}}>{lab}</div>
      <div style={{fontFamily: font('K'), fontSize: 64, color: c}}>{idx.toFixed(1)}</div>
      <div style={{fontFamily: font('S'), fontSize: 22, color: MUTED}}>price index, vegetables</div>
    </div>;
  };
  const arr = R(t, tYr - 0.2, 0.6);
  return (
    <>
      <KLine t={t} at={s - 0.1} y={170} size={60} text="Consumer price index" hi={['price']} until={tGr - 0.3} />
      <div style={{position: 'absolute', left: 160, right: 160, top: 300, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 20, opacity: 1 - R(t, tGr - 0.3, 0.4)}}>
        {items.map((c, i) => { const q = pop(t, tTr + i * 0.18); return <div key={c} style={{fontFamily: font('X'), fontSize: 38, color: WHITE, background: PANEL,
          border: `2px solid ${SLATE}`, padding: '14px 28px', borderRadius: 16, opacity: cl(q), transform: `translateY(${(1 - q) * 40}px)`}}>{c}</div>; })}
      </div>
      {t > tGr - 0.3 && <>
        {tile(640, 'NOV 2024', 278.8, MUTED, tGr)}
        {tile(1280, 'NOV 2025', 216.9, VEGC, tGr + 0.4)}
        <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: arr}}>
          <path d={`M840,640 L${lerp(840, 1080, arr)},640`} stroke={AMBER_L} strokeWidth={6} />
          <path d="M1060,620 L1090,640 L1060,660" fill="none" stroke={AMBER_L} strokeWidth={6} opacity={arr > 0.95 ? 1 : 0} />
        </svg>
        <Chip t={t} at={tYr + 0.3} x={960} y={850} label="YEARLY INFLATION RATE" value="−22.2%" color={CORAL} size={60} />
        <TermCard t={t} at={tYr} y={190} term="INFLATION RATE" means="how much higher prices are than a year earlier" />
        <NOTE t={t} at={tGr + 0.6} y={480} text="All-India index, base 2012 = 100, Combined (MoSPI press release for November 2025)" />
      </>}
    </>
  );
};

// ---------- 4. two groups, 24 months ----------
export const Months: React.FC<{t: number}> = ({t}) => {
  const s = SEC(4).s, tCer = W(4, 'cereals'), tVeg = W(4, 'vegetables'), tEach = W(4, 'Each'), tMk = W(4, 'makes');
  const row = (vals: number[], y: number, c: string, at: number, name: string, sub: string) => (
    <>
      <div style={{position: 'absolute', left: 125, top: y - 70, opacity: R(t, at - 0.3, 0.4), fontFamily: font('K'), fontSize: 40, color: c}}>{name}
        <span style={{fontFamily: font('S'), fontSize: 26, color: MUTED, marginLeft: 18}}>{sub}</span></div>
      {vals.map((v, i) => { const p = pop(t, Math.min(at, s + 0.6 + (y > 500 ? 0.5 : 0)) + i * 0.04); if (p <= 0) return null; const fill = R(t, tEach + i * 0.05, 0.4);
        return <div key={i} style={{position: 'absolute', left: 125 + i * 70, top: y, width: 64, height: 92, borderRadius: 10, background: PANEL,
          border: `2px solid ${c}55`, opacity: cl(p), transform: `scale(${0.8 + 0.2 * p})`, textAlign: 'center', overflow: 'hidden'}}>
          <div style={{fontFamily: font('X'), fontSize: 14, color: MUTED, marginTop: 6}}>{LABELS[i].slice(0, 3).toUpperCase()}</div>
          <div style={{fontFamily: font('K'), fontSize: 18, letterSpacing: -0.5, color: v < 0 ? CORAL : c, marginTop: 16, opacity: fill}}>{v > 0 ? '+' : ''}{v.toFixed(1)}</div>
        </div>; })}
    </>
  );
  return (
    <>
      <KLine t={t} at={s} y={150} size={56} text="Jan 2024 to Dec 2025: 24 months" hi={['24']} />
      {row(CER, 380, CERC, tCer - 0.2, 'CEREALS', 'rice, wheat, flour and other grains')}
      {row(VEG, 650, VEGC, tVeg - 0.2, 'VEGETABLES', '')}
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, s, 0.6)}}>
        <line x1={125 + 12 * 70 - 3} x2={125 + 12 * 70 - 3} y1={330} y2={760} stroke="#22324F" strokeWidth={2} strokeDasharray="6 8" />
      </svg>
      <Lbl x={125 + 6 * 70 - 3} y={800} text="2024" size={28} color={MUTED} w="X" o={R(t, s + 0.8, 0.5)} />
      <Lbl x={125 + 18 * 70 - 3} y={800} text="2025" size={28} color={MUTED} w="X" o={R(t, s + 0.8, 0.5)} />
      <KLine t={t} at={tMk - 0.1} y={870} size={42} text="24 numbers for cereals, 24 for vegetables" color={MUTED} weight="X" />
      <NOTE t={t} at={tEach} y={868} until={tMk - 0.4} text="% change on the same month a year earlier, as first published each month" />
    </>
  );
};

// ---------- 5. the averages ----------
export const Means: React.FC<{t: number}> = ({t}) => {
  const s = SEC(5).s, tAdd = W(5, 'Add'), tMc = W(5, 'five'), tVg = W(5, 'six'), tIf = W(5, 'If');
  const sum = R(t, tAdd, 1.2);
  return (
    <>
      <KLine t={t} at={s - 0.1} y={150} size={56} text="mean = add up 24 rates, divide by 24" hi={['mean']} />
      <Chip t={t} at={tMc - 0.3} x={620} y={500} label="CEREALS · MEAN" value={'+' + MC.toFixed(1) + '%'} color={CERC} size={130} />
      <Chip t={t} at={tVg - 0.3} x={1300} y={500} label="VEGETABLES · MEAN" value={'+' + MV.toFixed(1) + '%'} color={VEGC} size={130} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 280, textAlign: 'center', opacity: sum * (1 - R(t, tMc - 0.4, 0.3)), fontFamily: font('S'), fontSize: 30, lineHeight: 1.6, color: MUTED}}>
        {CER.slice(0, 12).map((v) => v.toFixed(1)).join(' + ')} +<br />{CER.slice(12).map((v) => v.toFixed(1)).join(' + ')}
      </div>
      <KLine t={t} at={tIf} y={760} size={54} text="only one point apart" hi={['one', 'point']} color={AMBER_L} />
    </>
  );
};

// ---------- 7. two halves ----------
export const Halves: React.FC<{t: number}> = ({t}) => {
  const s = SEC(7).s, t24 = W(7, 'twenty', 0), tBel = W(7, 'below'), tPut = W(7, 'Put'), tCalm = W(7, 'calm');
  const h1 = R(t, t24, 0.8), h2 = R(t, tBel - 0.4, 0.8), m = R(t, tCalm - 0.6, 0.9, Easing.inOut(Easing.cubic));
  const y24 = lerp(Y(MV24), Y(MV), m), y25 = lerp(Y(MV25), Y(MV), m);
  return (
    <>
      <Chart t={t} drawV={24} drawC={24} dimC={1} dots={1} axis={1} />
      <Legend o={1} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <line x1={X(0)} x2={lerp(X(0), X(11), h1)} y1={y24} y2={y24} stroke={VEGC} strokeWidth={6} strokeDasharray="16 10" />
        <line x1={X(12)} x2={lerp(X(12), X(23), h2)} y1={y25} y2={y25} stroke={CORAL} strokeWidth={6} strokeDasharray="16 10" />
      </svg>
      <Chip t={t} at={t24 + 0.4} x={X(5.5)} y={Y(MV24) - 110} label="2024 AVERAGE" value={'+' + MV24.toFixed(1) + '%'} color={VEGC} size={50} until={tCalm - 0.6} />
      <Chip t={t} at={tBel} x={X(14)} y={Y(MV25) + 100} label="2025 AVERAGE" value={'−' + Math.abs(MV25).toFixed(1) + '%'} color={CORAL} size={50} until={tCalm - 0.6} />
      <Chip t={t} at={tCalm} x={1790} y={Y(MV) - 70} label="BOTH YEARS" value={'+' + MV.toFixed(1) + '%'} color={AMBER_L} size={50} />
      <NOTE t={t} at={tPut} y={905} text="(26.8% − 13.9%) ÷ 2 ≈ 6.5%" />
    </>
  );
};

// ---------- 8. why the average misses it ----------
export const Escalator: React.FC<{t: number}> = ({t}) => {
  const s = SEC(8).s, tEsc = W(8, 'escalator'), tRol = W(8, 'roller'), tSp = W(8, 'spread'), tFew = W(8, 'few');
  const e = R(t, tEsc - 0.3, 1.4), r = R(t, tRol - 0.3, 1.6);
  const coaster = (k: number) => { const pts: string[] = []; for (let i = 0; i <= 60 * k; i++) { const x = 1040 + i * 12; const y = 560 - 150 * Math.sin(i / 6) * Math.exp(-i / 90) - 40 * Math.sin(i / 2.3); pts.push(`${x},${y}`); } return pts.length > 1 ? 'M' + pts.join(' L') : ''; };
  return (
    <>
      <KLine t={t} at={s - 0.1} y={160} size={54} text="The average says nothing about the ride" hi={['ride']} until={tSp - 0.4} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {e > 0.005 && <path d={`M160,700 L${lerp(160, 820, e)},${lerp(700, 470, e)}`} stroke={CERC} strokeWidth={10} strokeLinecap="round" />}
        {Array.from({length: 11}, (_, i) => i / 10).filter((k) => e > 0.005 && k <= e).map((k, i) => <line key={i} x1={160 + 660 * k} y1={700 - 230 * k} x2={160 + 660 * k} y2={720 - 230 * k} stroke={CERC} strokeWidth={4} opacity={0.6} />)}
        <path d={coaster(r)} fill="none" stroke={VEGC} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />
      </svg>
      <Lbl x={490} y={800} text="cereals: a slow escalator" size={40} w="K" color={CERC} o={e} />
      <Lbl x={1400} y={800} text="vegetables: a roller coaster" size={40} w="K" color={VEGC} o={r} />
      <KLine t={t} at={tSp - 0.2} y={150} size={96} text="spread" hi={['spread']} />
      <KLine t={t} at={tFew - 0.2} y={300} size={40} text="range · deviation · standard deviation" color={MUTED} weight="X" />
    </>
  );
};
