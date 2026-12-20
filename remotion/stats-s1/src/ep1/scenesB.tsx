// Scenes for sections 8-15: cricket innings (mean, outlier, median, even count), mode, mean vs median, long tail.
import React from 'react';
import {Easing} from 'remotion';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, font} from '../kit/kit';
import {W, SS, SEC, R, pop, lerp, cl, KLine, Lbl, TermCard, Example, Person, NOTE, PANEL, SLATE, TEAL, CORAL} from './lib';
import {SCORES} from './data';

const ROW0 = 205, ROWH = 57, NX = 190, BX0 = 420, BMAX = 900;
const SORTED = [...SCORES.keys()].sort((a, b) => SCORES[a] - SCORES[b]);   // indices, smallest first
export const Cricket: React.FC<{t: number}> = ({t}) => {
  const s8 = SEC(8).s;
  const cue = [W(8, 'hundred'), W(8, 'forty'), W(8, 'twelve'), W(8, 'ten'), W(8, 'nine', 1), W(8, 'eight'), W(8, 'six'), W(8, 'five'),
    W(8, 'three'), W(8, 'two'), W(8, 'zero')];
  const tTot = W(8, 'two', 1), tDiv = W(8, 'Divide');
  const tOut = W(9, 'outlier'), tNot = W(9, 'not'), s10 = SEC(10).s, tNine = W(10, 'Nine'), tOnly = W(10, 'Only'), tPull = W(10, 'pulled');
  const tLine = W(11, 'Line'), tSixth = W(11, 'sixth'), tFive = W(11, 'five'), tMed8 = W(11, 'eight', 1);
  const s12 = SEC(12).s, tTen = W(12, 'ten'), tHalf = W(12, 'halfway', 1);
  const sortK = R(t, tLine + 0.3, 1.4, Easing.inOut(Easing.cubic));
  const boardOut = R(t, s12 - 0.3, 0.5);
  const meanX = BX0 + (22.27 / 150) * BMAX, lineK = R(t, tNine - 0.4, 0.6);
  const dim = R(t, tNine + 0.6, 0.5) * (1 - R(t, tLine, 0.4));
  const spot = R(t, tSixth - 0.2, 0.4);
  return (
    <>
      <Example t={t} at={s8 + 0.2} until={s12 - 0.3} />
      <div style={{position: 'absolute', inset: 0, opacity: 1 - boardOut}}>
        <div style={{position: 'absolute', left: 150, top: 150, width: 1560, height: 690, borderRadius: 26, background: 'rgba(11,21,40,0.78)',
          border: `2px solid ${SLATE}`, boxShadow: '0 30px 80px rgba(0,0,0,0.5)', opacity: R(t, s8, 0.5)}} />
        <Lbl x={NX} y={178} anchor="l" size={24} w="X" color={MUTED} text="ONE INNINGS · RUNS" o={R(t, s8, 0.5)} />
        <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
          {SCORES.map((v, i) => {
            const rank = SORTED.indexOf(i); const y = lerp(ROW0 + i * ROWH, ROW0 + rank * ROWH, sortK) + 28;
            const g = R(t, cue[i] - 0.15, 0.55); const w = Math.max(4, (v / 150) * BMAX * g);
            const below = v < 22.27; const isMed = rank === 5;
            const op = 1 - (below ? 0.55 * dim : 0) - (!isMed ? 0.6 * spot * (1 - R(t, s12 - 0.6, 0.3)) : 0);
            return <g key={i} opacity={g > 0 ? op : 0}>
              {isMed && spot > 0 && <rect x={NX - 30} y={y - 26} width={1080} height={52} rx={12} fill={AMBER} opacity={0.16 * spot} />}
              <rect x={BX0} y={y - 17} width={w} height={34} rx={8} fill={i === 0 ? AMBER : !below && dim > 0 ? AMBER_L : isMed && spot > 0 ? AMBER_L : SLATE} />
              <text x={NX} y={y + 9} fontFamily="InterX" fontSize={26} fill={WHITE}>{`BATTER ${i + 1}`}</text>
              <text x={BX0 + w + 16} y={y + 11} fontFamily="InterK" fontSize={32} fill={WHITE}>{v}</text>
            </g>;
          })}
          {/* the mean line */}
          <line x1={meanX} x2={meanX} y1={190} y2={190 + 640 * lineK} stroke={AMBER} strokeWidth={4} strokeDasharray="12 9"
            opacity={(1 - R(t, tLine, 0.4)) * (t > tNine - 0.4 ? 1 : 0)} />
          {/* outlier ring */}
          <ellipse cx={BX0 + BMAX + 50} cy={ROW0 + 28} rx={90 * R(t, tOut - 0.2, 0.5)} ry={44 * R(t, tOut - 0.2, 0.5)} fill="none" stroke={CORAL} strokeWidth={6}
            opacity={1 - R(t, s10, 0.4)} />
        </svg>
        {/* total and mean */}
        <div style={{position: 'absolute', left: 1460, top: 560, textAlign: 'center', transform: 'translate(-50%,-50%)', opacity: R(t, tTot - 0.2, 0.4) * (1 - R(t, SEC(9).s - 0.2, 0.3))}}>
          <div style={{fontFamily: font('X'), fontSize: 30, letterSpacing: 4, color: MUTED}}>TEAM TOTAL</div>
          <div style={{fontFamily: font('K'), fontSize: 96, color: WHITE, lineHeight: 1}}>245</div>
          <div style={{fontFamily: font('K'), fontSize: 64, color: AMBER, marginTop: 10, opacity: R(t, tDiv - 0.1, 0.4)}}>÷ 11 = 22.3</div>
          <div style={{fontFamily: font('X'), fontSize: 30, letterSpacing: 4, color: AMBER_L, opacity: R(t, tDiv + 1.0, 0.4)}}>THE MEAN</div>
        </div>
        <TermCard t={t} at={tOut - 0.1} until={s10 - 0.2} x={1220} y={680} term="OUTLIER" means="far from the rest" />
        <Lbl x={1460} y={520} size={40} w="K" color={TEAL} text="✓ NOT A MISTAKE" o={R(t, tNot - 0.1, 0.4) * (1 - R(t, s10 - 0.2, 0.3))} />
        <Lbl x={meanX + 14} y={188} anchor="l" size={30} w="K" color={AMBER} text="MEAN 22" o={lineK * (1 - R(t, tLine, 0.4))} />
        <div style={{position: 'absolute', left: 1460, top: 560, transform: 'translate(-50%,-50%)', textAlign: 'center',
          opacity: R(t, tNine + 0.3, 0.4) * (1 - R(t, tLine - 0.3, 0.3))}}>
          <div style={{fontFamily: font('K'), fontSize: 110, color: WHITE, lineHeight: 1}}>9 of 11</div>
          <div style={{fontFamily: font('X'), fontSize: 34, color: MUTED, letterSpacing: 3}}>BELOW THE MEAN</div>
          <div style={{fontFamily: font('X'), fontSize: 34, color: AMBER_L, letterSpacing: 3, marginTop: 18, opacity: R(t, tOnly, 0.4)}}>ONLY 2 ABOVE</div>
          <div style={{fontFamily: font('X'), fontSize: 30, color: WHITE, marginTop: 18, opacity: R(t, tPull - 0.2, 0.4)}}>one big innings pulls it up</div>
        </div>
        {/* median */}
        <div style={{position: 'absolute', left: 1460, top: 520, transform: 'translate(-50%,-50%)', textAlign: 'center', opacity: R(t, tSixth, 0.4) * (1 - R(t, s12 - 0.4, 0.3))}}>
          <div style={{fontFamily: font('X'), fontSize: 30, letterSpacing: 4, color: MUTED}}>THE 6TH BATTER</div>
          <div style={{fontFamily: font('X'), fontSize: 30, color: WHITE, marginTop: 10, opacity: R(t, tFive, 0.4)}}>5 below · 5 above</div>
          <div style={{fontFamily: font('K'), fontSize: 96, color: AMBER, marginTop: 14, lineHeight: 1, opacity: R(t, tMed8 - 0.3, 0.4)}}>MEDIAN 8</div>
        </div>
        <TermCard t={t} at={W(11, 'median') - 0.2} until={tLine + 0.2} x={1220} y={680} term="MEDIAN" means="the value in the middle" />
        <Lbl x={1460} y={330} size={30} w="X" color={WHITE} text="lined up, smallest to largest ↓" o={R(t, tLine + 0.6, 0.4) * (1 - R(t, s12 - 0.4, 0.3))} />
      </div>
      {/* 12. an even number of values */}
      {t > s12 - 0.4 && <EvenRow t={t} s12={s12} tTen={tTen} tHalf={tHalf} />}
    </>
  );
};
const EvenRow: React.FC<{t: number; s12: number; tTen: number; tHalf: number}> = ({t, s12, tTen, tHalf}) => {
  const xs = Array.from({length: 10}, (_, i) => 330 + i * 140);
  const hi = R(t, tTen + 0.6, 0.4); const mk = R(t, tHalf - 0.3, 0.8, Easing.inOut(Easing.cubic));
  return (
    <>
      <KLine t={t} at={s12 + 0.1} y={200} size={58} text="An even number of values" hi={['even']} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {xs.map((x, i) => { const p = R(t, s12 + 0.5 + i * 0.08, 0.5); const mid = i === 4 || i === 5;
          return <Person key={i} x={x} y={700} s={1.3} c={mid && hi > 0 ? AMBER_L : WHITE} o={p * (mid ? 1 : 1 - 0.5 * hi)} />; })}
        <g opacity={mk}>
          <line x1={lerp(xs[4], (xs[4] + xs[5]) / 2, mk)} x2={lerp(xs[4], (xs[4] + xs[5]) / 2, mk)} y1={480} y2={720} stroke={AMBER} strokeWidth={6} />
          <polygon points={`${(xs[4] + xs[5]) / 2 - 16},470 ${(xs[4] + xs[5]) / 2 + 16},470 ${(xs[4] + xs[5]) / 2},494`} fill={AMBER} />
        </g>
      </svg>
      {xs.map((x, i) => <Lbl key={i} x={x} y={760} size={28} w="X" color={(i === 4 || i === 5) && hi > 0 ? AMBER : MUTED}
        text={`${i + 1}${['st', 'nd', 'rd'][i] || 'th'}`} o={R(t, s12 + 0.6 + i * 0.08, 0.4)} />)}
      <Lbl x={(xs[4] + xs[5]) / 2} y={430} size={40} w="K" color={AMBER} text="MEDIAN = halfway between the 5th and 6th" o={mk} />
    </>
  );
};

