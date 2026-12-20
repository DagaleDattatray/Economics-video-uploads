// Scenes for sections 1-5: hook, series card, the survey, per capita, the mean.
import React from 'react';
import {Easing, interpolate} from 'remotion';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, font} from '../kit/kit';
import {W, SS, SEC, R, pop, lerp, inr, cl, KLine, Lbl, TermCard, Example, Stat, Person, NOTE, PANEL, SLATE, TEAL} from './lib';
import {URBAN, SHARE, MEAN_U} from './data';
import IND from './india.json';

// ---- 1. the puzzle ----
export const Hook: React.FC<{t: number}> = ({t}) => {
  const tSix = W(1, 'six'), tRup = W(1, 'rupees', 0, true), tMore = W(1, 'More'), tHow = W(1, 'How');
  const cnt = interpolate(t, [tSix - 0.1, tRup], [0, MEAN_U], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const up = R(t, tMore - 0.3, 0.7, Easing.inOut(Easing.cubic));
  const gone = R(t, tHow - 0.2, 0.4);
  // 20 figures, each 5% of city dwellers, standing on columns as tall as their group's average spending
  const cols: number[] = []; URBAN.forEach((v, i) => { for (let k = 0; k < SHARE[i] / 5; k++) cols.push(v); });
  const X0 = 400, DX = 58, BASE = 840, SC = 330 / 20310, meanY = BASE - MEAN_U * SC;
  const show = R(t, tMore - 0.2, 0.5);
  return (
    <>
      <div style={{position: 'absolute', left: 0, right: 0, top: lerp(250, 120, up), textAlign: 'center', opacity: 1 - gone,
        transform: `scale(${lerp(1, 0.62, up)})`, transformOrigin: '50% 0%'}}>
        <div style={{fontFamily: font('K'), fontSize: 200, color: AMBER, lineHeight: 1, textShadow: `0 0 60px ${AMBER}55`}}>{inr(cnt)}</div>
        <div style={{fontFamily: font('X'), fontSize: 36, letterSpacing: 5, color: WHITE, marginTop: 14}}>AVERAGE SPENDING PER PERSON, PER MONTH</div>
        <div style={{fontFamily: font('S'), fontSize: 30, color: MUTED, marginTop: 8}}>Indian cities · 2023-24</div>
      </div>
      <KLine t={t} at={tHow} y={150} size={70} text="How can most people be below average?" hi={['below', 'average?']} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: show}}>
        {cols.map((v, i) => {
          const g = R(t, tMore + i * 0.05, 0.5); const h = v * SC * g; const x = X0 + i * DX; const below = v < MEAN_U;
          const dim = R(t, tMore + 1.3, 0.5);
          const c = below ? (dim > 0 ? `rgba(138,155,184,${1 - 0.45 * dim})` : WHITE) : WHITE;
          return <g key={i}>
            <rect x={x - 18} y={BASE - h} width={36} height={h} rx={6} fill={below ? SLATE : AMBER} opacity={0.85} />
            <Person x={x} y={BASE - h - 2} s={0.62} c={below ? c : AMBER_L} o={g} />
          </g>;
        })}
        <line x1={X0 - 50} x2={X0 + DX * 19 + 50} y1={meanY} y2={meanY} stroke={AMBER} strokeWidth={4} strokeDasharray="14 10"
          opacity={R(t, tMore + 0.9, 0.4)} />
      </svg>
      <Lbl x={X0 + DX * 19 + 70} y={meanY} anchor="l" size={28} color={AMBER} o={show * R(t, tMore + 0.9, 0.4)} text="average ₹6,996" w="X" />
      <div style={{position: 'absolute', left: X0 + DX * 5.5, top: 560, transform: 'translate(-50%,0)', opacity: R(t, tMore + 1.4, 0.5) * (1 - gone * 0.0),
        fontFamily: font('K'), fontSize: 40, color: NAVY, background: AMBER_L, padding: '8px 22px', borderRadius: 14}}>MORE THAN HALF SPEND LESS</div>
      <NOTE t={t} at={tMore + 1.6} y={885} text="Each figure = 5% of city dwellers, at their group's average · MoSPI, HCES 2023-24" />
    </>
  );
};

