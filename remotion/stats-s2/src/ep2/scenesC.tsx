// Episode 2 scenes, sections 16-18 and 20-27: one month up close, the numbers, units, ranges, why, n−1, analysts,
// the mistake, a quick check, the takeaway, next episode.
import React from 'react';
import {Easing} from 'remotion';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, font} from '../kit/kit';
import {W, SS, SEC, R, pop, cl, lerp, KLine, Lbl, TermCard, Example, NOTE, PANEL, SLATE, TEAL, CORAL} from './lib';
import {Chart, Legend, X, Y, VEGC, CERC} from './chart';
import {Chip, Pin} from './scenesA';
import {CER, VEG, MC, MV, SC, SV} from './data';

// ---------- 16. one month up close ----------
export const OneMonth: React.FC<{t: number}> = ({t}) => {
  const s = SEC(16).s, tOct = W(16, 'October'), tAvg = W(16, 'average'), tAbove = W(16, 'above', 1), tCer = W(16, 'Cereals');
  const dv = R(t, tAvg + 0.2, 0.8), dc = R(t, tCer + 0.6, 0.6);
  return (
    <>
      <Chart t={t} meanV={1} meanC={1} dots={1} dimC={1 - R(t, tCer - 0.3, 0.4)} />
      <Legend o={1} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <rect x={X(9) - 22} y={230} width={44} height={600} rx={10} fill={AMBER_L} opacity={0.08 * R(t, tOct - 0.3, 0.4)} />
        <line x1={X(9)} x2={X(9)} y1={Y(MV)} y2={lerp(Y(MV), Y(VEG[9]), dv)} stroke={VEGC} strokeWidth={8} />
        <line x1={X(9) + 26} x2={X(9) + 26} y1={Y(MC)} y2={lerp(Y(MC), Y(CER[9]), dc)} stroke={CERC} strokeWidth={8} />
      </svg>
      <Pin t={t} at={tOct - 0.1} x={X(9)} y={Y(VEG[9])} text="Oct 2024: +42.2%" color={VEGC} dx={-300} dy={0} />
      <Chip t={t} at={tAbove - 0.3} x={X(9) + 330} y={Y(25)} label="DEVIATION" value="+35.7 points" color={VEGC} size={46} />
      <Chip t={t} at={tCer + 0.6} x={X(9) + 330} y={Y(-2)} label="CEREALS, SAME MONTH" value="+1.4 points" color={CERC} size={46} />
      <NOTE t={t} at={tAvg} y={905} text="42.2 − 6.5 = 35.7 · cereals 6.9 − 5.5 = 1.4" />
    </>
  );
};