// ---- 13. the mode ----
const SIZES = [5, 6, 7, 8, 9, 10, 11], COUNTS = [2, 4, 7, 10, 6, 3, 1];
export const Mode: React.FC<{t: number}> = ({t}) => {
  const s = SEC(13).s, tMode = W(13, 'mode'), tShoe = W(13, 'shoe'), tMost = W(13, 'most'), tSmooth = W(13, 'smooth'), tPeak = W(13, 'peak');
  const boxesOut = R(t, tSmooth - 0.3, 0.5);
  const crv = R(t, tSmooth, 1.2, Easing.inOut(Easing.cubic));
  const pts = Array.from({length: 121}, (_, k) => { const x = k / 120; const y = Math.exp(-((x - 0.42) ** 2) / 0.02) * 0.92 + Math.exp(-((x - 0.62) ** 2) / 0.05) * 0.18;
    return [360 + x * 1200, 820 - y * 420]; });
  const n = Math.max(2, Math.floor(pts.length * crv));
  const peak = pts.reduce((a, b) => (b[1] < a[1] ? b : a));
  return (
    <>
      <KLine t={t} at={s + 0.1} until={tMode - 0.4} y={300} size={70} text="A third kind of average" hi={['third']} />
      <TermCard t={t} at={tMode - 0.2} y={140} term="MODE" means="the most common value" />
      <Example t={t} at={tShoe - 0.2} until={tSmooth - 0.2} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: 1 - boxesOut}}>
        {SIZES.map((sz, i) => { const x = 520 + i * 150; const top = i === 3 && R(t, tMost - 0.2, 0.4) > 0;
          return <g key={sz}>
            {Array.from({length: COUNTS[i]}).map((_, k) => { const p = R(t, tShoe + 0.2 + i * 0.08 + k * 0.05, 0.4, Easing.out(Easing.back(1.6)));
              const y = 800 - (k + 1) * 46 + (1 - p) * -60;
              return <g key={k} opacity={p}><rect x={x - 55} y={y} width={110} height={42} rx={6} fill={top ? AMBER : SLATE} stroke="#0B1528" strokeWidth={2} />
                <rect x={x - 55} y={y} width={110} height={10} rx={4} fill="#ffffff" opacity={0.16} /></g>; })}
            <text x={x} y={850} textAnchor="middle" fontFamily="InterX" fontSize={34} fill={top ? AMBER : WHITE} opacity={R(t, tShoe, 0.4)}>{`SIZE ${sz}`}</text>
          </g>; })}
      </svg>
      <Lbl x={970} y={260} size={40} w="K" color={AMBER} text="MOST ASKED FOR: SIZE 8" o={R(t, tMost, 0.4) * (1 - boxesOut)} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, tSmooth - 0.1, 0.4)}}>
        <path d={'M' + pts.slice(0, n).map((p) => p.join(',')).join('L') + `L${pts[n - 1][0]},820L360,820Z`} fill={AMBER} opacity={0.12} />
        <path d={'M' + pts.slice(0, n).map((p) => p.join(',')).join('L')} fill="none" stroke={AMBER_L} strokeWidth={6} />
        <line x1={360} x2={1560} y1={822} y2={822} stroke={MUTED} strokeWidth={3} />
        <g opacity={R(t, tPeak - 0.3, 0.4)}>
          <line x1={peak[0]} x2={peak[0]} y1={peak[1]} y2={822} stroke={AMBER} strokeWidth={4} strokeDasharray="10 8" />
          <circle cx={peak[0]} cy={peak[1]} r={12} fill={AMBER} />
        </g>
      </svg>
      <Lbl x={peak[0]} y={peak[1] - 50} size={44} w="K" color={AMBER} text="MODE: the peak" o={R(t, tPeak - 0.3, 0.4)} />
    </>
  );
};

