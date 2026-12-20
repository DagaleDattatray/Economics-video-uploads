// Scenes for sections 17-28: spending groups in 2D (villages, the middle person, top 5%, weighted check), fact sheet,
// when to use which, the headline mistake, the gap as a clue, the takeaway.
import React from 'react';
import {Easing} from 'remotion';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, font} from '../kit/kit';
import {W, SS, SEC, R, pop, lerp, cl, inr, KLine, Lbl, TermCard, Example, Person, NOTE, PANEL, SLATE, TEAL, CORAL} from './lib';
import {URBAN, RURAL, SHARE, MEAN_U, MEAN_R, MEAN_U_NO_TOP, CLASSES} from './data';

const X0 = 300, XW = 1320, BASE = 800;
const XL: number[] = []; { let x = X0; SHARE.forEach((s) => { XL.push(x); x += (s / 100) * XW; }); }
const BWID = (i: number) => (SHARE[i] / 100) * XW;
export const Groups: React.FC<{t: number}> = ({t}) => {
  const s17 = SEC(17).s, s18 = SEC(18).s, s19 = SEC(19).s, s20 = SEC(20).s, s21 = SEC(21).s, s22 = SEC(22).s, s23 = SEC(23).s;
  const tVPoor = W(17, 'poorest'), tVOne = W(17, 'one'), tVRich = W(17, 'richest'), tVTen = W(17, 'ten'), tVSix = W(17, 'six');
  const tMeets = W(18, 'meets'), tSix = W(19, 'six'), tMean19 = W(19, 'mean'), tLong = W(20, 'long'), tMean20 = W(20, 'mean');
  const tLeft = W(21, 'left'), tFall = W(21, 'fall'), tLift = W(22, 'lifts'), tMid22 = W(22, 'middle', 1), tWeight = W(23, 'weight'), tGet = W(23, 'get'), tAgree = W(23, 'agree');
  // which data: paired (17), urban (16 end, 18-19, 21-23), rural (20)
  const pair = R(t, s17 - 0.2, 0.6) * (1 - R(t, s18 - 0.3, 0.6));
  const rural = R(t, s20 - 0.3, 0.7, Easing.inOut(Easing.cubic)) * (1 - R(t, s21 - 0.3, 0.7, Easing.inOut(Easing.cubic)));
  const zoom = lerp(1, 1.75, rural);                                   // villages are drawn taller so their middle can be read
  const SCY = (520 / 20310) * zoom;
  const topOut = R(t, tLeft - 0.2, 0.8, Easing.inOut(Easing.cubic)) * (1 - R(t, s23 - 0.2, 0.7, Easing.inOut(Easing.cubic)));
  const melt = R(t, tGet - 0.3, 1.4, Easing.inOut(Easing.cubic)) * (1 - R(t, SEC(23).b - 0.2, 0.3));
  const hiMid = R(t, s18 + 0.6, 0.5) * (1 - R(t, s23 - 0.4, 0.4));
  const vals = URBAN.map((u, i) => lerp(u, RURAL[i], rural));
  const meanLine = lerp(lerp(MEAN_U, MEAN_R, rural), MEAN_U_NO_TOP, R(t, tFall - 0.1, 1.2, Easing.inOut(Easing.cubic)) * (1 - R(t, s23 - 0.2, 0.6)));
  const showMean = R(t, tMean19 - 0.3, 0.5) * (1 - R(t, tWeight - 0.5, 0.4));
  // the middle person: x at 50% of people; after the top 5% leave, at 50% of the remaining 95%
  const midX = X0 + XW * lerp(0.5, 0.475, R(t, tMid22 - 0.2, 1.0, Easing.inOut(Easing.cubic)) * (1 - R(t, s23 - 0.2, 0.5)));
  const yOf = (v: number) => BASE - v * SCY;
  const label = (i: number, txt: string, o: number, col = WHITE, dy = 0) => <Lbl x={XL[i] + BWID(i) / 2} y={yOf(vals[i]) - 34 + dy} size={36} w="K" color={col} text={txt} o={o} />;
  return (
    <>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {URBAN.map((u, i) => {
          const isTop = i === 11; const lift = isTop ? topOut : 0;
          const v = lerp(vals[i], MEAN_U, melt);
          const w = BWID(i) - 6;
          const h = v * SCY; const x = XL[i] + 3; const y = BASE - h - lift * 380;
          const mid = (i === 5 || i === 6) && hiMid > 0;
          const fill = rural > 0.5 ? (mid ? TEAL : '#2C6E7A') : isTop ? AMBER : mid ? AMBER_L : SLATE;
          const pw = lerp(w, w / 2 - 2, pair);
          return <g key={i} opacity={1 - lift}>
            <rect x={x + (w - pw) * pair} y={y} width={pw} height={h} rx={5} fill={fill} />
            {pair > 0 && <rect x={x} y={BASE - RURAL[i] * SCY} width={pw} height={RURAL[i] * SCY} rx={5} fill={TEAL} opacity={pair} />}
          </g>;
        })}
        <line x1={X0 - 10} x2={X0 + XW + 10} y1={BASE + 2} y2={BASE + 2} stroke={MUTED} strokeWidth={3} />
        {/* mean line */}
        <g opacity={showMean}>
          <line x1={X0 - 20} x2={X0 + XW + 20} y1={yOf(meanLine)} y2={yOf(meanLine)} stroke={AMBER} strokeWidth={4} strokeDasharray="14 10" />
          {t > tFall && <line x1={X0 - 20} x2={X0 + XW + 20} y1={yOf(MEAN_U)} y2={yOf(MEAN_U)} stroke={AMBER} strokeWidth={2} strokeDasharray="6 10"
            opacity={0.5 * (1 - R(t, s23 - 0.3, 0.4))} />}
        </g>
        {/* the middle person marker */}
        <g opacity={R(t, tMeets - 0.4, 0.5) * (1 - R(t, tWeight - 0.5, 0.4))}>
          <line x1={midX} x2={midX} y1={330} y2={BASE} stroke={WHITE} strokeWidth={4} />
          <Person x={midX} y={322} s={1.1} c={WHITE} />
        </g>
        {/* bracket between the two middle groups' averages */}
        {/* the ₹700 gap */}
        <g opacity={R(t, tLift - 0.3, 0.5) * (1 - R(t, s23 - 0.3, 0.3))}>
          <path d={`M${X0 + XW + 40},${yOf(MEAN_U)} h22 V${yOf(MEAN_U_NO_TOP)} h-22`} fill="none" stroke={AMBER} strokeWidth={5} />
        </g>
      </svg>
      {/* axis captions */}
      <Lbl x={X0} y={BASE + 34} anchor="l" size={24} w="S" color={MUTED} text="poorest" o={1 - melt} />
      <Lbl x={X0 + XW} y={BASE + 34} anchor="r" size={24} w="S" color={MUTED} text="richest" o={1 - melt} />
      <Lbl x={X0 + XW / 2} y={BASE + 34} size={24} w="S" color={MUTED} text={pair > 0.5 ? 'VILLAGES AND CITIES · people lined up by spending' : rural > 0.5 ? 'VILLAGES · people lined up by spending' : 'CITIES · people lined up by spending'} o={1 - melt} />
      {/* 17. villages beside cities */}
      <Lbl x={480} y={190} size={36} w="X" color={TEAL} text="■ villages" o={pair} anchor="l" />
      <Lbl x={760} y={190} size={36} w="X" color={AMBER} text="■ cities" o={pair} anchor="l" />
      <Lbl x={XL[0] + 30} y={BASE - RURAL[0] * SCY - 40} size={36} w="K" color={TEAL} text="₹1,677" o={R(t, tVOne - 0.1, 0.4) * pair} />
      <Lbl x={XL[11] - 60} y={BASE - RURAL[11] * SCY - 40} size={40} w="K" color={TEAL} text="₹10,137" o={R(t, tVTen - 0.1, 0.4) * pair} />
      <div style={{position: 'absolute', left: 960, top: 260, transform: 'translate(-50%,0)', opacity: R(t, tVSix - 0.3, 0.4) * pair,
        fontFamily: font('K'), fontSize: 56, color: NAVY, background: TEAL, padding: '6px 26px', borderRadius: 16}}>VILLAGES: ABOUT 6 TIMES</div>
      {/* 18-20. the middle person */}
      <Lbl x={midX} y={215} size={36} w="K" color={WHITE} text="THE MIDDLE PERSON" o={R(t, tMeets, 0.5) * (1 - R(t, tWeight - 0.5, 0.4))} />
      {label(5, inr(vals[5]), R(t, tSix - 0.2, 0.4) * (1 - R(t, s21 - 0.4, 0.3)), rural > 0.5 ? TEAL : AMBER_L, 0)}
      {label(6, inr(vals[6]), R(t, tSix + 0.4, 0.4) * (1 - R(t, s21 - 0.4, 0.3)), rural > 0.5 ? TEAL : AMBER_L, -40)}
      <Lbl x={X0 - 28} y={yOf(meanLine)} anchor="r" size={34} w="K" color={AMBER} text="MEAN" o={showMean} />
      <Lbl x={X0 - 28} y={yOf(meanLine) + 38} anchor="r" size={30} w="K" color={AMBER} text={inr(meanLine)} o={showMean} />
      <Lbl x={X0 + 20} y={290} anchor="l" size={34} w="X" color={WHITE} text="pulled up by the long tail" o={R(t, tLong - 0.2, 0.4) * (1 - R(t, s21 - 0.4, 0.3))} />
      {/* 21-22 */}
      <NOTE t={t} at={tLeft} until={s23 - 0.3} y={880} text="Worked out from MoSPI's own group averages" />
      <Lbl x={X0 + XW + 90} y={(yOf(MEAN_U) + yOf(MEAN_U_NO_TOP)) / 2} anchor="l" size={40} w="K" color={AMBER} text="≈ ₹700" o={R(t, tLift - 0.2, 0.4) * (1 - R(t, s23 - 0.3, 0.3))} />
      <div style={{position: 'absolute', left: 1400, top: 300, transform: 'translate(-50%,0)', opacity: R(t, tLift + 0.3, 0.4) * (1 - R(t, s23 - 0.3, 0.3)), whiteSpace: 'nowrap',
        fontFamily: font('K'), fontSize: 44, color: NAVY, background: AMBER_L, padding: '6px 22px', borderRadius: 14}}>JUST 5 IN EVERY 100 PEOPLE</div>
      <Lbl x={midX} y={170} size={30} w="X" color={MUTED} text="moves far less" o={R(t, tMid22, 0.4) * (1 - R(t, s23 - 0.3, 0.3))} />
      {/* 23. weighted check */}
      {URBAN.map((u, i) => <Lbl key={i} x={XL[i] + BWID(i) / 2} y={BASE + 70} size={22} w="X" color={AMBER_L} text={`×${SHARE[i]}%`}
        o={R(t, tWeight - 0.2 + i * 0.06, 0.3) * (1 - R(t, SEC(23).b - 0.3, 0.3))} />)}
      <div style={{position: 'absolute', left: 960, top: 230, transform: 'translate(-50%,0)', textAlign: 'center', opacity: R(t, tGet + 0.9, 0.5)}}>
        <div style={{fontFamily: font('K'), fontSize: 100, color: AMBER, lineHeight: 1}}>₹6,996 ✓</div>
        <div style={{fontFamily: font('X'), fontSize: 32, color: WHITE, marginTop: 8, opacity: R(t, tAgree - 0.6, 0.4)}}>matches the mean MoSPI reports</div>
      </div>
    </>
  );
};