// ---- 2. series card ----
export const Series: React.FC<{t: number}> = ({t}) => {
  const a = SEC(2).s; const tEach = W(2, 'Each'), tAv = W(2, 'average', 1), tWho = SS(2, 2);
  const p = pop(t, a); const out = R(t, tWho - 0.4, 0.5);
  const steps = ['ONE IDEA', 'EVERYDAY WORDS', 'REAL NUMBERS FROM INDIA'];
  return (
    <>
      <div style={{position: 'absolute', left: 0, right: 0, top: lerp(330, 170, out), textAlign: 'center', transform: `scale(${lerp(1, 0.7, out)})`}}>
        <div style={{display: 'inline-block', fontFamily: font('K'), fontSize: 34, letterSpacing: 6, color: NAVY, background: AMBER, padding: '8px 22px',
          borderRadius: 12, transform: `scale(${p})`}}>EP 01</div>
        <div style={{fontFamily: font('K'), fontSize: 120, color: WHITE, marginTop: 24, lineHeight: 1, opacity: cl(p * 1.5),
          letterSpacing: interpolate(t - a, [0, 1.5], [24, 2], {extrapolateRight: 'clamp'})}}>STATISTICS</div>
        <div style={{fontFamily: font('X'), fontSize: 56, color: AMBER_L, letterSpacing: 10, marginTop: 10, opacity: R(t, a + 0.5, 0.6)}}>IN PLAIN WORDS</div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 690, display: 'flex', justifyContent: 'center', gap: 30, opacity: 1 - out}}>
        {steps.map((s, i) => { const q = pop(t, tEach + 0.6 + i * 1.2); return (
          <div key={i} style={{fontFamily: font('X'), fontSize: 32, color: WHITE, background: PANEL, border: `2px solid ${SLATE}`, padding: '14px 26px',
            borderRadius: 16, opacity: q, transform: `translateY(${(1 - q) * 30}px)`}}><span style={{color: AMBER}}>{i + 1} </span>{s}</div>); })}
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 560, textAlign: 'center', opacity: R(t, tAv - 0.6, 0.5), transform: `scale(${0.9 + 0.1 * pop(t, tAv - 0.6)})`}}>
        <span style={{fontFamily: font('K'), fontSize: 110, color: WHITE}}>“the </span>
        <span style={{fontFamily: font('K'), fontSize: 110, color: NAVY, background: AMBER, padding: '0 18px', borderRadius: 18}}>average</span>
        <span style={{fontFamily: font('K'), fontSize: 110, color: WHITE}}> Indian”</span>
        <span style={{fontFamily: font('K'), fontSize: 140, color: AMBER, marginLeft: 16, display: 'inline-block', transform: `rotate(${Math.sin(t * 3) * 6}deg)`,
          opacity: R(t, tAv + 0.8, 0.4)}}>?</span>
      </div>
    </>
  );
};