// ---- 14 + 15. mean and median side by side, then a long tail ----
const DOTS0 = [20, 30, 40, 45, 50, 55, 60, 70, 80], DOTS1 = [20, 30, 40, 45, 50, 55, 90, 130, 170];
export const Compare: React.FC<{t: number}> = ({t}) => {
  const s14 = SEC(14).s, tMeanAsk = W(14, 'mean', 1), tMedAsk = W(14, 'median', 1), tEven = W(14, 'evenly'), tLarge = W(14, 'large'), s15 = SEC(15).s;
  const cardsUp = R(t, tEven - 0.5, 0.6, Easing.inOut(Easing.cubic));
  const pull = R(t, tLarge + 0.1, 1.2, Easing.inOut(Easing.cubic));
  const lineOut = R(t, s15 - 0.3, 0.5);
  const X = (v: number) => 300 + v * 7.6;
  const vals = DOTS0.map((v, i) => lerp(v, DOTS1[i], pull));
  const mean = vals.reduce((a, b) => a + b, 0) / vals.length; const median = vals[4];
  const card = (x: number, label: string, big: string, sub: string, col: string, at: number) => {
    const p = pop(t, at); return <div style={{position: 'absolute', left: x, top: lerp(430, 175, cardsUp), transform: `translate(-50%,-50%) scale(${lerp(1, 0.6, cardsUp) * (0.8 + 0.2 * p)})`,
      opacity: p * (1 - lineOut), textAlign: 'center', padding: '24px 46px', borderRadius: 24, background: PANEL, border: `2px solid ${col}88`, width: 520}}>
      <div style={{fontFamily: font('X'), fontSize: 34, letterSpacing: 5, color: col}}>{label}</div>
      <div style={{fontFamily: font('K'), fontSize: 140, color: WHITE, lineHeight: 1}}>{big}</div>
      <div style={{fontFamily: font('S'), fontSize: 34, color: MUTED, marginTop: 6}}>{sub}</div></div>;
  };
  return (
    <>
      {card(640, 'MEAN', '22', 'if shared equally', AMBER, s14)}
      {card(1280, 'MEDIAN', '8', 'the person in the middle', TEAL, W(14, 'median') - 0.1)}
      <Lbl x={640} y={600} size={34} w="X" color={WHITE} text="how much would each get?" o={R(t, tMeanAsk, 0.4) * (1 - cardsUp)} />
      <Lbl x={1280} y={600} size={34} w="X" color={WHITE} text="what does the middle person get?" o={R(t, tMedAsk, 0.4) * (1 - cardsUp)} />
      {/* number line */}
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, tEven - 0.3, 0.5) * (1 - lineOut)}}>
        <line x1={260} x2={1660} y1={640} y2={640} stroke={MUTED} strokeWidth={4} />
        {vals.map((v, i) => <circle key={i} cx={X(v)} cy={640} r={20} fill={i >= 6 && pull > 0 ? AMBER_L : WHITE} />)}
        <g transform={`translate(${X(mean)},0)`}><line y1={520} y2={620} stroke={AMBER} strokeWidth={6} /><polygon points="-16,512 16,512 0,536" fill={AMBER} /></g>
        <g transform={`translate(${X(median)},0)`}><line y1={660} y2={760} stroke={TEAL} strokeWidth={6} /><polygon points="-16,768 16,768 0,744" fill={TEAL} /></g>
      </svg>
      <Lbl x={X(mean)} y={485} size={36} w="K" color={AMBER} text="MEAN" o={R(t, tEven - 0.3, 0.5) * (1 - lineOut)} />
      <Lbl x={X(median)} y={800} size={36} w="K" color={TEAL} text="MEDIAN" o={R(t, tEven - 0.3, 0.5) * (1 - lineOut)} />
      <Lbl x={960} y={880} size={32} w="X" color={WHITE} text={pull > 0.05 ? 'a few large values pull the mean, the median stays' : 'spread evenly: the two agree'}
        o={R(t, tEven, 0.4) * (1 - lineOut)} />
      {t > s15 - 0.4 && <Tail t={t} s15={s15} />}
    </>
  );
};
// long-tail (lognormal) curve with mode, median, mean
const MU = 0, SG = 0.75;
const lnpdf = (x: number) => (x <= 0 ? 0 : Math.exp(-((Math.log(x) - MU) ** 2) / (2 * SG * SG)) / (x * SG * Math.sqrt(2 * Math.PI)));
const XM = 4.5;
const Tail: React.FC<{t: number; s15: number}> = ({t, s15}) => {
  const tMost = W(15, 'Most'), tFew = W(15, 'few'), tInc = W(15, 'Incomes'), tWhy = W(15, 'why'), tAbove = W(15, 'above');
  const draw = R(t, s15 + 0.2, 1.6, Easing.inOut(Easing.cubic));
  const px = (x: number) => 260 + (x / XM) * 1400, peakY = lnpdf(Math.exp(MU - SG * SG));
  const py = (y: number) => 820 - (y / peakY) * 470;
  const N = 200, pts = Array.from({length: N + 1}, (_, k) => { const x = 0.02 + (k / N) * (XM - 0.02); return [px(x), py(lnpdf(x))]; });
  const n = Math.max(2, Math.floor(pts.length * draw));
  const mode = Math.exp(MU - SG * SG), med = Math.exp(MU), mean = Math.exp(MU + SG * SG / 2);
  const mk = (x: number, col: string, lbl: string, at: number, ly: number) => { const o = R(t, at, 0.5);
    return <g opacity={o}><line x1={px(x)} x2={px(x)} y1={py(lnpdf(x))} y2={822} stroke={col} strokeWidth={5} strokeDasharray="10 7" />
      <line x1={px(x)} x2={px(x) + 40} y1={ly + 10} y2={ly + 10} stroke={col} strokeWidth={3} opacity={0} />
      <text x={px(x) + (lbl === 'MODE' ? -14 : 14)} y={ly} textAnchor={lbl === 'MODE' ? 'end' : 'start'} fontFamily="InterK" fontSize={36} fill={col}>{lbl}</text></g>; };
  return (
    <>
      <KLine t={t} at={s15 + 0.1} y={150} size={58} text="A long tail" hi={['tail']} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <path d={'M' + pts.slice(0, n).map((p) => p.join(',')).join('L') + `L${pts[n - 1][0]},820L${pts[0][0]},820Z`} fill={AMBER} opacity={0.12} />
        <path d={'M' + pts.slice(0, n).map((p) => p.join(',')).join('L')} fill="none" stroke={AMBER_L} strokeWidth={6} />
        <line x1={250} x2={1680} y1={822} y2={822} stroke={MUTED} strokeWidth={3} />
        {mk(mode, WHITE, 'MODE', tWhy - 0.2, 380)}
        {mk(med, TEAL, 'MEDIAN', tWhy + 0.4, 795)}
        {mk(mean, AMBER, 'MEAN', tAbove - 0.4, 735)}
      </svg>
      <Lbl x={px(1.6)} y={300} size={34} w="X" color={WHITE} text="most values here" o={R(t, tMost, 0.4) * (1 - R(t, tWhy - 0.5, 0.3))} />
      <Lbl x={px(3.6)} y={760} size={34} w="X" color={WHITE} text="a few far out →" o={R(t, tFew, 0.4)} />
      <Lbl x={px(3.2)} y={420} size={30} w="X" color={MUTED} text="incomes · spending · house prices · city sizes" o={R(t, tInc, 0.4)} />
      <NOTE t={t} at={s15 + 0.4} y={870} text="Shape for illustration" />
    </>
  );
};
