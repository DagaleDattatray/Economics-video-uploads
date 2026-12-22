// Episode 2, sections 9-15: the made-up milkmen example (range, deviations, squares, variance, standard deviation).
import React from 'react';
import {Easing} from 'remotion';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, font} from '../kit/kit';
import {W, SS, SEC, R, pop, cl, lerp, KLine, Lbl, TermCard, Example, NOTE, PANEL, SLATE, TEAL, CORAL} from './lib';
import {Chip} from './scenesA';

export const A = [-5, -2, 0, 2, 5], B = [-60, -30, 0, 30, 60];
const MX = (m: number) => 960 + m * 9;
const YA = 430, YB = 720;
const hhmm = (m: number) => { const tot = 7 * 60 + m; return `${Math.floor(tot / 60)}:${String(tot % 60).padStart(2, '0')}`; };
// milk can icon
const Can: React.FC<{x: number; y: number; c: string; s?: number; o?: number}> = ({x, y, c, s = 1, o = 1}) => (
  <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
    <path d="M-16,-46 L16,-46 L20,-34 L20,0 Q20,6 14,6 L-14,6 Q-20,6 -20,0 L-20,-34 Z" fill={c} />
    <rect x={-11} y={-56} width={22} height={10} rx={3} fill={c} />
    <rect x={-20} y={-26} width={40} height={6} fill={NAVY} opacity={0.35} />
  </g>
);
const Axis: React.FC<{o: number}> = ({o}) => (
  <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: o}}>
    {[YA, YB].map((y) => <g key={y}>
      <line x1={MX(-66)} x2={MX(66)} y1={y} y2={y} stroke="#2A3B5C" strokeWidth={3} />
      {[-60, -30, 0, 30, 60].map((m) => <g key={m}><line x1={MX(m)} x2={MX(m)} y1={y - 8} y2={y + 8} stroke="#4A5E85" strokeWidth={3} />
        <text x={MX(m)} y={y + 44} textAnchor="middle" fill={MUTED} style={{fontFamily: font('S'), fontSize: 24}}>{hhmm(m)}</text></g>)}
    </g>)}
    <line x1={MX(0)} x2={MX(0)} y1={YA - 150} y2={YB + 20} stroke={AMBER_L} strokeWidth={3} strokeDasharray="10 8" />
  </svg>
);
const rowLabel = (t: number, at: number, y: number, name: string, c: string) =>
  <div style={{position: 'absolute', left: 130, top: y - 58, opacity: R(t, at, 0.4), fontFamily: font('K'), fontSize: 34, color: c}}>{name}</div>;

