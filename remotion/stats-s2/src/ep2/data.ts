// MoSPI CPI (base 2012), all-India Combined, year-on-year inflation (%) as printed in each monthly press release
// (provisional month, Annex II), Jan 2024 to Dec 2025. Means and standard deviations worked out here.
import D from './cpi.json';
export const LABELS: string[] = D.labels;
export const CER: number[] = D.cereals;
export const VEG: number[] = D.vegetables;
const mean = (x: number[]) => x.reduce((a, b) => a + b, 0) / x.length;
const sd = (x: number[]) => { const m = mean(x); return Math.sqrt(x.reduce((a, b) => a + (b - m) ** 2, 0) / x.length); };
export const MC = mean(CER), MV = mean(VEG), SC = sd(CER), SV = sd(VEG);   // 5.54, 6.46, 2.74, 22.56
export const MV24 = mean(VEG.slice(0, 12)), MV25 = mean(VEG.slice(12));       // 26.81, -13.89
export const CPI_SRC = 'Source: MoSPI, Consumer Price Index (base 2012), monthly press releases, Jan 2024 to Dec 2025';