// ---- 24. try it yourself ----
export const FactSheet: React.FC<{t: number}> = ({t}) => {
  const s = SEC(24).s, tLink = W(24, 'link'), tTable = W(24, 'table'), tTwo = W(24, 'two');
  const p = pop(t, s);
  return (
    <>
      <div style={{position: 'absolute', left: 560, top: 520, width: 560, height: 680, transform: `translate(-50%,-50%) rotate(${lerp(-8, -3, p)}deg) scale(${0.8 + 0.2 * p})`,
        opacity: p, borderRadius: 18, background: '#F4F6FA', boxShadow: '0 40px 90px rgba(0,0,0,0.6)', padding: 40, boxSizing: 'border-box'}}>
        <div style={{fontFamily: font('K'), fontSize: 26, color: NAVY, letterSpacing: 2}}>FACT SHEET</div>
        <div style={{fontFamily: font('K'), fontSize: 38, color: NAVY, lineHeight: 1.15, marginTop: 14}}>Household Consumption Expenditure Survey 2023-24</div>
        <div style={{fontFamily: font('S'), fontSize: 22, color: '#55627a', marginTop: 12}}>Ministry of Statistics and Programme Implementation</div>
        <div style={{marginTop: 26, opacity: R(t, tTable - 0.3, 0.5)}}>
          {CLASSES.map((c, i) => { const mid = (i === 5 || i === 6) && R(t, tTwo - 0.2, 0.4) > 0;
            return <div key={c} style={{display: 'flex', justifyContent: 'space-between', fontFamily: font('S'), fontSize: 19, color: NAVY, padding: '2px 10px',
              background: mid ? AMBER : i % 2 ? '#e4e9f2' : 'transparent', borderRadius: 4}}><span>{c}</span><span>{URBAN[i].toLocaleString('en-IN')}</span></div>; })}
        </div>
      </div>
      <Lbl x={560} y={905} size={22} w="S" color={MUTED} text="redrawn for this video" o={p} />
      <KLine t={t} at={s + 0.3} x={1000} align="left" y={330} size={64} text="Check it yourself" hi={['yourself']} />
      <Lbl x={1000} y={470} anchor="l" size={38} w="X" color={WHITE} text="1. Open the free fact sheet" o={R(t, s + 1.6, 0.4)} />
      <Lbl x={1000} y={540} anchor="l" size={38} w="X" color={WHITE} text="2. Find spending by groups" o={R(t, tTable - 0.2, 0.4)} />
      <Lbl x={1000} y={610} anchor="l" size={38} w="X" color={WHITE} text="3. Look either side of the middle" o={R(t, tTwo - 0.2, 0.4)} />
      <div style={{position: 'absolute', left: 1000, top: 690, opacity: R(t, tLink - 0.2, 0.4), fontFamily: font('K'), fontSize: 36, color: NAVY,
        background: AMBER, padding: '8px 22px', borderRadius: 12}}>LINK IN THE DESCRIPTION</div>
    </>
  );
};