// ---------- 9-11: two milkmen, same average, the range ----------
export const MilkA: React.FC<{t: number}> = ({t}) => {
  const s9 = SEC(9).s, tAv = W(9, 'average'), tFirst = W(9, 'first'), tSec = W(9, 'second');
  const aT = [W(9, 'five'), W(9, 'two'), W(9, 'exactly'), W(9, 'two', 1), W(9, 'five', 1)];
  const bT = [W(9, 'hour'), W(9, 'half'), W(9, 'exactly', 1), W(9, 'half', 1), W(9, 'hour', 3)];
  const tCan = W(10, 'cancel'), tBoth = W(10, 'Both'), tTea = W(10, 'tea');
  const tRange = W(11, 'range'), tLarg = W(11, 'largest'), tTen = W(11, 'ten'), tTwoH = W(11, 'two'), tIgn = W(11, 'ignores');
  const bars = R(t, tCan - 0.6, 0.6) * (1 - R(t, tRange - 0.5, 0.4));
  const rg = R(t, tLarg - 0.2, 0.6), mid = R(t, tIgn - 0.2, 0.5) * (1 - R(t, SEC(11).e + 0.2, 0.3));
  return (
    <>
      <Example t={t} at={s9} />
      <Axis o={R(t, s9 + 0.2, 0.5)} />
      <Lbl x={MX(0)} y={YA - 172} text="7:00 average" size={28} w="X" color={AMBER_L} o={R(t, tAv, 0.4)} />
      {rowLabel(t, tFirst - 0.3, YA, 'MILKMAN A', TEAL)}
      {rowLabel(t, tSec - 0.3, YB, 'MILKMAN B', AMBER)}
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {A.map((m, i) => { const p = pop(t, aT[i] - 0.05); const o = i === 0 || i === 4 ? 1 : 1 - mid * 0.75; return p > 0 && <g key={'a' + i}>
          <rect x={Math.min(MX(0), MX(m))} y={YA - 14 - 34 * bars} width={Math.abs(MX(m) - MX(0))} height={10} fill={m < 0 ? TEAL : CORAL} opacity={bars * 0.9} />
          <Can x={MX(m)} y={YA - 12 - 60 * (1 - cl(p))} c={TEAL} s={0.9} o={cl(p) * o} /></g>; })}
        {B.map((m, i) => { const p = pop(t, bT[i] - 0.05); const o = i === 0 || i === 4 ? 1 : 1 - mid * 0.75; return p > 0 && <g key={'b' + i}>
          <rect x={Math.min(MX(0), MX(m))} y={YB - 14 - 34 * bars} width={Math.abs(MX(m) - MX(0))} height={10} fill={m < 0 ? TEAL : CORAL} opacity={bars * 0.9} />
          <Can x={MX(m)} y={YB - 12 - 60 * (1 - cl(p))} c={AMBER} s={0.9} o={cl(p) * o} /></g>; })}
        {rg > 0 && <>
          <path d={`M${MX(-5)},${YA + 76} L${MX(-5)},${YA + 90} L${lerp(MX(-5), MX(5), rg)},${YA + 90}`} fill="none" stroke={TEAL} strokeWidth={4} />
          <path d={`M${MX(-60)},${YB + 76} L${MX(-60)},${YB + 90} L${lerp(MX(-60), MX(60), rg)},${YB + 90}`} fill="none" stroke={AMBER} strokeWidth={4} />
        </>}
      </svg>
      <Lbl x={MX(0)} y={YA - 98} text="early" size={22} color={TEAL} o={bars} anchor="r" />
      <Lbl x={MX(0) + 8} y={YA - 98} text="  late" size={22} color={CORAL} o={bars} anchor="l" />
      <Chip t={t} at={tBoth - 0.1} x={1690} y={YA - 20} label="AVERAGE" value="7:00" color={TEAL} size={50} until={tRange - 0.4} />
      <Chip t={t} at={tBoth + 0.2} x={1690} y={YB - 20} label="AVERAGE" value="7:00" color={AMBER} size={50} until={tRange - 0.4} />
      <KLine t={t} at={tTea - 0.4} y={140} size={46} text="Only one of them lets you plan your tea" color={AMBER_L} weight="X" until={tRange - 0.4} />
      <TermCard t={t} at={tRange - 0.2} y={120} term="RANGE" means="largest value minus smallest value" />
      <Chip t={t} at={tTen - 0.2} x={1690} y={YA - 20} label="RANGE" value="10 min" color={TEAL} size={50} />
      <Chip t={t} at={tTwoH - 0.2} x={1690} y={YB - 20} label="RANGE" value="2 hours" color={AMBER} size={50} />
      <NOTE t={t} at={tIgn} y={905} text="the range looks only at the two most extreme days" />
    </>
  );
};

