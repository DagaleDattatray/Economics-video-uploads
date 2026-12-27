// Statistics in plain words, Episode 3: 2D scenes. Timing from the voice (W = start of a word in a section).
import React from 'react';
import {AMBER, AMBER_L, MUTED, NAVY, WHITE, BigStat, font} from '../kit/kit';
import {W, SEC, R, pop, cl, lerp, KLine, Lbl, TermCard, Example, NOTE, PANEL, SLATE, TEAL, CORAL} from './lib';
import {AGES, AGE_MAX, FIVE, MARKS_BINS, MARKS, LAST_DIGIT, crore} from './data';

// ---------- shared: SVG histogram ----------
type Box = {x0: number; x1: number; yb: number; h: number};
export const Hist: React.FC<{vals: number[]; max: number; box: Box; k?: number; color?: (i: number) => string; gap?: number;
  o?: number; from?: number; to?: number; glow?: (i: number) => number}> =
  ({vals, max, box, k = 1, color = () => SLATE, gap = 0, o = 1, from = 0, to = vals.length - 1, glow}) => {
  const n = to - from + 1, bw = (box.x1 - box.x0) / n;
  return (
    <g opacity={o}>
      {vals.slice(from, to + 1).map((v, j) => {
        const i = from + j; const show = cl(k * n - j);
        const hh = (v / max) * box.h * show; const g = glow ? glow(i) : 0;
        return <rect key={i} x={box.x0 + j * bw + gap / 2} y={box.yb - hh} width={Math.max(0.5, bw - gap)} height={hh} fill={color(i)}
          rx={Math.min(4, bw * 0.15)} style={g ? {filter: `drop-shadow(0 0 ${8 * g}px ${AMBER})`} : undefined} />;
      })}
      <line x1={box.x0 - 6} x2={box.x1 + 6} y1={box.yb} y2={box.yb} stroke={MUTED} strokeWidth={2} opacity={0.6} />
    </g>
  );
};
const AgeTicks: React.FC<{box: Box; from: number; to: number; step?: number; o?: number}> = ({box, from, to, step = 10, o = 1}) => {
  const n = to - from + 1, bw = (box.x1 - box.x0) / n; const ts: number[] = [];
  for (let a = Math.ceil(from / step) * step; a <= to; a += step) ts.push(a);
  return <g opacity={o}>{ts.map((a) => <text key={a} x={box.x0 + (a - from + 0.5) * bw} y={box.yb + 34} fill={MUTED} fontSize={24}
    fontFamily={font('S')} textAnchor="middle">{a}</text>)}</g>;
};
const Panel: React.FC<{x: number; y: number; w: number; h: number; o?: number; children?: React.ReactNode; border?: string}> = ({x, y, w, h, o = 1, children, border = `${SLATE}aa`}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, opacity: o, borderRadius: 26, background: PANEL,
    border: `2px solid ${border}`, boxShadow: '0 30px 70px rgba(0,0,0,0.45)'}}>{children}</div>
);
const Stamp: React.FC<{t: number; at: number; text: string; x: number; y: number; color?: string; size?: number; until?: number}> =
  ({t, at, text, x, y, color = CORAL, size = 120, until = 1e9}) => {
  const p = pop(t, at, 10); if (p <= 0) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(-8deg) scale(${2.2 - 1.2 * p})`, opacity: cl(p) * (1 - R(t, until, 0.3)),
    fontFamily: font('K'), fontSize: size, color, border: `8px solid ${color}`, borderRadius: 18, padding: '0 30px', letterSpacing: 6}}>{text}</div>;
};
const fmtCr = (n: number) => crore(n).toFixed(n >= 1e8 ? 1 : 2) + ' crore';

// ---------- 1. hook: 29, 30, 31 ----------
export const Hook: React.FC<{t: number}> = ({t}) => {
  const tA = W(1, 'three'), tB = W(1, 'But'), tTw = W(1, 'Twice'), tQ = W(1, 'Were'), tNo = W(1, 'No');
  const bars = [{a: 29, at: tB}, {a: 30, at: tA}, {a: 31, at: tB + 0.6}];
  const o = (1 - R(t, tQ - 0.2, 0.4) * 0.75) * (1 - R(t, tNo - 0.2, 0.3));
  return (
    <>
      <BigStat t={t} at={SEC(1).s + 0.3} until={tA - 0.4} x={960} y={470} big={"121\u00A0crore"} small="PEOPLE COUNTED · CENSUS 2011" color={AMBER} />
      {t > tA - 0.3 && <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: o}}>
        {bars.map(({a, at}, i) => {
          const p = R(t, at, 0.9); const h = (AGES[a] / AGES[30]) * 470 * p; const x = 660 + i * 240;
          return <g key={a}>
            <rect x={x} y={800 - h} width={180} height={h} rx={10} fill={a === 30 ? AMBER : SLATE} />
            <text x={x + 90} y={850} fill={WHITE} fontSize={44} fontFamily={font('K')} textAnchor="middle" opacity={cl(p * 3)}>{a}</text>
            <text x={x + 90} y={800 - h - 22} fill={a === 30 ? AMBER_L : WHITE} fontSize={34} fontFamily={font('X')} textAnchor="middle" opacity={cl(p * 2 - 1)}>{fmtCr(AGES[a])}</text>
          </g>;
        })}
        <text x={960} y={900} fill={MUTED} fontSize={26} fontFamily={font('S')} textAnchor="middle" opacity={R(t, tA + 0.5)}>people who said they were this age</text>
      </svg>}
      {t > tTw - 0.2 && t < tQ + 0.2 && <div style={{position: 'absolute', left: 1420, top: 330, transform: `scale(${pop(t, tTw)})`, fontFamily: font('K'), fontSize: 120,
        color: NAVY, background: AMBER, borderRadius: 24, padding: '0 34px', opacity: 1 - R(t, tQ - 0.2, 0.3)}}>×2</div>}
      <KLine t={t} at={tQ - 0.1} y={190} size={66} text="Twice as many babies in one year?" hi={['babies']} until={tNo - 0.2} />
      <Stamp t={t} at={tNo} text="NO" x={960} y={470} until={tNo + 1.6} />
      <KLine t={t} at={tNo + 1.2} y={430} size={56} text="Something else happened" color={AMBER_L} until={SEC(1).e + 0.3} />
    </>
  );
};

// ---------- 2. series card ----------
export const Series: React.FC<{t: number}> = ({t}) => {
  const s = SEC(2).s; const chips = [
    {at: W(2, 'first'), ep: 'EP 01', txt: 'the average', c: MUTED}, {at: W(2, 'second'), ep: 'EP 02', txt: 'spread', c: MUTED},
    {at: W(2, 'shape'), ep: 'EP 03', txt: 'shape', c: AMBER}];
  return (
    <>
      <KLine t={t} at={s} y={200} size={90} text="STATISTICS" weight="K" />
      <KLine t={t} at={s + 0.3} y={310} size={40} text="IN PLAIN WORDS" color={AMBER_L} weight="X" />
      {chips.map((c, i) => {
        const p = pop(t, c.at); if (p <= 0) return null; const big = i === 2;
        return <div key={i} style={{position: 'absolute', left: 360 + i * 420, top: 560, width: 360, transform: `translate(0,${(1 - p) * 40}px) scale(${big ? 1.08 : 0.95})`, opacity: p,
          textAlign: 'center', padding: '26px 0', borderRadius: 24, background: big ? AMBER : PANEL, border: `2px solid ${big ? AMBER : SLATE}`}}>
          <div style={{fontFamily: font('X'), fontSize: 26, letterSpacing: 4, color: big ? NAVY : MUTED}}>{c.ep}</div>
          <div style={{fontFamily: font('K'), fontSize: 58, color: big ? NAVY : WHITE}}>{c.txt}</div>
        </div>;
      })}
    </>
  );
};

// ---------- 3. build a histogram from 30 test marks ----------
const MB: Box = {x0: 460, x1: 1460, yb: 760, h: 450};
export const Marks: React.FC<{t: number}> = ({t}) => {
  const tH = W(3, 'histogram'), tEx = W(3, 'Here'), t30 = W(3, 'Thirty'), tBins = W(3, 'bins'), tZero = W(3, 'Zero'),
    tCount = W(3, 'count'), tEach = W(3, 'becomes'), tTwo = W(3, 'Two'), tNine = W(3, 'Nine'), tPut = W(3, 'Put'), tOne = W(3, 'look');
  const bw = (MB.x1 - MB.x0) / 10, unit = 46, sq = 40;
  const fall = R(t, tCount, 1.6); const merge = R(t, tEach, 0.8);
  const filled: number[] = Array(10).fill(0);
  const order = MARKS.map((m, i) => ({m, i})).sort((a, b) => ((a.i * 7) % 30) - ((b.i * 7) % 30));
  return (
    <>
      <KLine t={t} at={tH - 0.1} y={150} size={60} text="A histogram shows a shape" hi={['histogram']} until={tEx - 0.2} />
      <Example t={t} at={tEx} />
      <KLine t={t} at={t30} y={150} size={50} text="30 students, marks out of 100" hi={['30']} until={tBins - 0.2} />
      <KLine t={t} at={tBins} y={150} size={50} text="Cut the marks into equal slices: bins" hi={['bins']} until={tEach - 0.2} />
      <KLine t={t} at={tEach} y={150} size={50} text="Bar height = how many in the bin" hi={['height']} until={tPut - 0.2} />
      <KLine t={t} at={tPut} y={150} size={50} text="Bars side by side, no gaps: a histogram" hi={['histogram']} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        {/* axis and bins */}
        <g opacity={R(t, tBins - 0.3)}>
          <line x1={MB.x0} x2={MB.x1} y1={MB.yb} y2={MB.yb} stroke={MUTED} strokeWidth={3} />
          {Array.from({length: 11}, (_, b) => <g key={b}>
            <line x1={MB.x0 + b * bw} x2={MB.x0 + b * bw} y1={MB.yb} y2={MB.yb + 14} stroke={MUTED} strokeWidth={2} />
            <text x={MB.x0 + b * bw} y={MB.yb + 46} fill={b <= 3 || b === 10 ? WHITE : MUTED} fontSize={26} fontFamily={font('S')} textAnchor="middle"
              opacity={R(t, tZero + Math.min(b, 4) * 0.45)}>{b * 10}</text>
          </g>)}
        </g>
        {/* marks: scattered cards, then squares falling into bins, then bars */}
        {order.map(({m, i}, j) => {
          const b = Math.min(9, Math.floor(m / 10)); const slot = filled[b]++;
          const sx = 380 + (j % 10) * 118, sy = 260 + Math.floor(j / 10) * 120;
          const tx = MB.x0 + b * bw + (bw - sq) / 2, ty = MB.yb - (slot + 1) * unit + (unit - sq) / 2;
          const p = pop(t, t30 + 0.3 + j * 0.04); if (p <= 0) return null;
          const f = cl(fall * 1.6 - (j / 30) * 0.6);
          const x = lerp(sx, tx, f), y = lerp(sy, ty, f);
          return <g key={i} opacity={(1 - merge) * cl(p)}>
            <rect x={x} y={y} width={sq + (1 - f) * 50} height={sq} rx={8} fill={f > 0.98 ? AMBER : PANEL} stroke={AMBER} strokeWidth={2} />
            <text x={x + (sq + (1 - f) * 50) / 2} y={y + 28} fill={f > 0.98 ? NAVY : WHITE} fontSize={22} fontFamily={font('X')} textAnchor="middle" opacity={1 - f}>{m}</text>
          </g>;
        })}
        {MARKS_BINS.map((c, b) => {
          const hl = (b === 3 && t > tTwo && t < tNine) || (b === 6 && t > tNine);
          return <g key={b} opacity={merge}>
            <rect x={MB.x0 + b * bw + lerp(10, 0, R(t, tPut, 0.6))} y={MB.yb - c * unit} width={bw - lerp(20, 0, R(t, tPut, 0.6))} height={c * unit}
              fill={hl ? AMBER : TEAL} opacity={hl ? 1 : 0.85} stroke={NAVY} strokeWidth={R(t, tPut, 0.6) * 3} />
            {c > 0 && <text x={MB.x0 + b * bw + bw / 2} y={MB.yb - c * unit - 16} fill={hl ? AMBER_L : WHITE} fontSize={30} fontFamily={font('K')} textAnchor="middle">{c}</text>}
          </g>;
        })}
      </svg>
      <NOTE t={t} at={tOne} y={870} text="where most sit · how spread out · who is far from the rest" />
    </>
  );
};

// ---------- 4. histogram vs bar chart ----------
export const VsBar: React.FC<{t: number}> = ({t}) => {
  const tBar = W(4, 'chart', 1), tHist = W(4, 'In', 1);
  const cats = [{n: 'rice', v: 0.8}, {n: 'wheat', v: 0.65}, {n: 'pulses', v: 0.35}, {n: 'cotton', v: 0.5}];
  return (
    <>
      <KLine t={t} at={SEC(4).s} y={150} size={56} text="Not the same as a bar chart" hi={['bar', 'chart']} />
      <Example t={t} at={SEC(4).s} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <g opacity={R(t, tBar - 0.3)}>
          {cats.map((c, i) => { const h = 380 * c.v * R(t, tBar + i * 0.12, 0.6); return <g key={i}>
            <rect x={210 + i * 160} y={760 - h} width={110} height={h} rx={8} fill={SLATE} />
            <text x={265 + i * 160} y={805} fill={WHITE} fontSize={26} fontFamily={font('S')} textAnchor="middle">{c.n}</text></g>; })}
          <text x={475} y={870} fill={AMBER_L} fontSize={32} fontFamily={font('K')} textAnchor="middle">bar chart: separate things</text>
        </g>
        <g opacity={R(t, tHist - 0.3)}>
          <Hist vals={MARKS_BINS} max={9} box={{x0: 1060, x1: 1720, yb: 760, h: 380}} k={R(t, tHist, 1.2)} color={() => TEAL} />
          {[0, 50, 100].map((v, i) => <text key={v} x={1060 + i * 330} y={800} fill={MUTED} fontSize={24} fontFamily={font('S')} textAnchor="middle">{v}</text>)}
          <text x={1390} y={870} fill={AMBER_L} fontSize={32} fontFamily={font('K')} textAnchor="middle">histogram: slices of one number line</text>
        </g>
      </svg>
    </>
  );
};

// ---------- 5. bin width: too wide, too narrow, about right ----------
export const BinWidth: React.FC<{t: number}> = ({t}) => {
  const tQ = W(5, 'How'), tWide = W(5, 'wide', 1), tNar = W(5, 'narrow'), tKeep = W(5, 'Keep');
  const wide = [MARKS_BINS.slice(0, 5).reduce((a, b) => a + b, 0), MARKS_BINS.slice(5).reduce((a, b) => a + b, 0)];
  const narrow = Array(50).fill(0); MARKS.forEach((m) => narrow[Math.min(49, Math.floor(m / 2))]++);
  const cards = [
    {x: 160, at: tWide, vals: wide, max: 22, lab: 'too wide: 2 bins', c: SLATE},
    {x: 700, at: tNar, vals: narrow, max: 4, lab: 'too narrow: 50 bins', c: SLATE},
    {x: 1240, at: tNar + 1.6, vals: MARKS_BINS, max: 9, lab: 'about right: 10 bins', c: TEAL}];
  return (
    <>
      <KLine t={t} at={tQ - 0.1} y={150} size={60} text="How wide should each bin be?" hi={['wide']} until={tKeep - 0.2} />
      <Example t={t} at={SEC(5).s} />
      {cards.map((c, i) => {
        const p = pop(t, c.at); if (p <= 0) return null;
        return <Panel key={i} x={c.x} y={330} w={520} h={460} o={cl(p)} border={i === 2 ? `${TEAL}aa` : undefined}>
          <svg width={520} height={460} style={{position: 'absolute', inset: 0}}>
            <Hist vals={c.vals} max={c.max} box={{x0: 50, x1: 470, yb: 360, h: 270}} k={R(t, c.at, 0.9)} color={() => c.c} gap={c.vals.length < 5 ? 8 : 0} />
            <text x={260} y={420} fill={WHITE} fontSize={30} fontFamily={font('K')} textAnchor="middle">{c.lab}</text>
          </svg>
        </Panel>;
      })}
      <KLine t={t} at={tKeep} y={150} size={56} text="The census is about to prove it" hi={['census']} />
    </>
  );
};

// ---------- 7. the shape: right skewed, median 24, mean 28 ----------
export const FB: Box = {x0: 170, x1: 1750, yb: 800, h: 520};
const ageX = (a: number, b: Box = FB, from = 0, to = 100) => b.x0 + (a - from + 0.5) * ((b.x1 - b.x0) / (to - from + 1));
export const Shape: React.FC<{t: number}> = ({t}) => {
  const s = SEC(7).s, tTall = W(7, 'tall'), tTail = W(7, 'tail'), tSk = W(7, 'skewed'), tYoung = W(7, 'young'), tHalf = W(7, 'Half'),
    tMean = W(7, 'mean'), tPull = W(7, 'pulls'), tRule = W(7, 'Whenever');
  const mX = ageX(24), aX = ageX(27.8);
  return (
    <>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <rect x={ageX(45)} y={FB.yb - FB.h} width={ageX(100) - ageX(45) + 10} height={FB.h} fill={AMBER} opacity={0.08 * R(t, tTail, 0.6) * (1 - R(t, tSk + 2, 0.6))} rx={20} />
        <Hist vals={AGES} max={AGE_MAX} box={FB} color={(i) => (i <= 24 && t > tHalf ? TEAL : SLATE)} />
        <AgeTicks box={FB} from={0} to={100} />
        {/* median and mean lines */}
        <g opacity={R(t, tHalf, 0.5)}>
          <line x1={mX} x2={mX} y1={FB.yb} y2={FB.yb - FB.h - 20} stroke={TEAL} strokeWidth={4} strokeDasharray="10 8" />
          <text x={mX - 14} y={FB.yb - FB.h - 34} fill={TEAL} fontSize={34} fontFamily={font('K')} textAnchor="end">median 24</text>
        </g>
        <g opacity={R(t, tMean, 0.5)}>
          <line x1={aX} x2={aX} y1={FB.yb} y2={FB.yb - FB.h + 40} stroke={AMBER} strokeWidth={4} strokeDasharray="10 8" />
          <text x={aX + 14} y={FB.yb - FB.h + 40} fill={AMBER_L} fontSize={34} fontFamily={font('K')}>mean ≈ 28</text>
        </g>
        {t > tPull && <path d={`M ${ageX(70)} ${FB.yb - 160} Q ${ageX(50)} ${FB.yb - 250} ${aX + 30} ${FB.yb - FB.h + 110}`} fill="none" stroke={AMBER_L}
          strokeWidth={5} strokeDasharray="1400" strokeDashoffset={1400 * (1 - R(t, tPull, 1.2))} markerEnd="" />}
      </svg>
      <Lbl x={ageX(8)} y={FB.yb - FB.h - 60} text="tall on the left" size={34} color={WHITE} o={R(t, tTall) * (1 - R(t, tHalf - 0.3, 0.3))} w="K" />
      <Lbl x={ageX(72)} y={FB.yb - 230} text="long thin tail of older people" size={34} color={AMBER_L} o={R(t, tTail) * (1 - R(t, tPull - 0.3, 0.3))} w="K" />
      <TermCard t={t} at={tSk - 0.2} term="RIGHT SKEWED" means="the long tail is on the right" y={150} until={tHalf - 0.3} x={1100} />
      <Lbl x={1250} y={330} text="the shape of a young country" size={40} color={AMBER_L} o={R(t, tYoung) * (1 - R(t, tHalf - 0.2, 0.3))} w="K" />
      <Lbl x={ageX(70)} y={FB.yb - 300} text="the tail pulls the mean right" size={34} color={AMBER_L} o={R(t, tPull + 0.5) * (1 - R(t, tRule - 0.2, 0.3))} w="K" />
      <KLine t={t} at={tRule} y={160} size={46} text="Tail on the right: mean above median" hi={['mean', 'median']} x={0} />
      <NOTE t={t} at={s} y={880} text="age in completed years · one bar per age" until={tTall} />
    </>
  );
};

// ---------- 8. the spikes at round ages ----------
export const ZB: Box = {x0: 150, x1: 1770, yb: 800, h: 520};
export const Spikes: React.FC<{t: number}> = ({t}) => {
  const tZoom = W(8, 'closer'), tGiant = W(8, 'giant'), tSmall = W(8, 'smaller'), tAt = W(8, 'holds'), tSide = W(8, 'either');
  const z = R(t, tZoom, 1.4); const from = Math.round(lerp(0, 20, z)), to = Math.round(lerp(100, 75, z));
  const col = (i: number) => (i % 10 === 0 && i >= 20 && t > tGiant ? AMBER : i % 5 === 0 && i >= 20 && t > tSmall ? TEAL : SLATE);
  const x = (a: number) => ageX(a, ZB, from, to);
  const max = AGE_MAX;
  const sp = (a: number) => ZB.yb - (AGES[a] / max) * ZB.h;
  return (
    <>
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <Hist vals={AGES} max={max} box={ZB} from={from} to={to} color={col} gap={z > 0.9 ? 3 : 0}
          glow={(i) => (i === 60 && t > tAt ? 1 : 0)} />
        <AgeTicks box={ZB} from={from} to={to} step={z > 0.6 ? 5 : 10} />
        {t > tAt && <g opacity={R(t, tAt)}>
          <text x={x(60)} y={sp(60) - 24} fill={AMBER_L} fontSize={36} fontFamily={font('K')} textAnchor="middle">age 60: {fmtCr(AGES[60])}</text>
        </g>}
      </svg>
      <Panel x={1330} y={230} w={420} h={190} o={R(t, tSide)}>
        <div style={{padding: '22px 30px', fontFamily: font('K'), fontSize: 32, lineHeight: 1.5, color: WHITE}}>
          <div>age 59: {fmtCr(AGES[59])}</div><div style={{color: AMBER_L}}>age 60: {fmtCr(AGES[60])}</div><div>age 61: {fmtCr(AGES[61])}</div>
        </div>
      </Panel>
      <KLine t={t} at={tZoom} y={150} size={52} text="They do not fall smoothly" until={tGiant - 0.2} />
      <KLine t={t} at={tGiant} y={150} size={52} text="Giant spikes at 30, 40, 50, 60, 70" hi={['30,', '40,', '50,', '60,', '70']} until={tSmall - 0.2} />
      <KLine t={t} at={tSmall} y={150} size={52} text="Smaller spikes at 35, 45, 55, 65" hi={['35,', '45,', '55,', '65']} until={tAt - 0.2} />
    </>
  );
};

// ---------- 9. why: people round their age ----------
export const Rounding: React.FC<{t: number}> = ({t}) => {
  const s = SEC(9).s, tMany = W(9, 'Many'), tRound = W(9, 'round'), tAbout = W(9, 'About'), tAround = W(9, 'Around'), tTF = W(9, 'Thirty'),
    tCount = W(9, 'counting'), tHeap = W(9, 'heaping');
  const nl = (a: number) => 1330 + (a - 40) * 100;
  return (
    <>
      <KLine t={t} at={s} y={150} size={54} text="What jumps is the way people answer" hi={['answer']} until={tHeap - 0.3} />
      {/* census form */}
      <Panel x={170} y={300} w={560} h={430} o={pop(t, tMany)}>
        <div style={{padding: 34, fontFamily: font('S'), color: MUTED, fontSize: 28}}>
          <div style={{fontFamily: font('K'), fontSize: 30, letterSpacing: 4, color: WHITE}}>HOUSEHOLD SCHEDULE</div>
          <div style={{marginTop: 34}}>Name</div><div style={{height: 3, background: SLATE, marginTop: 10}} />
          <div style={{marginTop: 30}}>Age (completed years)</div>
          <div style={{marginTop: 10, height: 74, border: `3px dashed ${AMBER}`, borderRadius: 12, display: 'flex', alignItems: 'center', paddingLeft: 20,
            fontFamily: font('K'), fontSize: 48, color: AMBER_L}}>
            {t > tAbout ? (t > tTF ? '35 or so' : t > tAround ? 'around 60' : 'about 40') : t > tMany + 1 ? '?' : ''}
          </div>
          <div style={{marginTop: 26, fontSize: 24, opacity: R(t, tCount)}}>sometimes the person counting rounds too</div>
        </div>
      </Panel>
      {/* number line: 38, 39, 41, 42 drift to 40 */}
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, tRound - 0.3)}}>
        <line x1={nl(36.5)} x2={nl(43.5)} y1={560} y2={560} stroke={MUTED} strokeWidth={3} />
        {[37, 38, 39, 40, 41, 42, 43].map((a) => <g key={a}>
          <line x1={nl(a)} x2={nl(a)} y1={548} y2={572} stroke={MUTED} strokeWidth={2} />
          <text x={nl(a)} y={612} fill={a === 40 ? AMBER : WHITE} fontSize={a === 40 ? 44 : 32} fontFamily={font('K')} textAnchor="middle">{a}</text>
        </g>)}
        {[38, 39, 41, 42].map((a, i) => {
          const k = R(t, tRound + 0.2 + i * 0.25, 1.0);
          const x = lerp(nl(a), nl(40), k);
          return <circle key={a} cx={x} cy={500 - Math.sin(k * Math.PI) * 60 - (k > 0.99 ? i * 22 : 0)} r={16} fill={AMBER_L} />;
        })}
        <circle cx={nl(40)} cy={500 - 4 * 22} r={16} fill={AMBER_L} opacity={R(t, tRound)} />
      </svg>
      <TermCard t={t} at={tHeap - 0.2} term="AGE HEAPING" means="answers heap up on round numbers" y={760} x={1250} />
    </>
  );
};

// ---------- 10. measuring it: last digit of age ----------
export const LastDigit: React.FC<{t: number}> = ({t}) => {
  const tIf = W(10, 'If'), tBet = W(10, 'Between'), tThree = W(10, 'three'), tGap = W(10, 'gap');
  const b: Box = {x0: 400, x1: 1520, yb: 760, h: 440}; const bw = (b.x1 - b.x0) / 10; const max = 20;
  const yy = (v: number) => b.yb - (v / max) * b.h;
  return (
    <>
      <KLine t={t} at={SEC(10).s} y={150} size={50} text="Last digit of age, ages 23 to 62" hi={['Last', 'digit']} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
        <line x1={b.x0} x2={b.x1} y1={b.yb} y2={b.yb} stroke={MUTED} strokeWidth={2} />
        {LAST_DIGIT.map((v, d) => {
          const h = (v / max) * b.h * R(t, tBet + d * 0.08, 0.7); const hot = d === 0 || d === 5;
          return <g key={d}>
            <rect x={b.x0 + d * bw + 10} y={b.yb - h} width={bw - 20} height={h} rx={8} fill={hot ? AMBER : SLATE} />
            <text x={b.x0 + d * bw + bw / 2} y={b.yb + 40} fill={hot ? AMBER_L : WHITE} fontSize={34} fontFamily={font('K')} textAnchor="middle">{d}</text>
            <text x={b.x0 + d * bw + bw / 2} y={b.yb - h - 14} fill={WHITE} fontSize={24} fontFamily={font('S')} textAnchor="middle" opacity={R(t, tBet + 1.2)}>{v.toFixed(0)}%</text>
          </g>;
        })}
        <g opacity={R(t, tIf)}>
          <line x1={b.x0} x2={b.x1} y1={yy(10)} y2={yy(10)} stroke={TEAL} strokeWidth={4} strokeDasharray="12 10" />
          <text x={b.x0 - 16} y={yy(10) + 10} fill={TEAL} fontSize={28} fontFamily={font('K')} textAnchor="end">10% each</text>
        </g>
      </svg>
      <div style={{position: 'absolute', left: 1580, top: 330, width: 300, opacity: R(t, tIf + 1), fontFamily: font('K'), textAlign: 'center'}}>
        <div style={{fontSize: 26, color: MUTED, letterSpacing: 3}}>ENDING IN 0 OR 5</div>
        <div style={{fontSize: 30, color: TEAL, marginTop: 10}}>expected: 1 in 5</div>
        <div style={{fontSize: 80, color: AMBER, marginTop: 20, opacity: R(t, tThree - 0.4)}}>34%</div>
        <div style={{fontSize: 30, color: AMBER_L, opacity: R(t, tThree - 0.2)}}>about 1 in 3</div>
      </div>
      <NOTE t={t} at={tGap} y={880} text="the extra share is the rounding" />
    </>
  );
};

// ---------- 12. two honest pictures ----------
export const TwoPics: React.FC<{t: number}> = ({t}) => {
  const s = SEC(12).s, tFive = W(12, 'five'), tOne = W(12, 'one', 0), tNever = W(12, 'never');
  const L: Box = {x0: 40, x1: 480, yb: 400, h: 300}, Rb: Box = {x0: 40, x1: 480, yb: 400, h: 300};
  const five5 = FIVE.map((v) => v / 5);
  return (
    <>
      <KLine t={t} at={s} y={150} size={60} text="Both pictures are honest" hi={['honest']} />
      <Panel x={300} y={290} w={560} h={520} o={pop(t, s + 0.4)} border={t > tOne ? `${AMBER}aa` : undefined}>
        <svg width={560} height={520} style={{position: 'absolute', inset: 0}}>
          <Hist vals={AGES} max={AGE_MAX} box={{...L, x0: 40, x1: 520}} color={(i) => (i % 5 === 0 && i >= 20 ? AMBER : SLATE)} />
          <text x={280} y={460} fill={WHITE} fontSize={30} fontFamily={font('K')} textAnchor="middle">one-year bars</text>
          <text x={280} y={496} fill={AMBER_L} fontSize={24} fontFamily={font('S')} textAnchor="middle">how people reported their age</text>
        </svg>
      </Panel>
      <Panel x={1060} y={290} w={560} h={520} o={pop(t, s + 0.8)} border={t > tFive && t < tOne ? `${TEAL}aa` : undefined}>
        <svg width={560} height={520} style={{position: 'absolute', inset: 0}}>
          <Hist vals={five5} max={AGE_MAX} box={{...Rb, x0: 40, x1: 520}} color={() => TEAL} gap={2} />
          <text x={280} y={460} fill={WHITE} fontSize={30} fontFamily={font('K')} textAnchor="middle">five-year bars</text>
          <text x={280} y={496} fill={AMBER_L} fontSize={24} fontFamily={font('S')} textAnchor="middle">the broad shape of the population</text>
        </svg>
      </Panel>
      <NOTE t={t} at={tNever} y={880} text="see only the five-year version, and the rounding is invisible" />
    </>
  );
};

// ---------- 13. where analysts use histograms ----------
const mini = (f: (x: number) => number, n = 24) => Array.from({length: n}, (_, i) => Math.max(0, f(i / (n - 1))));
const CARDS = [
  {w: 'Spikes', title: 'spikes at round values', sub: 'how the data was collected', vals: mini((x) => 0.3 + 0.2 * Math.sin(x * 9) + ((Math.round(x * 23) % 6) === 5 ? 0.6 : 0))},
  {w: 'tall', title: 'one bar far away', sub: 'an outlier, or a typing mistake', vals: mini((x) => (x < 0.6 ? Math.exp(-((x - 0.3) ** 2) / 0.02) : 0) + (Math.round(x * 23) === 21 ? 0.5 : 0))},
  {w: 'humps', title: 'two humps', sub: 'two groups mixed together', vals: mini((x) => Math.exp(-((x - 0.3) ** 2) / 0.008) + 0.8 * Math.exp(-((x - 0.72) ** 2) / 0.01))},
  {w: 'skew', title: 'the skew', sub: 'mean or median as the summary?', vals: mini((x) => Math.exp(-x * 4) * (x > 0.04 ? 1 : 0.5))},
];
export const Analysts: React.FC<{t: number}> = ({t}) => {
  const s = SEC(13).s, tFin = W(13, 'finance'), tOps = W(13, 'operations');
  const phase2 = R(t, tFin - 0.3, 0.4);
  return (
    <>
      <KLine t={t} at={s} y={150} size={52} text="Draw the histogram first" hi={['first']} />
      {CARDS.map((c, i) => {
        const p = pop(t, W(13, c.w) - 0.1); if (p <= 0) return null; const x = 170 + (i % 2) * 820, y = 270 + Math.floor(i / 2) * 290;
        return <Panel key={i} x={x} y={y} w={760} h={250} o={cl(p) * (1 - phase2)}>
          <svg width={760} height={250} style={{position: 'absolute', inset: 0}}>
            <Hist vals={c.vals} max={Math.max(...c.vals)} box={{x0: 30, x1: 300, yb: 210, h: 170}} color={() => (i === 0 ? AMBER : TEAL)} />
            <text x={330} y={110} fill={WHITE} fontSize={36} fontFamily={font('K')}>{c.title}</text>
            <text x={330} y={156} fill={AMBER_L} fontSize={26} fontFamily={font('S')}>{c.sub}</text>
          </svg>
        </Panel>;
      })}
      {[{at: tFin, x: 230, title: 'daily returns', sub: 'how often big losses really happen', vals: mini((x) => Math.exp(-((x - 0.5) ** 2) / 0.012) + 0.06, 31)},
        {at: tOps, x: 1010, title: 'waiting times', sub: 'how many wait far longer than average', vals: mini((x) => Math.exp(-x * 5) * (x > 0.03 ? 1 : 0.4) + 0.02, 31)}].map((c, i) => {
        const p = pop(t, c.at); if (p <= 0) return null;
        return <Panel key={i} x={c.x} y={330} w={680} h={460} o={cl(p)}>
          <svg width={680} height={460} style={{position: 'absolute', inset: 0}}>
            <Hist vals={c.vals} max={Math.max(...c.vals)} box={{x0: 50, x1: 630, yb: 330, h: 250}} color={() => (i ? AMBER : TEAL)} k={R(t, c.at, 1)} />
            <text x={340} y={390} fill={WHITE} fontSize={36} fontFamily={font('K')} textAnchor="middle">{c.title}</text>
            <text x={340} y={430} fill={AMBER_L} fontSize={24} fontFamily={font('S')} textAnchor="middle">{c.sub}</text>
          </svg>
        </Panel>;
      })}
    </>
  );
};

// ---------- 14. the common mistake: unequal bins ----------
export const Mistake: React.FC<{t: number}> = ({t}) => {
  const tSup = W(14, 'Suppose'), tHuge = W(14, 'huge'), tCmp = W(14, 'compare'), tEasy = W(14, 'Easiest');
  const a = AGES.slice(0, 15).reduce((x, y) => x + y, 0), b = AGES.slice(15, 20).reduce((x, y) => x + y, 0);
  const fix = R(t, tCmp, 1.0); const scale = 430 / a;
  const ha = lerp(a * scale, (a / 15) * scale * 3.2, fix), hb = lerp(b * scale, (b / 5) * scale * 3.2, fix);
  const x0 = 520, unit = 30; // px per year of age
  return (
    <>
      <KLine t={t} at={SEC(14).s} y={150} size={56} text="The common mistake: unequal bins" hi={['unequal']} until={tEasy - 0.2} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: R(t, tSup - 0.3)}}>
        <line x1={x0 - 20} x2={x0 + 20 * unit + 20} y1={790} y2={790} stroke={MUTED} strokeWidth={2} />
        <rect x={x0} y={790 - ha} width={15 * unit} height={ha} fill={t > tHuge && fix < 0.5 ? CORAL : SLATE} rx={6} />
        <rect x={x0 + 15 * unit + 6} y={790 - hb} width={5 * unit - 6} height={hb} fill={TEAL} rx={6} />
        <text x={x0 + 7.5 * unit} y={830} fill={WHITE} fontSize={28} fontFamily={font('K')} textAnchor="middle">ages 0 to 14</text>
        <text x={x0 + 17.5 * unit} y={830} fill={WHITE} fontSize={28} fontFamily={font('K')} textAnchor="middle">15 to 19</text>
        <text x={x0 + 7.5 * unit} y={790 - ha - 20} fill={WHITE} fontSize={32} fontFamily={font('K')} textAnchor="middle">
          {fix < 0.5 ? fmtCr(a) : (crore(a) / 15).toFixed(2) + ' crore'}</text>
        <text x={x0 + 17.5 * unit} y={790 - hb - 20} fill={WHITE} fontSize={32} fontFamily={font('K')} textAnchor="middle">
          {fix < 0.5 ? fmtCr(b) : (crore(b) / 5).toFixed(2) + ' crore'}</text>
      </svg>
      <Lbl x={1520} y={420} text="3 times as many ages" size={34} color={CORAL} o={R(t, tHuge + 0.5) * (1 - R(t, tCmp - 0.3, 0.3))} w="K" />
      <Lbl x={1520} y={420} text="count per year of age" size={34} color={TEAL} o={R(t, tCmp + 0.4)} w="K" />
      <KLine t={t} at={tEasy} y={150} size={60} text="Easiest of all: keep the bins equal" hi={['equal']} />
    </>
  );
};

// ---------- 15. quick check ----------
export const Quiz: React.FC<{t: number}> = ({t}) => {
  const s = SEC(15).s, tShop = W(15, 'shop'), tMost = W(15, 'Most'), tWhat = W(15, 'What'), tPause = W(15, 'Pause');
  const p = pop(t, tShop);
  return (
    <>
      <KLine t={t} at={s} y={150} size={60} text="Try this one yourself" hi={['yourself']} />
      <Example t={t} at={tShop} />
      <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: cl(p)}}>
        {/* shop counter and a queue */}
        <rect x={260} y={420} width={360} height={260} rx={18} fill={PANEL} stroke={SLATE} strokeWidth={3} />
        <rect x={260} y={380} width={360} height={60} rx={14} fill={AMBER} />
        <text x={440} y={422} fill={NAVY} fontSize={34} fontFamily={font('K')} textAnchor="middle">SHOP</text>
        <circle cx={440} cy={560} r={70} fill="none" stroke={WHITE} strokeWidth={6} />
        <line x1={440} y1={560} x2={440} y2={510} stroke={WHITE} strokeWidth={6} strokeLinecap="round" />
        <line x1={440} y1={560} x2={440 + 40 * Math.cos(t * 2)} y2={560 + 40 * Math.sin(t * 2)} stroke={AMBER_L} strokeWidth={5} strokeLinecap="round" />
      </svg>
      <div style={{position: 'absolute', left: 760, top: 380, width: 1000, opacity: R(t, tMost), fontFamily: font('K'), fontSize: 40, color: WHITE, lineHeight: 1.4}}>
        most wait <span style={{color: TEAL}}>2 or 3 minutes</span><br />a few wait <span style={{color: CORAL}}>20 minutes or more</span>
      </div>
      <div style={{position: 'absolute', left: 760, top: 560, width: 1000, opacity: R(t, tWhat), fontFamily: font('K'), fontSize: 44, color: AMBER_L, lineHeight: 1.35}}>
        What shape? Which is bigger:<br />the mean wait or the median wait?
      </div>
      <NOTE t={t} at={tPause} y={880} text="pause and think · answer in the comments" />
    </>
  );
};

// ---------- 16. takeaway and next ----------
export const Takeaway: React.FC<{t: number}> = ({t}) => {
  const s = SEC(16).s, tAsk = W(16, 'Ask'), tAlw = W(16, 'Always'), tNext = W(16, 'Next');
  const checks = [{w: 'bulk', txt: 'where the bulk sits'}, {w: 'tail', txt: 'how far the tail runs'}, {w: 'tall', txt: 'any bar too tall to be true'}];
  const out = R(t, tNext - 0.3, 0.4);
  const bell = Array.from({length: 41}, (_, i) => Math.exp(-(((i - 20) / 7) ** 2) / 2));
  return (
    <>
      <div style={{opacity: 1 - out}}>
        <KLine t={t} at={s} y={160} size={56} text="Draw its shape before you summarise it" hi={['shape']} until={tAlw - 0.2} />
        {checks.map((c, i) => { const p = pop(t, W(16, c.w) - 0.1); if (p <= 0) return null;
          return <div key={i} style={{position: 'absolute', left: 560, top: 330 + i * 120, opacity: cl(p) * (1 - R(t, tAlw - 0.2, 0.3)), transform: `translateX(${(1 - p) * 40}px)`,
            fontFamily: font('K'), fontSize: 50, color: WHITE}}><span style={{color: AMBER}}>✓ </span>{c.txt}</div>; })}
        <KLine t={t} at={tAlw} y={420} size={64} text="Look at the shape, not only the average" hi={['shape']} />
        {t < tAsk && <NOTE t={t} at={s + 1} y={880} text="one idea to keep" />}
      </div>
      {t > tNext - 0.3 && <>
        <div style={{position: 'absolute', left: 0, right: 0, top: 160, textAlign: 'center', opacity: out}}>
          <span style={{fontFamily: font('K'), fontSize: 28, letterSpacing: 5, color: NAVY, background: AMBER, padding: '6px 18px', borderRadius: 10}}>NEXT · EP 04</span>
        </div>
        <KLine t={t} at={tNext} y={230} size={78} text="HOW UNUSUAL IS ONE NUMBER?" weight="K" />
        <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity: out}}>
          <Hist vals={bell} max={1} box={{x0: 660, x1: 1260, yb: 760, h: 300}} k={R(t, tNext + 0.4, 1.2)} color={(i) => (i === 33 ? AMBER : TEAL)} gap={3} />
        </svg>
        <Lbl x={960} y={820} text="the z score, with this year's monsoon rainfall" size={34} color={AMBER_L} o={R(t, tNext + 1.2)} w="K" />
      </>}
    </>
  );
};