// ---- 25. when the mean is the right tool ----
export const Tools: React.FC<{t: number}> = ({t}) => {
  const s = SEC(25).s, tTot = W(25, 'totals'), tPlan = W(25, 'planner'), tCannot = W(25, 'cannot'), tMedTool = W(25, 'median', 1), tTyp = W(25, 'typical');
  const card = (x: number, at: number, title: string, sub: string, col: string, body: React.ReactNode) => {
    const p = pop(t, at); return <div style={{position: 'absolute', left: x, top: 520, width: 640, height: 560, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * p})`,
      opacity: p, borderRadius: 28, background: PANEL, border: `3px solid ${col}88`, textAlign: 'center', paddingTop: 34, boxSizing: 'border-box'}}>
      <div style={{fontFamily: font('K'), fontSize: 70, color: col}}>{title}</div>
      <div style={{fontFamily: font('X'), fontSize: 36, color: WHITE}}>{sub}</div>{body}</div>;
  };
  const sky = [120, 200, 150, 260, 180, 230, 140, 210];
  return (
    <>
      <KLine t={t} at={s + 0.1} y={140} size={56} text="The mean is not wrong" hi={['not']} until={tTot + 1.2} />
      {card(560, tTot - 0.4, 'MEAN', 'for totals', AMBER, <>
        <svg width={560} height={260} style={{marginTop: 20}}>{sky.map((h, i) => { const g = R(t, tPlan - 0.2 + i * 0.07, 0.4);
          return <rect key={i} x={30 + i * 64} y={250 - h * g} width={52} height={h * g} rx={4} fill={i % 3 ? SLATE : AMBER} />; })}</svg>
        <div style={{fontFamily: font('X'), fontSize: 32, color: AMBER_L, opacity: R(t, tPlan + 1.4, 0.4)}}>mean × people = city total</div></>)}
      {card(1360, tMedTool - 0.4, 'MEDIAN', 'for the typical person', '#3CC6B8', <>
        <svg width={560} height={260} style={{marginTop: 20}}><Person x={280} y={240} s={2.6} c={WHITE} o={R(t, tTyp - 0.3, 0.4)} /></svg>
        <div style={{fontFamily: font('X'), fontSize: 32, color: '#9fe9df', opacity: R(t, tTyp, 0.4)}}>what the middle person lives with</div></>)}
      <Lbl x={1360} y={900} size={30} w="X" color={CORAL} text="the median cannot give a total" o={R(t, tCannot - 0.2, 0.4) * (1 - R(t, tMedTool - 0.6, 0.3))} />
    </>
  );
};

// ---- 26. the common mistake ----
export const Headline: React.FC<{t: number}> = ({t}) => {
  const s = SEC(26).s, tHead = W(26, 'headline'), tMost = W(26, 'most'), tFew = W(26, 'few'), tMed = W(26, 'median');
  const rise = R(t, tFew - 0.2, 1.0, Easing.inOut(Easing.cubic));
  const base = [60, 70, 75, 80, 85, 90, 95, 100, 110, 120, 140, 180];
  const vals = base.map((v, i) => (i >= 10 ? v + rise * (i === 11 ? 130 : 70) : v));
  const mean = vals.reduce((a, b) => a + b, 0) / vals.length; const SC = 1.3, B = 820;
  return (
    <>
      <Example t={t} at={tHead - 0.2} />
      <div style={{position: 'absolute', left: 960, top: 230, transform: `translate(-50%,-50%) rotate(-2deg) scale(${0.85 + 0.15 * pop(t, tHead - 0.3)})`,
        opacity: R(t, tHead - 0.3, 0.3) * (1 - R(t, tMed - 1.2, 0.4)), whiteSpace: 'nowrap', background: '#F4F6FA', padding: '18px 44px', borderRadius: 10, boxShadow: '0 30px 70px rgba(0,0,0,0.5)'}}>
        <div style={{fontFamily: font('K'), fontSize: 66, color: NAVY}}>“AVERAGE SPENDING RISES”</div>
      </div>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, tMost - 0.4, 0.5)}}>
        {vals.map((v, i) => { const x = 450 + i * 92; const up = i >= 10;
          return <g key={i}><rect x={x - 30} y={B - v * SC} width={60} height={v * SC} rx={6} fill={up && rise > 0 ? AMBER : SLATE} />
            <Person x={x} y={B - v * SC - 4} s={0.7} c={up && rise > 0 ? AMBER_L : WHITE} /></g>; })}
        <line x1={400} x2={1520} y1={B - mean * SC} y2={B - mean * SC} stroke={AMBER} strokeWidth={4} strokeDasharray="12 9" />
      </svg>
      <Lbl x={1530} y={B - mean * SC} anchor="l" size={32} w="K" color={AMBER} text="mean" o={R(t, tMost - 0.4, 0.5)} />
      <Lbl x={760} y={880} size={32} w="X" color={WHITE} text="most people: no change" o={R(t, tMost + 0.3, 0.4)} />
      <KLine t={t} at={tMed - 0.9} y={190} size={80} text="What is the median?" hi={['median?']} />
      <KLine t={t} at={s + 0.1} until={tHead - 0.4} y={300} size={70} text="The common mistake" hi={['mistake']} />
    </>
  );
};

// ---- 27. a clue in the gap ----
export const Gauge: React.FC<{t: number}> = ({t}) => {
  const s = SEC(27).s, tWell = W(27, 'well'), tClose = W(27, 'close'), tMany = W(27, 'Many');
  const ang = lerp(-60, 60, R(t, tWell - 0.2, 0.9, Easing.out(Easing.back(1.3)))) + lerp(0, -120, R(t, tClose - 0.2, 0.9, Easing.out(Easing.back(1.3))));
  const gaugeOut = R(t, tMany - 0.4, 0.5);
  const CX = 960, CY = 640, RR = 300;
  const arc = (a0: number, a1: number) => { const p = (a: number) => [CX + RR * Math.sin((a * Math.PI) / 180), CY - RR * Math.cos((a * Math.PI) / 180)];
    const [x0, y0] = p(a0), [x1, y1] = p(a1); return `M${x0},${y0} A${RR},${RR} 0 0 1 ${x1},${y1}`; };
  return (
    <>
      <KLine t={t} at={s + 0.1} y={140} size={56} text="The gap is a clue" hi={['clue']} until={tMany - 0.4} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, s + 0.3, 0.5) * (1 - gaugeOut)}}>
        <path d={arc(-80, -10)} stroke="#3CC6B8" strokeWidth={46} fill="none" strokeLinecap="round" />
        <path d={arc(10, 80)} stroke={AMBER} strokeWidth={46} fill="none" strokeLinecap="round" />
        <g transform={`rotate(${ang},${CX},${CY})`}><polygon points={`${CX - 14},${CY} ${CX + 14},${CY} ${CX},${CY - RR + 40}`} fill={WHITE} /></g>
        <circle cx={CX} cy={CY} r={28} fill={WHITE} />
      </svg>
      <Lbl x={640} y={720} size={36} w="X" color="#3CC6B8" text="close together: evenly spread" o={R(t, tClose - 0.2, 0.4) * (1 - gaugeOut)} />
      <Lbl x={1280} y={720} size={36} w="X" color={AMBER} text="mean far above: a long tail" o={R(t, tWell - 0.2, 0.4) * (1 - gaugeOut)} />
      <div style={{position: 'absolute', left: 960, top: 520, transform: 'translate(-50%,-50%)', opacity: R(t, tMany - 0.2, 0.5), display: 'flex', gap: 40}}>
        {[['MEAN', '₹6,996', AMBER], ['MEDIAN', '₹5,622 to ₹6,334', '#3CC6B8']].map(([a, b, c]) =>
          <div key={a} style={{background: PANEL, border: `2px solid ${c}88`, borderRadius: 22, padding: '26px 40px', textAlign: 'center', minWidth: 460, whiteSpace: 'nowrap'}}>
            <div style={{fontFamily: font('X'), fontSize: 32, letterSpacing: 4, color: c}}>{a}</div>
            <div style={{fontFamily: font('K'), fontSize: a === 'MEAN' ? 96 : 56, color: WHITE, lineHeight: 1.3}}>{b}</div></div>)}
      </div>
      <Lbl x={960} y={720} size={30} w="X" color={WHITE} text="a first check on any new set of numbers · cities, 2023-24" o={R(t, tMany + 0.6, 0.4)} />
      <NOTE t={t} at={tMany + 0.6} y={775} text="Median range = the two groups either side of the middle · MoSPI, HCES 2023-24" />
    </>
  );
};

// ---- 28. one idea to keep ----
export const Takeaway: React.FC<{t: number}> = ({t}) => {
  const s = SEC(28).s, tAsk = W(28, 'Ask'), tRem = W(28, 'remember'), tSpread = W(28, 'spread');
  const cardOut = R(t, tRem - 0.3, 0.5);
  const pts = (amp: number, ph: number) => Array.from({length: 120}, (_, k) => [360 + k * 10, 640 - Math.sin(k / 6 + ph) * amp * (0.7 + 0.3 * Math.sin(k / 17))]);
  const d = (p: number[][]) => 'M' + p.map((q) => q.join(',')).join('L');
  const draw = R(t, tRem + 0.6, 1.4);
  return (
    <>
      <div style={{position: 'absolute', left: 960, top: 450, transform: `translate(-50%,-50%) scale(${0.85 + 0.15 * pop(t, s + 0.2)})`, opacity: R(t, s, 0.4) * (1 - cardOut),
        textAlign: 'center', width: 1300}}>
        <div style={{fontFamily: font('X'), fontSize: 34, letterSpacing: 6, color: MUTED}}>ONE IDEA TO KEEP</div>
        <div style={{fontFamily: font('K'), fontSize: 82, color: WHITE, lineHeight: 1.15, marginTop: 18}}>When numbers are uneven,</div>
        <div style={{fontFamily: font('K'), fontSize: 82, color: NAVY, background: AMBER, display: 'inline-block', padding: '0 24px', borderRadius: 18, marginTop: 10,
          opacity: R(t, tAsk - 0.2, 0.4)}}>ask for the median too</div>
      </div>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, tRem, 0.5)}}>
        <line x1={340} x2={1580} y1={640} y2={640} stroke={MUTED} strokeWidth={3} strokeDasharray="10 8" />
        <path d={d(pts(30, 0).slice(0, Math.max(2, Math.floor(120 * draw))))} fill="none" stroke="#3CC6B8" strokeWidth={6} />
        <path d={d(pts(170, 1).slice(0, Math.max(2, Math.floor(120 * draw))))} fill="none" stroke={AMBER} strokeWidth={6} />
      </svg>
      <Lbl x={1600} y={640} anchor="l" size={28} w="X" color={MUTED} text="same average" o={R(t, tRem + 1.4, 0.4)} />
      <div style={{position: 'absolute', left: 960, top: 250, transform: 'translate(-50%,0)', textAlign: 'center', opacity: R(t, tSpread - 0.3, 0.5)}}>
        <div style={{display: 'inline-block', fontFamily: font('K'), fontSize: 30, letterSpacing: 6, color: NAVY, background: AMBER, padding: '6px 18px', borderRadius: 10}}>NEXT · EP 02</div>
        <div style={{fontFamily: font('K'), fontSize: 110, color: WHITE, lineHeight: 1.1}}>SPREAD</div>
      </div>
    </>
  );
};