// ---------- 17. back to prices ----------
export const Numbers: React.FC<{t: number}> = ({t}) => {
  const s = SEC(17).s, tC = W(17, 'cereals'), tV = W(17, 'vegetables'), tEi = W(17, 'eight');
  const card = (x: number, name: string, m: number, sd: number, c: string, at: number) => {
    const p = pop(t, at); if (p <= 0) return null;
    return <div style={{position: 'absolute', left: x, top: 470, width: 640, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * p})`, opacity: cl(p), padding: '30px 30px',
      background: PANEL, border: `2px solid ${c}77`, borderRadius: 28, textAlign: 'center', boxShadow: '0 30px 70px rgba(0,0,0,0.5)'}}>
      <div style={{fontFamily: font('K'), fontSize: 44, color: c, letterSpacing: 3}}>{name}</div>
      <div style={{display: 'flex', justifyContent: 'space-around', marginTop: 18}}>
        <div><div style={{fontFamily: font('X'), fontSize: 24, color: MUTED, letterSpacing: 3}}>MEAN</div><div style={{fontFamily: font('K'), fontSize: 70, color: WHITE}}>{'+' + m.toFixed(1) + '%'}</div></div>
        <div><div style={{fontFamily: font('X'), fontSize: 24, color: MUTED, letterSpacing: 3}}>STANDARD DEVIATION</div><div style={{fontFamily: font('K'), fontSize: 70, color: c}}>{sd.toFixed(1)}</div>
          <div style={{fontFamily: font('S'), fontSize: 22, color: MUTED}}>percentage points</div></div>
      </div>
    </div>;
  };
  return (
    <>
      <KLine t={t} at={s - 0.1} y={150} size={52} text="24 months, Jan 2024 to Dec 2025" color={MUTED} weight="X" />
      {card(600, 'CEREALS', MC, SC, CERC, tC - 0.2)}
      {card(1320, 'VEGETABLES', MV, SV, VEGC, tV - 0.2)}
      <Chip t={t} at={tEi - 0.2} x={960} y={820} label="SPREAD" value={`about ${Math.round(SV / SC)} times`} color={AMBER_L} size={64} />
    </>
  );
};

// ---------- 18. percentage points ----------
export const Points: React.FC<{t: number}> = ({t}) => {
  const s = SEC(18).s, tSd = W(18, 'standard'), tTyp = W(18, 'typical');
  const k = R(t, tTyp, 1.0, Easing.inOut(Easing.cubic));
  const bx = (v: number) => 460 + v * 100;
  return (
    <>
      <TermCard t={t} at={s} y={170} term="PERCENTAGE POINT" means="the gap between two percentages" />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, tSd - 0.5, 0.5)}}>
        <line x1={bx(0)} x2={bx(10)} y1={560} y2={560} stroke="#2A3B5C" strokeWidth={4} />
        {[0, 2, 4, 6, 8, 10].map((v) => <g key={v}><line x1={bx(v)} x2={bx(v)} y1={548} y2={572} stroke="#4A5E85" strokeWidth={3} />
          <text x={bx(v)} y={612} textAnchor="middle" fill={MUTED} style={{fontFamily: font('S'), fontSize: 26}}>{v}%</text></g>)}
        <circle cx={bx(MC)} cy={560} r={14} fill={CERC} />
        <path d={`M${bx(MC)},500 L${lerp(bx(MC), bx(MC + SC), k)},500`} stroke={AMBER_L} strokeWidth={6} />
        <path d={`M${bx(MC)},620 L${lerp(bx(MC), bx(MC - SC), k)},620`} stroke={AMBER_L} strokeWidth={6} opacity={0.6} />
      </svg>
      <Lbl x={bx(MC)} y={460} text="average 5.5%" size={30} w="K" color={CERC} o={R(t, tSd - 0.3, 0.4)} />
      <Lbl x={bx(MC + SC / 2)} y={720} text="a typical month sits about 2.7 points away" size={36} w="K" color={AMBER_L} o={k} />
      <NOTE t={t} at={tTyp + 0.5} y={790} text="from 5.5% to 8.2% is a rise of 2.7 percentage points (not 2.7%)" />
    </>
  );
};

// ---------- 20. the ranges ----------
export const Ranges: React.FC<{t: number}> = ({t}) => {
  const s = SEC(20).s, tC = W(20, 'cereals'), tV = W(20, 'vegetables');
  const rc = R(t, tC, 0.8), rv = R(t, tV, 0.9);
  const iMaxC = CER.indexOf(Math.max(...CER)), iMinC = CER.indexOf(Math.min(...CER)), iMaxV = VEG.indexOf(Math.max(...VEG)), iMinV = VEG.indexOf(Math.min(...VEG));
  return (
    <>
      <Chart t={t} dots={1} />
      <Legend o={1} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <path d={`M1720,${Y(CER[iMaxC])} L1745,${Y(CER[iMaxC])} L1745,${lerp(Y(CER[iMaxC]), Y(CER[iMinC]), rc)} L1720,${lerp(Y(CER[iMaxC]), Y(CER[iMinC]), rc)}`} fill="none" stroke={CERC} strokeWidth={5} />
        <path d={`M1770,${Y(VEG[iMaxV])} L1800,${Y(VEG[iMaxV])} L1800,${lerp(Y(VEG[iMaxV]), Y(VEG[iMinV]), rv)} L1770,${lerp(Y(VEG[iMaxV]), Y(VEG[iMinV]), rv)}`} fill="none" stroke={VEGC} strokeWidth={5} />
        <circle cx={X(iMaxC)} cy={Y(CER[iMaxC])} r={14} fill="none" stroke={CERC} strokeWidth={4} opacity={rc} />
        <circle cx={X(iMinC)} cy={Y(CER[iMinC])} r={14} fill="none" stroke={CERC} strokeWidth={4} opacity={rc} />
        <circle cx={X(iMaxV)} cy={Y(VEG[iMaxV])} r={14} fill="none" stroke={VEGC} strokeWidth={4} opacity={rv} />
        <circle cx={X(iMinV)} cy={Y(VEG[iMinV])} r={14} fill="none" stroke={VEGC} strokeWidth={4} opacity={rv} />
      </svg>
      <Chip t={t} at={tC + 0.4} x={1500} y={Y(-18)} label="CEREALS RANGE" value="9.1 points" color={CERC} size={44} />
      <Chip t={t} at={tV + 0.4} x={1500} y={Y(36)} label="VEGETABLES RANGE" value="69.8 points" color={VEGC} size={44} />
      <NOTE t={t} at={tV + 0.6} y={912} text="cereals 8.75% (Jun 2024) to −0.35% (Dec 2025) · vegetables +42.18% (Oct 2024) to −27.57% (Oct 2025)" />
    </>
  );
};

// ---------- 21. why vegetables swing ----------
export const WhySwing: React.FC<{t: number}> = ({t}) => {
  const s = SEC(21).s, tSp = W(21, 'spoil'), tRain = W(21, 'rain'), tGr = W(21, 'Grains'), tStock = W(21, 'stocks');
  const veg = pop(t, tSp - 0.3), gr = pop(t, tGr - 0.3);
  const clockK = R(t, tSp, 2.4);
  return (
    <>
      <KLine t={t} at={s - 0.1} y={150} size={56} text="Why do vegetables swing so much more?" hi={['swing']} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <g transform={`translate(560,520) scale(${0.8 + 0.2 * cl(veg)})`} opacity={cl(veg)}>
          <ellipse cx={-70} cy={20} rx={70} ry={58} fill="#E04F3A" /><path d="M-90,-34 Q-70,-60 -50,-34" stroke="#3CC66B" strokeWidth={10} fill="none" />
          <ellipse cx={60} cy={30} rx={58} ry={52} fill="#C9A66B" /><path d="M60,-22 L60,-50" stroke="#3CC66B" strokeWidth={9} />
          <path d="M10,-60 Q30,-130 0,-150 Q-10,-110 10,-60 Z" fill="#3CC66B" />
          <circle cx={170} cy={-90} r={46} fill="none" stroke={WHITE} strokeWidth={6} />
          <line x1={170} y1={-90} x2={170 + 32 * Math.sin(clockK * 6.28)} y2={-90 - 32 * Math.cos(clockK * 6.28)} stroke={CORAL} strokeWidth={6} strokeLinecap="round" />
        </g>
        <g transform={`translate(1360,520) scale(${0.8 + 0.2 * cl(gr)})`} opacity={cl(gr)}>
          {[0, 1, 2].map((r) => [0, 1, 2, 3].slice(0, 4 - r).map((c) => <g key={r + '-' + c}>
            <rect x={-150 + c * 80 + r * 40} y={40 - r * 70} width={72} height={64} rx={14} fill="#D8B878" stroke="#A88B4F" strokeWidth={3} />
            <path d={`M${-150 + c * 80 + r * 40 + 26},${40 - r * 70} q10,-10 20,0`} stroke="#A88B4F" strokeWidth={3} fill="none" /></g>))}
        </g>
      </svg>
      <Lbl x={560} y={700} text="spoils in days" size={40} w="K" color={CORAL} o={R(t, tSp, 0.4)} />
      <Lbl x={560} y={760} text="rain or heat shows up in prices at once" size={30} w="S" color={MUTED} o={R(t, tRain, 0.4)} />
      <Lbl x={1360} y={700} text="stored for months" size={40} w="K" color={CERC} o={R(t, tGr, 0.4)} />
      <Lbl x={1360} y={760} text="large government stocks" size={30} w="S" color={MUTED} o={R(t, tStock - 0.2, 0.4)} />
    </>
  );
};

// ---------- 22. sample or population ----------
export const SampleN: React.FC<{t: number}> = ({t}) => {
  const s = SEC(22).s, tTxt = W(22, 'textbooks'), tHard = W(22, 'hardly'), tBec = W(22, 'become');
  return (
    <>
      <KLine t={t} at={s - 0.1} y={160} size={50} text="In exams: divide by n, or by n − 1?" hi={['n', '1?']} />
      <Chip t={t} at={tTxt} x={620} y={460} label="ALL 24 MONTHS" value="÷ n" color={MUTED} size={80} />
      <Chip t={t} at={tTxt + 0.5} x={1300} y={460} label="A SAMPLE" value="÷ (n − 1)" color={AMBER_L} size={80} />
      <Chip t={t} at={tBec - 0.2} x={620} y={740} label="CEREALS" value="2.7 → 2.8" color={CERC} size={56} />
      <Chip t={t} at={tBec + 0.2} x={1300} y={740} label="VEGETABLES" value="22.6 → 23.0" color={VEGC} size={56} />
      <NOTE t={t} at={tHard} y={850} text="with 24 values, the two ways barely differ" />
    </>
  );
};

// ---------- 23. analysts ----------
export const Analysts: React.FC<{t: number}> = ({t}) => {
  const s = SEC(23).s, tCmp = W(23, 'compare'), tVol = W(23, 'volatility'), tTwo = W(23, 'Two');
  const line = (k: number, wild: number, c: string, y0: number) => { const pts: string[] = []; for (let i = 0; i <= 80 * k; i++) {
    const x = 260 + i * 17.5; const y = y0 - i * 2.2 + wild * (Math.sin(i * 0.9) * 40 + Math.sin(i * 0.37) * 60); pts.push(`${x},${y}`); }
    return <path d={pts.length > 1 ? 'M' + pts.join(' L') : ''} fill="none" stroke={c} strokeWidth={7} strokeLinejoin="round" />; };
  const k = R(t, tCmp - 0.2, 2.2);
  return (
    <>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {line(k, 0.06, TEAL, 640)}{line(k, 1, AMBER, 700)}
      </svg>
      <KLine t={t} at={s - 0.1} y={150} size={54} text="Analysts use it all the time" hi={['Analysts']} until={tVol - 0.5} />
      <Lbl x={1700} y={460} text="fund 1" size={32} w="K" color={TEAL} o={k} />
      <Lbl x={1700} y={600} text="fund 2" size={32} w="K" color={AMBER} o={k} />
      <TermCard t={t} at={tVol - 0.2} y={150} term="VOLATILITY" means="the standard deviation of returns" />
      <KLine t={t} at={tTwo} y={850} size={42} text="same average return, very different to hold" color={WHITE} weight="X" />
      <NOTE t={t} at={tCmp} y={300} text="illustration only, not real funds · for learning only, not financial advice" />
    </>
  );
};

// ---------- 24. the mistake ----------
export const Mistake: React.FC<{t: number}> = ({t}) => {
  const s = SEC(24).s, tJudge = W(24, 'judge'), tRose = W(24, 'rose'), tNot = W(24, 'not'), tFam = W(24, 'family');
  const st = pop(t, tJudge + 0.3, 10), back = R(t, tNot - 0.3, 0.8);
  return (
    <>
      <div style={{position: 'absolute', inset: 0, opacity: back}}><Chart t={t} dots={0} meanV={1} meanC={1} /></div>
      <div style={{opacity: 1 - back * 0.85}}>
        <Chip t={t} at={s} x={620} y={470} label="CEREALS · MEAN" value={'+' + MC.toFixed(1) + '%'} color={CERC} size={110} />
        <Chip t={t} at={s + 0.3} x={1300} y={470} label="VEGETABLES · MEAN" value={'+' + MV.toFixed(1) + '%'} color={VEGC} size={110} />
      </div>
      {st > 0 && <div style={{position: 'absolute', left: 960, top: 690, transform: `translate(-50%,-50%) rotate(-8deg) scale(${2 - cl(st)})`, opacity: cl(st) * (1 - back),
        border: `6px solid ${CORAL}`, borderRadius: 14, padding: '6px 26px', fontFamily: font('K'), fontSize: 62, color: CORAL, letterSpacing: 4}}>AVERAGES ALONE</div>}
      <KLine t={t} at={tFam - 0.2} y={150} size={46} text="a family cooking every day felt every jump" color={AMBER_L} weight="X" />
    </>
  );
};

// ---------- 25. quick check ----------
export const Quiz: React.FC<{t: number}> = ({t}) => {
  const s = SEC(25).s, tTr = W(25, 'trains'), tOne = W(25, 'never'), tOth = W(25, 'other'), tWh = W(25, 'Which');
  const ans = R(t, SEC(25).e + 0.6, 0.5);
  const board = (x: number, name: string, mins: string[], c: string, at: number) => {
    const p = pop(t, at); if (p <= 0) return null;
    return <div style={{position: 'absolute', left: x, top: 330, width: 640, transform: `translateX(-50%) scale(${0.85 + 0.15 * p})`, opacity: cl(p), padding: '22px 30px',
      background: '#0B1220', border: `3px solid ${c}`, borderRadius: 18, fontFamily: font('K'), color: c}}>
      <div style={{fontSize: 34, letterSpacing: 4}}>{name}</div>
      {mins.map((m, i) => <div key={i} style={{display: 'flex', justifyContent: 'space-between', fontSize: 34, color: WHITE, marginTop: 10, opacity: R(t, at + 0.3 + i * 0.2, 0.3)}}>
        <span>Day {i + 1}</span><span style={{color: c}}>{m}</span></div>)}
    </div>;
  };
  return (
    <>
      <Example t={t} at={tTr} />
      <KLine t={t} at={s - 0.1} y={150} size={50} text="Try this one yourself" hi={['yourself']} until={tTr - 0.3} />
      <KLine t={t} at={tTr - 0.1} y={150} size={50} text="Two trains, both on time on average" hi={['average']} until={tWh - 0.4} />
      {board(600, 'TRAIN 1', ['1 min late', '2 min early', 'on time', '1 min late'], TEAL, tOne - 0.2)}
      {board(1320, 'TRAIN 2', ['40 min late', '40 min early', '35 min late', '35 min early'], AMBER, tOth - 0.2)}
      <KLine t={t} at={tWh - 0.2} y={150} size={50} text="Which has the bigger standard deviation?" hi={['bigger']} until={SEC(25).e + 0.5} />
      <KLine t={t} at={SEC(25).e + 0.6} y={150} size={50} text="Train 2: same average, far bigger spread" hi={['Train', '2:']} />
    </>
  );
};

// ---------- 26. takeaway ----------
export const Takeaway: React.FC<{t: number}> = ({t}) => {
  const s = SEC(26).s, tAlw = W(26, 'Always');
  return (
    <>
      <KLine t={t} at={s} y={250} size={36} text="ONE IDEA TO KEEP" color={MUTED} weight="X" />
      <KLine t={t} at={tAlw - 0.2} y={400} size={72} text="Always ask how much the numbers swing," color={WHITE} gap={0.09} />
      <KLine t={t} at={tAlw + 1.6} y={520} size={72} text="not only where they sit" hi={['swing,', 'sit']} gap={0.09} />
    </>
  );
};

// ---------- 27. next episode ----------
export const Next: React.FC<{t: number}> = ({t}) => {
  const s = SEC(27).s, tShape = W(27, 'shape'), tAges = W(27, 'ages');
  const bars = [3, 5, 9, 14, 18, 16, 12, 8, 5, 3, 2];
  const k = R(t, tShape, 1.4);
  return (
    <>
      <div style={{position: 'absolute', left: 960, top: 230, transform: 'translate(-50%,-50%)', opacity: R(t, s, 0.5), textAlign: 'center'}}>
        <div style={{display: 'inline-block', fontFamily: font('K'), fontSize: 30, letterSpacing: 6, color: NAVY, background: AMBER, padding: '6px 18px', borderRadius: 10}}>NEXT · EP 03</div>
        <div style={{fontFamily: font('K'), fontSize: 96, color: WHITE, marginTop: 14}}>THE SHAPE OF DATA</div>
      </div>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {bars.map((b, i) => <rect key={i} x={560 + i * 74} y={820 - b * 22 * cl(k * 1.6 - i * 0.06)} width={64} height={b * 22 * cl(k * 1.6 - i * 0.06)} rx={8} fill={i === 4 ? AMBER : SLATE} />)}
      </svg>
      <Lbl x={960} y={880} text="ages of the 121 crore people counted in Census 2011" size={30} w="X" color={MUTED} o={R(t, tAges, 0.5)} />
    </>
  );
};
