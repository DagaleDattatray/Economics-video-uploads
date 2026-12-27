// Episode 3 data: India, Census 2011, persons by single year of age (table C-13), as in CEIC's copy of the table
// (read 26 Dec 2026). Age 99 is missing from that copy (drawn as 0, far too small to see); index 100 is "100 and over".
export const AGES: number[] = [
  20311234, 21755197, 23056268, 23974041, 23710038, 26054230, 25654245, 24826640, 26968373, 23424638,
  30552107, 24740946, 27877307, 24280683, 25258169, 25899454, 24592293, 21217467, 27958147, 20859088,
  28882735, 19978972, 23528225, 19154055, 19880235, 27768078, 20076997, 16709350, 22127016, 14732524,
  30399029, 13823245, 17613544, 12764541, 13994592, 28422631, 15827717, 11692231, 17471758, 11726347,
  28528992, 11567894, 13380642, 9334352, 9626232, 23872961, 10992678, 7951297, 11649592, 7851799,
  21462422, 7885966, 7735164, 5590790, 6394912, 15607546, 7071837, 4599026, 6718934, 5148712,
  17810689, 6026813, 5745143, 3994105, 4086957, 13022352, 4511946, 2605082, 3548373, 2767230,
  10986280, 3084183, 2250929, 1366536, 1520914, 4772346, 1667133, 835048, 1068415, 889561,
  3784938, 1027816, 603793, 380185, 423497, 1264798, 447898, 221411, 235640, 213420,
  833072, 258297, 153561, 94630, 106974, 272534, 120268, 71413, 104511, 0, 605778,
];
export const AGE_MAX = 30552107;
// five-year groups 0-4 ... 95-99, then 100+
export const FIVE: number[] = Array.from({length: 20}, (_, g) => AGES.slice(g * 5, g * 5 + 5).reduce((a, b) => a + b, 0));
export const SRC = 'Census of India 2011, population by single year of age (table C-13)';
// made-up test marks: 30 students, counts per 10-mark bin (0-10 ... 90-100)
export const MARKS_BINS = [0, 1, 1, 2, 4, 6, 9, 4, 2, 1];
// 30 made-up marks consistent with the bins (for the dots)
export const MARKS: number[] = (() => {
  const out: number[] = [];
  MARKS_BINS.forEach((c, b) => { for (let i = 0; i < c; i++) out.push(b * 10 + 1 + ((i * 37 + b * 13) % 9)); });
  return out;
})();
// last digit of age, ages 23 to 62: share of people (%)
export const LAST_DIGIT = (() => {
  const s = Array(10).fill(0);
  for (let a = 23; a <= 62; a++) s[a % 10] += AGES[a];
  const tot = s.reduce((a, b) => a + b, 0);
  return s.map((v) => (v / tot) * 100);
})();
export const crore = (n: number) => n / 1e7;