// ---- 3 + 4. the survey, spending per person ----
const CATS = ['FOOD', 'RENT', 'FUEL', 'TRAVEL', 'SCHOOL FEES', 'AND MUCH MORE'];
export const Survey: React.FC<{t: number}> = ({t}) => {
  const a = SEC(3).s; const tVis = W(3, 'visited'), tTwo = W(3, 'two'), tRec = W(3, 'recorded'), tFood = W(3, 'food'), tMonth = W(3, 'month'),
    tDiv = W(3, 'divided'), b3 = SEC(4).s;
  const tPer = W(4, 'capita'), tJust = W(4, 'just'), tVil = W(4, 'villages'), tCit = W(4, 'cities'), tFree = W(4, 'free');
  const mapOut = R(t, tRec - 0.3, 0.6, Easing.inOut(Easing.cubic));
  const mx = lerp(250, -700, mapOut), my = 170;
  const nDots = Math.floor(IND.dots.length * R(t, tVis - 0.2, 3.2, Easing.inOut(Easing.quad)));
  const hh = interpolate(t, [tTwo, tTwo + 3.2], [0, 261953], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const catsOut = R(t, tDiv - 0.4, 0.5); const famIn = R(t, tDiv - 0.2, 0.6); const famOut = R(t, b3 - 0.2, 0.5);
  const s4 = t >= b3 - 0.3;
  return (
    <>
      {/* India map with survey dots */}
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <g transform={`translate(${mx},${my})`} opacity={1 - mapOut * 0.9}>
          <path d={IND.d} fill="#22324F" stroke={SLATE} strokeWidth={2} opacity={R(t, a, 0.8)} />
          {IND.dots.slice(0, nDots).map((d, i) => <circle key={i} cx={d[0]} cy={d[1]} r={3.2 + d[2] * 2} fill={i % 9 ? AMBER : AMBER_L}
            opacity={0.55 + 0.4 * Math.sin(t * 3 + i)} />)}
        </g>
      </svg>
      {(() => { const tHh = W(3, 'household'), tMin = W(3, 'ministry'), tFor = W(3, 'For'); const g = pop(t, tHh - 0.2) * (1 - R(t, tTwo - 0.6, 0.35));
        if (g <= 0.001) return null;
        return <div style={{position: 'absolute', left: 1290, top: 420, transform: `translate(-50%,-50%) translateY(${(1 - Math.min(1, g)) * 30}px)`, textAlign: 'center', opacity: Math.min(1, g), width: 820}}>
          <div style={{display: 'inline-block', fontFamily: font('X'), fontSize: 26, letterSpacing: 5, color: NAVY, background: AMBER_L, padding: '8px 18px', borderRadius: 10}}>THE SOURCE</div>
          <div style={{fontFamily: font('K'), fontSize: 64, color: WHITE, lineHeight: 1.1, marginTop: 22}}>Household Consumption<br />Expenditure Survey</div>
          <div style={{fontFamily: font('X'), fontSize: 34, color: MUTED, marginTop: 18, opacity: R(t, tMin - 0.6, 0.4)}}>by the Ministry of Statistics (MoSPI)</div>
          <div style={{fontFamily: font('K'), fontSize: 96, color: AMBER, marginTop: 14, opacity: R(t, tFor - 0.1, 0.4)}}>2023-24</div>
        </div>; })()}
      <div style={{position: 'absolute', left: lerp(1290, 2400, mapOut), top: 420, transform: 'translate(-50%,-50%)', textAlign: 'center', opacity: R(t, tTwo - 0.3, 0.5)}}>
        <div style={{fontFamily: font('K'), fontSize: 130, color: AMBER, lineHeight: 1}}>{Math.round(hh).toLocaleString('en-IN')}</div>
        <div style={{fontFamily: font('X'), fontSize: 40, letterSpacing: 6, color: WHITE}}>HOUSEHOLDS VISITED</div>
        <div style={{fontFamily: font('S'), fontSize: 28, color: MUTED, marginTop: 8}}>Household Consumption Expenditure Survey, 2023-24</div>
      </div>
      {/* what was recorded */}
      <div style={{position: 'absolute', left: 260, right: 260, top: 330, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 26, opacity: 1 - catsOut}}>
        {CATS.map((c, i) => { const q = pop(t, Math.min(tFood - 0.1, tRec + 0.3) + i * 0.35); return <div key={c} style={{fontFamily: font('X'), fontSize: 44, color: i === 5 ? NAVY : WHITE,
          background: i === 5 ? AMBER_L : PANEL, border: `2px solid ${i === 5 ? AMBER_L : SLATE}`, padding: '16px 30px', borderRadius: 18, opacity: q,
          transform: `translateY(${(1 - q) * 40}px) rotate(${(1 - q) * (i % 2 ? 6 : -6)}deg)`}}>{c}</div>; })}
      </div>
      <KLine t={t} at={tMonth - 0.5} until={tDiv - 0.4} y={640} size={60} text="turned into one month's spending" hi={['month\'s']} />
      {/* household divided by its members */}
      {famIn > 0 && famOut < 1 && <div style={{position: 'absolute', inset: 0, opacity: famIn * (1 - famOut)}}>
        <Example t={t} at={tDiv} />
        <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
          {[0, 1, 2, 3].map((k) => { const sp = R(t, tDiv + 1.0, 0.8, Easing.inOut(Easing.cubic)); const x = lerp(820 + k * 90, 560 + k * 270, sp);
            return <Person key={k} x={x} y={720} s={1.5 - (k > 1 ? 0.3 : 0)} c={k < 2 ? WHITE : AMBER_L} />; })}
          <path d="M760,520 L960,380 L1160,520 Z" fill="none" stroke={SLATE} strokeWidth={6} opacity={1 - R(t, tDiv + 1.0, 0.5)} />
        </svg>
        <Lbl x={960} y={330} size={54} w="K" text="₹20,000 a month ÷ 4 people" color={WHITE} o={R(t, tDiv + 0.3, 0.4)} />
        {[0, 1, 2, 3].map((k) => <Lbl key={k} x={560 + k * 270} y={790} size={40} w="K" color={AMBER} text="₹5,000" o={R(t, tDiv + 1.6 + k * 0.15, 0.4)} />)}
        <Lbl x={960} y={860} size={30} w="X" color={WHITE} text="SPENDING PER PERSON" o={R(t, tDiv + 2.2, 0.4)} />
      </div>}
      {/* section 4 */}
      {s4 && <>
        <TermCard t={t} at={tPer - 0.3} until={tVil - 0.4} y={300} term="PER CAPITA" means="= per head" />
        <KLine t={t} at={b3} until={tPer - 0.4} y={300} size={58} text="monthly per capita consumption expenditure" hi={['capita']} />
        <Stat t={t} at={tVil - 0.2} x={640} y={520} label="VILLAGES" value={4122} color={TEAL} />
        <Stat t={t} at={tCit - 0.2} x={1280} y={520} label="CITIES" value={6996} />
        <Lbl x={960} y={730} size={30} w="X" color={WHITE} text="AVERAGE SPENDING PER PERSON, PER MONTH · 2023-24" o={R(t, tCit + 0.6, 0.5)} />
        <NOTE t={t} at={tFree - 0.2} y={800} text="Without the value of free items from government welfare schemes" />
        {t < tJust && t > tPer - 0.3 && null}
      </>}
    </>
  );
};

// ---- 5. the mean ----
export const Mean: React.FC<{t: number}> = ({t}) => {
  const tMean = W(5, 'mean'), tAdd = W(5, 'add'), tThree = W(5, 'Three'), tNine = W(5, 'nine'), tDivd = W(5, 'Divided'), tThr = W(5, 'three', 1);
  const vals = [100, 200, 600]; const SC = 0.55, BASE = 820;
  const level = R(t, tThr - 0.1, 1.0, Easing.inOut(Easing.cubic));
  const sumP = R(t, tNine - 0.3, 0.5);
  return (
    <>
      {(() => { const tA = W(5, 'average'), tSch = W(5, 'school'), tPr = W(5, 'proper');
        const g = pop(t, tA - 0.15) * (1 - R(t, tMean - 0.45, 0.35)); if (g <= 0.001) return null;
        const q = R(t, tPr - 0.1, 0.4);
        return <div style={{position: 'absolute', left: 960, top: 520, transform: `translate(-50%, -50%) scale(${0.9 + 0.1 * g})`, opacity: Math.min(1, g)}}>
          <div style={{width: 820, height: 420, borderRadius: 22, background: '#1E3A2F', border: '16px solid #8A5A34', boxShadow: '0 30px 80px rgba(0,0,0,0.55)', position: 'relative'}}>
            <div style={{position: 'absolute', top: 40, left: 0, right: 0, textAlign: 'center', fontFamily: font('X'), fontSize: 30, letterSpacing: 4, color: '#CFE3D6', opacity: R(t, tSch - 0.1, 0.4)}}>FROM SCHOOL</div>
            <div style={{position: 'absolute', top: 150, left: 0, right: 0, textAlign: 'center', fontFamily: font('K'), fontSize: 84, color: '#F2F5EE'}}>average = <span style={{color: AMBER_L, opacity: q}}>?</span></div>
            <div style={{position: 'absolute', top: 290, left: 0, right: 0, textAlign: 'center', fontFamily: font('X'), fontSize: 34, color: AMBER_L, opacity: q}}>it has a proper name</div>
          </div>
        </div>; })()}
      <TermCard t={t} at={tMean - 0.25} y={140} term="MEAN" means="add everything up, divide by how many" />
      <div style={{position: 'absolute', left: 0, right: 0, top: 260, textAlign: 'center', opacity: R(t, tAdd, 0.5) * (1 - R(t, tThree - 0.4, 0.4))}}>
        <span style={{fontFamily: font('K'), fontSize: 62, color: WHITE}}>mean = </span>
        <span style={{display: 'inline-block', verticalAlign: 'middle', textAlign: 'center'}}>
          <div style={{fontFamily: font('X'), fontSize: 46, color: AMBER, borderBottom: `5px solid ${WHITE}`, padding: '0 12px'}}>sum of all values</div>
          <div style={{fontFamily: font('X'), fontSize: 46, color: AMBER_L, padding: '0 12px'}}>number of values</div>
        </span>
      </div>
      <Example t={t} at={tThree - 0.2} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {vals.map((v, i) => { const g = R(t, tThree + 0.3 + i * 0.5, 0.6); const h = lerp(v, 300, level) * SC * g; const x = 660 + i * 300;
          return <g key={i} opacity={g > 0.01 ? 1 : 0}>
            <rect x={x - 80} y={BASE - h} width={160} height={h} rx={14} fill={i === 2 ? AMBER : SLATE} opacity={0.92} />
            <rect x={x - 80} y={BASE - h} width={160} height={10} rx={5} fill="#ffffff" opacity={0.18} />
            <Person x={x} y={BASE + 110} s={0.9} c={WHITE} o={g} />
          </g>; })}
        <line x1={540} x2={1380} y1={BASE - 300 * SC} y2={BASE - 300 * SC} stroke={AMBER_L} strokeWidth={4} strokeDasharray="12 10" opacity={level} />
      </svg>
      {vals.map((v, i) => <Lbl key={i} x={660 + i * 300} y={BASE - lerp(v, 300, level) * SC - 40} size={44} w="K" color={WHITE}
        text={inr(lerp(v, 300, level))} o={R(t, tThree + 0.4 + i * 0.5, 0.4)} />)}
      <Lbl x={1580} y={430} size={70} w="K" color={AMBER} text="₹900" o={sumP * (1 - R(t, tDivd - 0.3, 0.3))} />
      <Lbl x={1580} y={500} size={30} w="X" color={WHITE} text="TOGETHER" o={sumP * (1 - R(t, tDivd - 0.3, 0.3))} />
      <Lbl x={1580} y={430} size={70} w="K" color={AMBER} text="÷ 3 = ₹300" o={R(t, tDivd - 0.2, 0.4)} />
      <Lbl x={1580} y={500} size={30} w="X" color={AMBER_L} text="THE MEAN" o={R(t, tThr, 0.4)} />
    </>
  );
};