// ---------- 12-13: deviations, squares, variance, standard deviation ----------
export const MilkSD: React.FC<{t: number}> = ({t}) => {
  const s12 = SEC(12).s, tDev = W(12, 'deviations'), tZero = W(12, 'zero'), tSq = W(12, 'square'), tBig = W(12, 'big');
  const tAvg = W(13, 'average'), tVar = W(13, 'variance'), tRoot = W(13, 'root'), tSD = W(13, 'standard'), tA = W(13, 'three'), tB = W(13, 'forty'), tTw = W(13, 'twelve');
  const sq = R(t, tSq - 0.2, 0.8), avg = R(t, tAvg - 0.2, 0.6);
  const col = (vals: number[], x0: number, c: string, name: string) => (
    <>
      <Lbl x={x0 + 300} y={250} text={name} size={34} w="K" color={c} o={R(t, s12, 0.4)} />
      {vals.map((v, i) => { const p = pop(t, tDev + i * 0.12); if (p <= 0) return null; const y = 330 + i * 86;
        const side = v * (c === TEAL ? 7 : 1.1);
        return <React.Fragment key={i}>
          <div style={{position: 'absolute', left: x0, top: y, width: 600, height: 70, opacity: cl(p)}}>
            <div style={{position: 'absolute', left: 300 + Math.min(0, side), top: 22, width: Math.abs(side), height: 24, background: v < 0 ? TEAL : CORAL, opacity: 0.85 * (1 - sq * 0.7), borderRadius: 6}} />
            <div style={{position: 'absolute', left: 300 - 1, top: 6, width: 3, height: 56, background: AMBER_L}} />
            <div style={{position: 'absolute', left: 0, width: 170, top: 14, fontFamily: font('K'), fontSize: 34, color: WHITE, textAlign: 'right'}}>{v > 0 ? '+' : ''}{v}</div>
            <div style={{position: 'absolute', left: 430, top: 14, fontFamily: font('K'), fontSize: 34, color: AMBER_L, opacity: sq}}>{(v * v).toLocaleString('en-IN')}</div>
          </div>
        </React.Fragment>; })}
    </>
  );
  const vA = 11.6, vB = 1800;
  return (
    <>
      <Example t={t} at={s12} />
      <TermCard t={t} at={tDev - 0.2} y={120} term="DEVIATION" means="distance from the average" until={tSq - 0.3} />
      <TermCard t={t} at={tSq - 0.2} y={120} term="SQUARE" means="every distance turns positive, big misses weigh more" until={tAvg - 0.3} />
      {col(A, 140, TEAL, 'MILKMAN A (minutes)')}
      {col(B, 1040, AMBER, 'MILKMAN B (minutes)')}
      <Lbl x={440} y={800} text="sum = 0" size={34} w="K" color={MUTED} o={R(t, tZero - 0.2, 0.4) * (1 - sq)} />
      <Lbl x={1340} y={800} text="sum = 0" size={34} w="K" color={MUTED} o={R(t, tZero - 0.2, 0.4) * (1 - sq)} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 760, opacity: avg, display: 'flex', justifyContent: 'space-around', fontFamily: font('K'), color: WHITE}}>
        {[[vA, TEAL, '58 ÷ 5'], [vB, AMBER, '9,000 ÷ 5']].map(([v, c, f], i) => (
          <div key={i} style={{textAlign: 'center', width: 760}}>
            <div style={{fontSize: 30, color: MUTED}}>{`average of squares: ${f} = ${(v as number).toLocaleString('en-IN')}`}<span style={{color: AMBER_L, opacity: R(t, tVar - 0.2, 0.4)}}>{'  (variance)'}</span></div>
            <div style={{fontSize: 62, color: c as string, opacity: R(t, tRoot - 0.2, 0.5)}}>{`√${(v as number).toLocaleString('en-IN')} ≈ ${Math.sqrt(v as number).toFixed(1)} min`}</div>
          </div>))}
      </div>
      <TermCard t={t} at={tSD - 0.2} y={120} term="STANDARD DEVIATION" means="square root of the variance" until={tTw - 0.4} />
      <KLine t={t} at={tTw - 0.3} y={150} size={52} text="same average, about 12 times the spread" hi={['12']} weight="X" />
    </>
  );
};

// ---------- 14: why square at all ----------
export const WhySquare: React.FC<{t: number}> = ({t}) => {
  const s = SEC(14).s, tMad = W(14, 'mean'), tPref = W(14, 'prefer'), tBig = W(14, 'big'), tTools = W(14, 'tools');
  const card = (x: number, title: string, sub: string, a: string, b: string, at: number, c: string) => {
    const p = pop(t, at); if (p <= 0) return null;
    return <div style={{position: 'absolute', left: x, top: 330, width: 720, transform: `translateX(-50%) scale(${0.85 + 0.15 * p})`, opacity: cl(p), padding: '30px 36px',
      background: PANEL, border: `2px solid ${c}77`, borderRadius: 26, textAlign: 'center'}}>
      <div style={{fontFamily: font('K'), fontSize: 44, color: c}}>{title}</div>
      <div style={{fontFamily: font('S'), fontSize: 28, color: MUTED, marginBottom: 26}}>{sub}</div>
      <div style={{fontFamily: font('X'), fontSize: 40, color: TEAL}}>A: {a}</div>
      <div style={{fontFamily: font('X'), fontSize: 40, color: AMBER}}>B: {b}</div>
    </div>;
  };
  return (
    <>
      <Example t={t} at={s} />
      <KLine t={t} at={s - 0.1} y={160} size={56} text="Why square, and not just drop the minus signs?" hi={['square,']} />
      {card(560, 'Mean absolute deviation', 'drop the signs, then average', '2.8 min', '36 min', tMad - 0.2, MUTED)}
      {card(1360, 'Standard deviation', 'square, average, square root', '3.4 min', '42.4 min', tPref - 0.2, AMBER_L)}
      <KLine t={t} at={tBig - 0.2} y={720} size={40} text="extra weight to big misses" color={WHITE} weight="X" />
      <KLine t={t} at={tTools - 0.2} y={800} size={40} text="used later: tests, regression" color={MUTED} weight="X" />
    </>
  );
};

// ---------- 15: what it means in words ----------
const rnd = (i: number) => { const x = Math.sin(i * 12.9898) * 43758.5453; return x - Math.floor(x); };
const gauss = (i: number) => { const u = rnd(i) || 0.5, v = rnd(i + 999); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
export const Clouds: React.FC<{t: number}> = ({t}) => {
  const s = SEC(15).s, tSmall = W(15, 'small'), tLarge = W(15, 'large');
  const cloud = (cx: number, spread: number, c: string, at: number) => Array.from({length: 70}, (_, i) => {
    const p = R(t, at + i * 0.012, 0.5); const x = cx + gauss(i) * spread * p, y = 560 + gauss(i + 300) * 26;
    return <circle key={i} cx={x} cy={y} r={7} fill={c} opacity={0.85 * cl(p * 2)} />;
  });
  return (
    <>
      <TermCard t={t} at={s} y={140} term="STANDARD DEVIATION" means="the typical distance from the average" />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <g opacity={R(t, s + 0.3, 0.5) * (1 - R(t, tSmall - 0.6, 0.4))}>
          <line x1={760} x2={760} y1={440} y2={680} stroke={AMBER_L} strokeWidth={3} strokeDasharray="10 8" />
          <text x={760} y={420} textAnchor="middle" fill={AMBER_L} style={{fontFamily: font('X'), fontSize: 28}}>average</text>
          <line x1={760} x2={lerp(760, 1150, R(t, s + 0.8, 0.8, Easing.out(Easing.cubic)))} y1={560} y2={560} stroke={WHITE} strokeWidth={5} />
          <circle cx={1160} cy={560} r={16} fill={TEAL} opacity={R(t, s + 0.6, 0.3)} />
          <text x={990} y={620} textAnchor="middle" fill={WHITE} style={{fontFamily: font('X'), fontSize: 30}} opacity={R(t, s + 1.4, 0.4)}>distance from the average</text>
        </g>
        <line x1={500} x2={500} y1={420} y2={700} stroke={AMBER_L} strokeWidth={3} strokeDasharray="10 8" opacity={R(t, tSmall - 0.3, 0.4)} />
        <line x1={1420} x2={1420} y1={420} y2={700} stroke={AMBER_L} strokeWidth={3} strokeDasharray="10 8" opacity={R(t, tLarge - 0.3, 0.4)} />
        {cloud(500, 40, TEAL, tSmall - 0.2)}
        {cloud(1420, 150, AMBER, tLarge - 0.2)}
      </svg>
      <Lbl x={500} y={780} text="small: values huddle close" size={36} w="K" color={TEAL} o={R(t, tSmall, 0.5)} />
      <Lbl x={1420} y={780} text="large: values wander far" size={36} w="K" color={AMBER} o={R(t, tLarge, 0.5)} />
    </>
  );
};
