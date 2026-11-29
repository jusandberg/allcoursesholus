// Nutritional Counselling, Lessons 9 and 10 rebuilt from Chapters 16 to 19 (adults and older adults)
const { C, sh, circ, ell, rect, line, dash, shine, T, arrow, ring, outline, fig, f, smooth, box, person, body } = require('./lib.js');
const K = 1.3;
const L = (x, y, s, c, a, sz) => T(x, y, s, { s: Math.round((sz || 22) * K), c, a: a || 'start' });
const M = (x, y, s, c, sz) => T(x, y, s, { s: Math.round((sz || 22) * K), c, a: 'middle' });
const bar = (x, y, w, h, c, lab, tc) => rect(x, y - h, w, h, 10, c) + T(x + w / 2, y + 26, lab, { s: 22, c: tc || C.ink });
const chromo = (x, len, cap) => rect(x - 18, 200 - len / 2, 36, len, 18, '#b49ac0') + rect(x - 18, 200 - len / 2, 36, cap, 18, '#d3a84b') + rect(x - 18, 200 + len / 2 - cap, 36, cap, 18, '#d3a84b');
// a glass: x centre, bottom y, width, height, liquid colour, fill share
const glass = (x, y, w, h, c, k) => rect(x - w / 2, y - h, w, h, 12, '#eef3f5') + rect(x - w / 2, y - h * k, w, h * k, 12, c) + shine(x - w / 4, y - h * .8, w * .12, h * .12);
// artery cross-section: outer wall, then lumen of radius r, plaque from the bottom
const artery = (x, y, r, plaque) => circ(x, y, 70, '#e7a9a0') + circ(x, y, 58, '#f6d8d1') + (plaque ? sh(`M${x - 56} ${y + 14} C${x - 40} ${y - plaque} ${x + 40} ${y - plaque} ${x + 56} ${y + 14} C${x + 40} ${y + 56} ${x - 40} ${y + 56} ${x - 56} ${y + 14} Z`, '#ebd08c') : '') + circ(x, y - (plaque ? plaque / 3 : 0), r, '#c8524a');
// horizontal band scale
const band = (x0, x1, y, h, c) => rect(x0, y, x1 - x0, h, 0, c);

module.exports = {
  // ---------- Lesson 9 ----------
  'l9-b2': fig('Where extra fat is stored', '0 0 840 420',
    ell(420, 220, 300, 170, '#fbf3e6'),
    [
      { label: 'Subcutaneous', c: C.goldD, detail: 'First, fat cells under the skin (and on the hips and thighs) get bigger. This fat is not linked to the same risks.', svg: ell(420, 220, 300, 170, '#f5e1a8') + ell(420, 220, 262, 136, '#fbf3e6') + L(80, 60, 'Under the skin', C.goldD) },
      { label: 'Visceral', c: C.rose, detail: 'Next, fat packs in deep in the belly around the organs. Visceral fat drives inflammation and insulin resistance.', svg: [[330, 190], [460, 170], [380, 270], [500, 260], [300, 260], [560, 200]].map(([x, y]) => circ(x, y, 30, '#ebd08c')).join('') + L(560, 60, 'Around the organs', C.rose) },
      { label: 'Ectopic', c: C.plumD, detail: 'Finally, fat is stored inside organs like the liver, heart, blood vessels and muscle.', svg: ell(420, 215, 70, 50, '#b98274') + [[400, 205], [440, 225], [420, 195]].map(([x, y]) => circ(x, y, 9, '#f5e1a8')).join('') + M(420, 300, 'Fat inside the liver', C.plumD, 18) },
      { label: 'After menopause', c: C.blueD, detail: 'Less estrogen shifts fat toward the belly, speeds bone loss and raises heart disease risk.', svg: M(420, 405, 'Less estrogen: more belly fat', C.blueD, 20) }
    ], { hint: 'A cross-section of the abdomen. Tap each label in order.' }),

  'l9-b4': fig('The continuum of nutritional health', '0 0 840 440',
    line('M60 400 L800 400', C.muted, 2),
    ['Resilient and healthy', 'Altered substrate', 'Nonspecific signs', 'Clinical condition', 'Chronic condition', 'Terminal'].map((n, i) => {
      const cs = ['#a3b795', '#c7d2a6', '#ebd08c', '#e6b48a', '#d98f80', '#ad6459'];
      const ds = ['Homeostasis. Guidance: moderation, variety and balance, plus anticipatory guidance.', 'Intake doesn\'t meet needs. Reserves are drawn down (protein from muscle, calcium from bone). Only lab tests would show it.', 'Belly fat, higher blood pressure and insulin resistance appear. Screening and counselling help here.', 'A diagnosis is made: atherosclerosis, osteoporosis, type 2 diabetes, cancer, depression.', 'Permanent damage. The goal is managing it and preventing complications.', 'Body systems shut down and life ends.'];
      const x = 80 + i * 122, h = 320 - i * 48;
      return { label: n, c: cs[i] === '#a3b795' ? C.deep : cs[i] === '#ad6459' ? C.rose : C.goldD, detail: ds[i], svg: rect(x, 400 - h, 104, h, 14, cs[i]) + T(x + 52, 400 - h - 14, String(i + 1), { s: 34, c: C.ink, w: 700 }) };
    }), { hint: 'Steps down from health to disease. Earlier stages can still be reversed.' }),

  'l9-b5': fig('Where a day\'s energy goes', '0 0 820 380',
    rect(60, 140, 700, 80, 40, '#eceae4'),
    [
      { label: 'Basal metabolism 60–75%', c: C.deep, detail: 'Energy to keep cells and organs running at rest. The brain, liver, gut, heart and kidneys are under 5% of body weight but use about 60% of it.', svg: rect(60, 140, 470, 80, 40, '#a3b795') + M(295, 190, 'BMR 60–75%', '#2f3d2d', 22) },
      { label: 'Digesting food ~10%', c: C.goldD, detail: 'The thermic effect of food: energy to digest, absorb and process food.', svg: rect(530, 140, 70, 80, 0, '#ebd08c') + M(565, 120, 'TEF ~10%', C.goldD, 18) },
      { label: 'Activity 20–40%', c: C.blueD, detail: 'Exercise plus everyday movement like fidgeting. The most variable part.', svg: rect(600, 140, 160, 80, 40, '#a3bcc8') + M(680, 250, 'Activity 20–40%', C.blueD, 18) },
      { label: 'Slow decline', c: C.rose, detail: 'Metabolic rate drops about 2.0% per decade in women and 2.9% in men, mostly from moving less and losing muscle.', svg: L(60, 320, 'Down 2.0% (women) and 2.9% (men) per decade', C.rose, 'start', 20) }
    ]),

  'l9-b6': fig('Mifflin-St Jeor, step by step', '0 0 840 420',
    '',
    [
      { label: '1. Convert', c: C.blueD, detail: 'Pounds ÷ 2.2 = kilograms. Inches × 2.54 = centimetres. Michelle: 131 lb = 59.5 kg; 5\'8" (68 in) = 172.7 cm.', svg: box(420, 60, 640, 64, '#e3edf1', '131 lb = 59.5 kg   ·   68 in = 172.7 cm', C.blueD, 22) },
      { label: '2. Weight and height', c: C.deep, detail: '10 × 59.5 = 595, and 6.25 × 172.7 = 1,079.', svg: box(250, 160, 300, 64, '#e4ecdf', '10 × 59.5 = 595', C.deep, 22) + box(600, 160, 340, 64, '#e4ecdf', '6.25 × 172.7 = 1,079', C.deep, 22) },
      { label: '3. Age and sex', c: C.rose, detail: 'Subtract 5 × age (5 × 49 = 245). Women subtract 161; men add 5.', svg: box(250, 260, 300, 64, '#f4ddd6', '− 5 × 49 = − 245', '#8a3f33', 22) + box(600, 260, 340, 64, '#f4ddd6', 'women − 161 · men + 5', '#8a3f33', 22) },
      { label: '4. REE × activity', c: C.goldD, detail: 'REE ≈ 1,270 Calories. Multiply by an activity factor: 1.4 for light activity gives about 1,780 Calories a day.', svg: box(420, 360, 640, 64, '#f5ecd6', 'REE ≈ 1,270  ×  1.4  ≈  1,780 Calories', '#7a5f22', 24) }
    ], { hint: 'Michelle: 49, 131 lb, 5\'8", lightly active.' }),

  'l9-b7': fig('Fat on a 2,000-Calorie day', '0 0 820 320',
    rect(60, 120, 700, 60, 30, '#eceae4') + [0, 20, 35, 100].map(p => T(60 + 7 * p, 210, p + '%', { s: 21, c: C.muted })).join(''),
    [
      { label: '20–35% from fat', c: C.goldD, detail: 'The adult range for fat is 20–35% of Calories: 400–700 Calories on 2,000.', svg: rect(60 + 140, 120, 105, 60, 0, '#e6c98a') + M(60 + 192, 158, '400–700', '#5f4a1a', 16) + M(252, 100, 'Fat range', C.goldD, 18) },
      { label: 'Checking a food', c: C.blueD, detail: 'Calories from fat ÷ total Calories × 100. A 220-Calorie snack with 79 fat Calories is 36%, just over the range.', svg: box(410, 270, 520, 56, '#e3edf1', '79 ÷ 220 × 100 = 36%', C.blueD, 22) },
      { label: 'Saturated fat under 20 g', c: C.rose, detail: 'The Daily Value for saturated fat is 20 g on 2,000 Calories.', svg: L(60, 60, 'Saturated fat DV: 20 g', C.rose, 'start', 20) },
      { label: 'Two servings', c: C.plumD, detail: 'Label values are per serving. Eating the whole container may double everything.', svg: L(760, 60, 'Count the servings', C.plumD, 'end', 20) }
    ]),

  'l9-b10': fig('One standard drink', '0 0 820 380',
    line('M60 320 L760 320', C.light, 3),
    [
      { label: '12 oz beer', c: C.goldD, detail: 'Regular beer, about 153 Calories. Light beer is about 100.', svg: glass(160, 320, 90, 200, '#ebd08c', .85) + rect(115, 120, 90, 24, 12, '#fbf7ef') + M(160, 360, '12 oz beer', C.goldD, 20) },
      { label: '5 oz wine', c: C.rose, detail: 'Red wine about 125 Calories, dry white about 107.', svg: sh('M370 160 L450 160 C450 230 430 250 410 252 C390 250 370 230 370 160 Z', '#ad6459') + rect(406, 252, 8, 52, 2, '#d7dde0') + ell(410, 312, 36, 8, '#d7dde0') + M(410, 360, '5 oz wine', C.rose, 20) },
      { label: '1.5 oz spirits', c: C.blueD, detail: 'Gin, whisky, rum or vodka. Mixers add more Calories.', svg: glass(650, 320, 70, 80, '#d9c39a', .5) + M(650, 360, '1.5 oz spirits', C.blueD, 20) },
      { label: '13–15 g alcohol each', c: C.deep, detail: 'Each holds about 13–15 g of alcohol (0.5 oz ethanol). Moderation: up to 2 a day for men, 1 for women.', svg: M(410, 60, 'Each ≈ 13–15 g alcohol', C.deep, 24) }
    ]),

  'l9-b12': fig('The hunger and fullness scale', '0 0 840 360',
    line(smooth([[60, 220], [200, 150], [420, 120], [640, 150], [780, 220]]), C.light, 18),
    [['Famished', 60, 220, '#ad6459', 'Shaky, cranky, headache, urgent. Often from food insecurity or very strict restraint.'],
     ['Hungry', 190, 154, '#e6b48a', 'A tolerable empty feeling, knowing a good meal is coming.'],
     ['Hunger gone', 330, 126, '#ebd08c', 'Relief, but eating is still rewarding.'],
     ['Satiety', 470, 124, '#a3b795', 'Ready to stop; food tastes less good. The most satisfying place to stop.'],
     ['Full', 640, 150, '#e6b48a', 'Pleasant now and then, like at a celebration.'],
     ['Stuffed', 780, 220, '#ad6459', 'Uncomfortable, sluggish, maybe nauseated, often with regret.']]
      .map(([n, x, y, c, d]) => ({ label: n, c: c === '#a3b795' ? C.deep : c === '#ad6459' ? C.rose : C.goldD, detail: d, svg: circ(x, y, 26, c) + shine(x - 8, y - 9, 7) + M(x, y + 64, n, C.ink, 18) })),
    { hint: 'From most hungry (left) to most full (right).' }),

  'l9-b16': fig('Measuring the waist', '40 20 760 620',
    body({ dx: 40, dy: 20, k: .62 }),
    [
      { label: 'Where to measure', c: C.blueD, detail: 'Just above the hip bone, level with the navel, parallel to the floor. Snug but not tight, after breathing out.', svg: rect(110, 300, 135, 10, 5, '#6f91a2') + L(300, 300, 'Level with the navel', C.blueD, 'start', 20) },
      { label: 'Men: 102 cm (40 in)', c: C.rose, detail: 'In Canada and the US, a waist of 102 cm (40 in) or more is high risk for men.', svg: L(300, 360, 'Men ≥ 102 cm (40 in)', C.rose, 'start', 20) },
      { label: 'Women: 88 cm (35 in)', c: C.plumD, detail: '88 cm (35 in) or more is high risk for women. Cut-offs are lower for South Asian and Chinese people (90/80 cm).', svg: L(300, 400, 'Women ≥ 88 cm (35 in)', C.plumD, 'start', 20) },
      { label: 'BMI classes', c: C.deep, detail: 'Normal 18.5–24.9, overweight 25–29.9, obesity class I 30–34.9, class II 35–39.9, class III 40+.', svg: L(300, 470, 'BMI: 25 overweight · 30 obesity · 40 severe', C.deep, 'start', 18) }
    ], { hint: 'Belly fat matters more than weight alone.' }),

  'l9-b18': fig('How plaque builds in an artery', '0 0 840 380',
    arrow(220, 170, 290, 170, C.light, { w: 4 }) + arrow(490, 170, 560, 170, C.light, { w: 4 }),
    [
      { label: 'Healthy artery', c: C.deep, detail: 'A wide, flexible channel for blood.', svg: artery(130, 170, 50, 0) + M(130, 290, 'Healthy', C.deep, 20) },
      { label: 'Plaque builds', c: C.goldD, detail: 'Fatty deposits collect over injured artery cells, then fibrous plaque (fat, cholesterol, collagen, white blood cells) forms. It starts in childhood.', svg: artery(390, 170, 32, 40) + M(390, 290, 'Plaque narrows it', C.goldD, 20) },
      { label: 'Ischemia or clot', c: C.rose, detail: 'A narrow artery starves tissue of blood (ischemia). If plaque bursts, a clot can block it: a heart attack or stroke.', svg: artery(660, 170, 12, 70) + M(660, 290, 'Blocked', C.rose, 20) },
      { label: 'HDL and LDL', c: C.blueD, detail: 'HDL carries extra cholesterol to the liver (under 40 is a risk; 60+ protects). LDL delivers it to cells; under 100 is desirable.', svg: M(420, 350, 'HDL under 40 = risk · LDL under 100 = desirable', C.blueD, 18) }
    ]),

  'l9-b20': fig('Metabolic syndrome: any 3 of 5', '0 0 840 380',
    circ(420, 190, 70, '#f6ece2') + M(420, 182, 'Any', C.ink, 22) + M(420, 210, '3 of 5', C.ink, 22),
    [['Waist', 'Men 40 in (102 cm) or more; women 35 in (88 cm) or more.', 160, 90, '#ebd08c'],
     ['Triglycerides', 'Over 150 mg/dL.', 680, 90, '#e6b48a'],
     ['Low HDL', 'Under 40 mg/dL for men, under 50 for women.', 120, 290, '#a3bcc8'],
     ['Blood pressure', '130 systolic or more, or over 85 diastolic.', 720, 290, '#d98f80'],
     ['Fasting glucose', '110 mg/dL or more.', 420, 340, '#a3b795']]
      .map(([n, d, x, y, c]) => ({ label: n, c: C.ink, detail: d, svg: line(`M420 190 L${x} ${y}`, C.light, 3) + rect(x - 95, y - 30, 190, 60, 30, c) + M(x, y + 8, n, '#243341', 19) })),
    { hint: 'Belly fat and insulin resistance are at the root.' }),

  'l9-b21': fig('Diabetes lab ranges', '0 0 840 360',
    T(60, 70, 'Fasting glucose (mg/dL)', { s: 23, c: C.muted, a: 'start' }) + T(60, 230, 'A1C (%)', { s: 23, c: C.muted, a: 'start' }),
    [
      { label: 'Normal', c: C.deep, detail: 'Fasting 70–100 mg/dL; A1C under 5.7%.', svg: band(60, 360, 90, 50, '#a3b795') + band(60, 360, 250, 50, '#a3b795') + M(210, 122, '70–100', '#2f3d2d', 18) + M(210, 282, 'under 5.7', '#2f3d2d', 18) },
      { label: 'Prediabetes', c: C.goldD, detail: 'Fasting 100–125 mg/dL; A1C 5.7–6.4%. Without change, type 2 diabetes follows in 5–10 years.', svg: band(360, 560, 90, 50, '#ebd08c') + band(360, 560, 250, 50, '#ebd08c') + M(460, 122, '100–125', '#5f4a1a', 18) + M(460, 282, '5.7–6.4', '#5f4a1a', 18) },
      { label: 'Diabetes', c: C.rose, detail: 'Fasting 126 mg/dL or more; A1C 6.5% or more. The usual treatment goal is A1C under 7%.', svg: band(560, 780, 90, 50, '#d98f80') + band(560, 780, 250, 50, '#d98f80') + M(670, 122, '126+', '#5a221a', 18) + M(670, 282, '6.5+', '#5a221a', 18) }
    ], { hint: 'A1C shows average blood sugar over the past few months.' }),

  'l9-b22': fig('The diabetes plate', '0 0 820 420',
    circ(330, 210, 180, '#f3f1ec') + circ(330, 210, 160, '#ffffff'),
    [
      { label: '½ non-starchy vegetables', c: C.deep, detail: 'About 1 cup: broccoli, green beans, salad greens, asparagus, zucchini.', svg: sh('M330 50 A160 160 0 0 0 330 370 Z', '#a3b795') + M(250, 214, 'Vegetables', '#2f3d2d', 20) },
      { label: '¼ lean protein', c: C.rose, detail: 'About 3 oz: skinless chicken, fish, lean beef, eggs, cheese, tofu.', svg: sh('M330 210 L330 50 A160 160 0 0 1 490 210 Z', '#d98f80') + M(400, 150, 'Protein', '#5a221a', 18) },
      { label: '¼ grain or starch', c: C.goldD, detail: 'Brown rice, whole-grain bread, pasta, potato or corn. About 15 g carbohydrate per serving.', svg: sh('M330 210 L490 210 A160 160 0 0 1 330 370 Z', '#ebd08c') + M(400, 290, 'Starch', '#5f4a1a', 18) },
      { label: 'Fruit and milk on the side', c: C.blueD, detail: 'A small piece of fruit and a small glass of low-fat milk or a yogurt.', svg: circ(610, 120, 44, '#e6b48a') + shine(596, 104, 12) + glass(640, 330, 70, 120, '#f3f1ec', .8) + M(640, 380, 'Milk', C.blueD, 18) }
    ], { hint: 'A 9-inch plate. A simple start before carb counting.' }),

  'l9-b23': fig('How cancer develops', '0 0 840 360',
    arrow(170, 180, 230, 180, C.light, { w: 4 }) + arrow(370, 180, 430, 180, C.light, { w: 4 }) + arrow(570, 180, 630, 180, C.light, { w: 4 }),
    [
      { label: 'Initiation', c: C.rose, detail: 'A carcinogen (free radicals, a toxin, a virus, radiation) damages a cell\'s DNA. Healthy people can often repair it.', svg: circ(100, 180, 50, '#f3d9cb') + circ(100, 180, 18, '#ad6459') + M(100, 280, 'DNA damaged', C.rose, 18) },
      { label: 'Promotion', c: C.goldD, detail: 'Damaged cells divide over a long lag, often 10 to 30 years. Diet can speed it up (alcohol, red meat) or slow it (vegetables, fibre).', svg: [[280, 160], [320, 160], [300, 200]].map(([x, y]) => circ(x, y, 24, '#ebd08c')).join('') + M(300, 280, '10–30 years', C.goldD, 18) },
      { label: 'Progression', c: C.plumD, detail: 'Cancer cells grow out of control into a tumour.', svg: [[470, 150], [510, 150], [490, 185], [460, 200], [520, 200], [490, 220]].map(([x, y]) => circ(x, y, 22, '#b49ac0')).join('') + M(490, 280, 'Out of control', C.plumD, 18) },
      { label: 'Invasion and spread', c: C.blueD, detail: 'Cancer spreads to other tissues and organs (metastasis). Treatment may bring remission.', svg: circ(700, 180, 30, '#9c8aa2') + circ(760, 130, 14, '#9c8aa2') + circ(770, 230, 12, '#9c8aa2') + M(720, 280, 'Spreads', C.blueD, 18) }
    ], { hint: 'Most cancers start in epithelial tissue, which lines the skin and organs.' }),

  // ---------- Lesson 10 ----------
  'l10-b2': fig('Life expectancy and life span', '0 0 820 380',
    line('M80 320 L760 320', C.muted, 2),
    [
      { label: '1900: 47 years', c: C.muted, detail: 'Average life expectancy at birth in 1900.', svg: bar(120, 320, 110, 47 * 2.2, '#d7dde0', '1900') + M(175, 200, '47', C.ink, 22) },
      { label: 'Today: 78.6 years', c: C.deep, detail: 'US life expectancy at birth now. At 65, about 19 more years are expected.', svg: bar(320, 320, 110, 78.6 * 2.2, '#a3b795', 'Today') + M(375, 130, '78.6', C.deep, 22) },
      { label: 'Life span: 110–120', c: C.goldD, detail: 'The maximum human life span has stayed at about 110 to 120 years. The longest recorded life was 122.', svg: bar(540, 320, 110, 115 * 2.2, '#ebd08c', 'Life span') + M(595, 50, '110–120', C.goldD, 22) }
    ], { hint: 'Average lives get longer; the maximum doesn\'t.' }),

  'l10-b3': fig('Telomeres shorten with each division', '0 20 820 340',
    arrow(160, 200, 230, 200, C.light, { w: 4 }) + arrow(340, 200, 410, 200, C.light, { w: 4 }) + arrow(520, 200, 590, 200, C.light, { w: 4 }),
    [
      { label: 'Telomeres', c: C.goldD, detail: 'Caps on the ends of chromosomes, like the plastic tips on shoelaces.', svg: chromo(100, 220, 44) + M(100, 330, 'Long caps', C.goldD) },
      { label: 'Shorter each division', c: C.plumD, detail: 'They get shorter every time a cell divides.', svg: chromo(285, 200, 28) + chromo(465, 186, 16) + M(375, 330, 'Shorter each time', C.plumD) },
      { label: 'Hayflick limit', c: C.rose, detail: 'Human cells divide only about 40–60 times, then stop. This is a programmed aging theory.', svg: chromo(650, 176, 4) + line('M700 120 L760 280 M760 120 L700 280', C.rose, 5) + M(650, 330, '40–60 divisions', C.rose) },
      { label: 'Wear and tear', c: C.blueD, detail: 'Other theories blame damage that builds up: free radicals, cross-linked proteins, a fast rate of living.', svg: M(410, 52, 'Also: free radicals, cross-linking', C.blueD) }
    ]),

  'l10-b5': fig('Body makeup at 20 and at 70', '0 0 820 420',
    '',
    [
      { label: 'Water 61% → 53%', c: C.blueD, detail: 'Less water means a smaller safety margin against dehydration.', svg: rect(160, 60, 160, 183, 0, '#a3bcc8') + rect(500, 60, 160, 159, 0, '#a3bcc8') + M(240, 156, 'Water 61%', '#1f3a46', 20) + M(580, 144, 'Water 53%', '#1f3a46', 20) },
      { label: 'Protein 19% → 12%', c: C.deep, detail: 'Muscle and cell solids shrink: sarcopenia.', svg: rect(160, 243, 160, 57, 0, '#a3b795') + rect(500, 219, 160, 36, 0, '#a3b795') + M(240, 278, 'Protein 19%', '#2f3d2d', 18) + M(580, 243, '12%', '#2f3d2d', 18) },
      { label: 'Mineral 6% → 5%', c: C.muted, detail: 'Bone mineral falls slightly.', svg: rect(160, 300, 160, 18, 0, '#d7cdb8') + rect(500, 255, 160, 15, 0, '#d7cdb8') },
      { label: 'Fat 14% → 30%', c: C.goldD, detail: 'Fat more than doubles, mostly around the belly, even if weight stays the same.', svg: rect(160, 318, 160, 42, 0, '#ebd08c') + rect(500, 270, 160, 90, 0, '#ebd08c') + M(240, 346, 'Fat 14%', '#5f4a1a', 18) + M(580, 322, 'Fat 30%', '#5f4a1a', 20) },
      { label: 'Ages', c: C.ink, detail: 'Left: age 20 to 25. Right: age 70 to 75.', svg: M(240, 395, 'Age 20–25', C.ink, 20) + M(580, 395, 'Age 70–75', C.ink, 20) }
    ], { hint: 'Tap each layer to compare.' }),

  'l10-b6': fig('Changes that affect eating', '0 0 820 440',
    circ(260, 220, 150, '#f6ece2') + line('M200 196 q14 -10 28 0 M292 196 q14 -10 28 0', '#8a958c', 4),
    [
      { label: 'Smell fades', c: C.plumD, detail: 'About 75% of people over 80 have some loss of smell, so food is less enjoyable and spoiled food is harder to notice.', svg: line('M260 210 C254 232 250 242 256 248 C262 252 268 250 270 246', '#d9a08f', 4) + L(440, 120, 'Smell fades', C.plumD) + line('M432 114 L276 232', C.plumD, 2) },
      { label: 'Less saliva', c: C.blueD, detail: 'Saliva is thinner in amount and thicker in texture, so the mouth is sore with hot, cold or rough foods.', svg: sh('M218 286 C230 318 290 318 302 286 Z', '#d98f80') + L(440, 220, 'Less saliva', C.blueD) + line('M432 214 L304 292', C.blueD, 2) },
      { label: 'Teeth', c: C.goldD, detail: 'About 19% of people 65+ have no natural teeth. Dentures give about 20% of natural chewing power.', svg: rect(232, 282, 56, 10, 4, '#fbf7ef') + L(440, 300, 'Tooth loss', C.goldD) + line('M432 294 L292 288', C.goldD, 2) },
      { label: 'Weaker appetite and thirst', c: C.rose, detail: 'Older adults don\'t correct over- or under-eating well, and feel less thirsty when low on fluid.', svg: circ(260, 110, 26, '#e7a9a0') + L(440, 390, 'Weaker hunger, thirst', C.rose) + line('M432 384 L280 120', C.rose, 2) }
    ], { hint: 'Tap each change.' }),

  'l10-b8': fig('Energy down, nutrient needs steady', '0 0 820 360',
    line('M80 300 L760 300', C.muted, 2),
    [
      { label: 'Energy needs fall', c: C.goldD, detail: 'Less activity and a slower metabolism cut energy needs about 7–10 Calories a year, or 70–100 a day each decade.', svg: bar(120, 300, 100, 200, '#ebd08c', 'Age 50') + bar(260, 300, 100, 170, '#ebd08c', 'Age 70') + M(240, 350, 'Calories: −70 to 100 a decade', C.goldD, 18) },
      { label: 'Nutrient needs stay or rise', c: C.deep, detail: 'Vitamin and mineral needs stay the same or rise, and are hard to meet below 1,600 Calories a day.', svg: bar(480, 300, 100, 180, '#a3b795', 'Age 50') + bar(620, 300, 100, 190, '#a3b795', 'Age 70') + M(600, 350, 'Nutrients: same or more', C.deep, 18) },
      { label: 'Nutrient density', c: C.blueD, detail: 'Fewer Calories with the same nutrient needs means every food choice has to count.', svg: M(420, 40, 'Choose nutrient-dense foods', C.blueD, 20) }
    ]),

  'l10-b9': fig('Vitamin D and latitude', '0 0 840 420',
    rect(80, 40, 680, 340, 24, '#e3edf1') + [52, 42, 34, 18].map(l => line(`M80 ${380 - (l - 10) * 7.6} L760 ${380 - (l - 10) * 7.6}`, '#ffffff', 3)).join(''),
    [
      { label: 'Edmonton 52°N', c: C.blueD, detail: 'No vitamin D is made from sunlight from mid-October to mid-April.', svg: circ(260, 380 - 42 * 7.6, 12, '#3b5562') + L(285, 380 - 42 * 7.6 + 8, 'Edmonton 52°N: Oct–Apr', C.blueD, 'start', 18) },
      { label: 'Boston, Chicago 42°N', c: C.plumD, detail: 'Above about 42°N, the winter sun is too weak to make vitamin D from November to February. That covers most of Canada.', svg: circ(520, 380 - 32 * 7.6, 12, '#7a6681') + L(500, 380 - 32 * 7.6 - 20, '42°N: Nov–Feb', C.plumD, 'end', 18) },
      { label: 'Los Angeles 34°N', c: C.goldD, detail: 'Skin can still make vitamin D even in January.', svg: circ(200, 380 - 24 * 7.6, 12, '#a68a4c') + L(225, 380 - 24 * 7.6 + 8, 'Los Angeles 34°N: all year', C.goldD, 'start', 18) },
      { label: 'Older skin', c: C.rose, detail: 'Aged skin makes about four times less vitamin D, so 800–1,000 IU a day is often needed to reach 30 ng/mL (75 nmol/L).', svg: M(420, 405, 'Older skin makes about 4× less', C.rose, 20) }
    ], { hint: 'The farther north, the longer the vitamin D "winter".' }),

  'l10-b13': fig('Two kinds of stroke', '0 0 820 360',
    '',
    [
      { label: 'Ischemic (about 85%)', c: C.blueD, detail: 'A clot (thrombus) or a piece of clot from elsewhere (embolism) blocks a vessel, so part of the brain gets no oxygen.', svg: rect(60, 140, 300, 60, 30, '#e7a9a0') + rect(60, 152, 300, 36, 18, '#c8524a') + circ(220, 170, 22, '#7a3a33') + M(210, 260, 'Clot blocks the vessel', C.blueD, 20) },
      { label: 'Hemorrhagic', c: C.rose, detail: 'A weak vessel bursts, for example an aneurysm (a ballooned vessel wall). Leaking blood presses on brain tissue.', svg: rect(460, 140, 300, 60, 30, '#e7a9a0') + rect(460, 152, 300, 36, 18, '#c8524a') + circ(610, 140, 34, '#e7a9a0') + [[600, 96], [640, 104], [580, 108]].map(([x, y]) => circ(x, y, 8, '#c8524a')).join('') + M(610, 260, 'Vessel bursts', C.rose, 20) },
      { label: 'TIA warning', c: C.goldD, detail: 'A transient ischemic attack is a brief shortage of blood to the brain: sudden confusion, trouble speaking or walking, dizziness. It often comes before a stroke.', svg: M(410, 330, 'A TIA is a warning sign', C.goldD, 20) }
    ], { keep: true }),

  'l10-b15': fig('How the body keeps blood calcium steady', '0 0 840 420',
    circ(420, 210, 80, '#f3d9cb') + M(420, 204, 'Blood', C.ink, 22) + M(420, 232, 'calcium', C.ink, 22),
    [
      { label: 'PTH rises', c: C.rose, detail: 'When blood calcium falls (or vitamin D is low or phosphate high), parathyroid hormone rises.', svg: box(420, 50, 260, 56, '#f4ddd6', 'Low calcium → PTH ↑', '#8a3f33', 20) },
      { label: 'Gut absorbs more', c: C.goldD, detail: 'PTH, with vitamin D, raises calcium absorption from food.', svg: arrow(170, 210, 330, 210, '#a68a4c', { w: 5 }) + box(120, 210, 160, 56, '#f5ecd6', 'Gut', '#7a5f22', 20) },
      { label: 'Kidneys keep more', c: C.blueD, detail: 'Less calcium is lost in urine.', svg: arrow(670, 210, 510, 210, '#3b5562', { w: 5 }) + box(720, 210, 160, 56, '#e3edf1', 'Kidneys', C.blueD, 20) },
      { label: 'Bone releases calcium', c: C.plumD, detail: 'Calcium is pulled from bone, the body\'s reservoir (99% of calcium). Over time this thins bone. Calcitonin slows the release.', svg: arrow(420, 370, 420, 300, '#7a6681', { w: 5 }) + box(420, 390, 200, 50, '#ede5f0', 'Bone', C.plumD, 20) }
    ], { hint: 'Blood calcium comes first, for nerves and muscles.' }),

  'l10-b16': fig('How B12 is absorbed', '0 0 840 380',
    line('M80 190 C200 120 300 260 420 190 C540 120 640 260 760 190', C.light, 30),
    [
      { label: 'Stomach: acid and pepsin', c: C.rose, detail: 'Stomach acid and pepsin free B12 from food protein. Atrophic gastritis and acid-blocking medicines interfere here.', svg: circ(130, 160, 40, '#efbfae') + M(130, 260, 'Acid + pepsin', C.rose, 18) },
      { label: 'Carrier protein', c: C.goldD, detail: 'Free B12 binds to a carrier protein (from the salivary glands).', svg: circ(320, 210, 22, '#ebd08c') + circ(344, 210, 14, '#c86d56') + M(330, 290, 'Carrier', C.goldD, 18) },
      { label: 'Intrinsic factor', c: C.blueD, detail: 'In the small intestine, B12 moves onto intrinsic factor, made by the stomach.', svg: circ(520, 160, 22, '#a3bcc8') + circ(544, 160, 14, '#c86d56') + M(530, 260, 'Intrinsic factor', C.blueD, 18) },
      { label: 'Absorbed', c: C.deep, detail: 'The B12-intrinsic factor pair binds the intestinal lining and is absorbed into the blood.', svg: arrow(700, 190, 760, 80, '#4b5d49', { w: 5 }) + M(720, 60, 'Into the blood', C.deep, 18) }
    ], { hint: 'Synthetic B12 (fortified foods, supplements) skips the first step.' }),

  'l10-b19': fig('Unplanned weight loss', '0 0 820 340',
    '',
    [
      { label: 'Percent of usual weight', c: C.rose, detail: 'Current weight ÷ usual weight × 100. 100 lb ÷ 120 lb = 83%. Losing 5% or more in 3–6 months is a red flag.', svg: box(410, 80, 560, 70, '#f4ddd6', '100 ÷ 120 × 100 = 83%', '#8a3f33', 26) },
      { label: 'Energy 30–35 Cal/kg', c: C.goldD, detail: 'About 30–35 Calories per kg a day.', svg: box(160, 240, 260, 70, '#f5ecd6', '30–35 Cal/kg', '#7a5f22', 22) },
      { label: 'Protein 1.0–1.5 g/kg', c: C.deep, detail: '1.0–1.5 g per kg, or 1.5–2.0 g/kg if severely depleted, spread through the day.', svg: box(420, 240, 240, 70, '#e4ecdf', 'Protein 1.0–1.5 g/kg', C.deep, 20) },
      { label: 'Fluid 1 mL/Cal', c: C.blueD, detail: '1 mL of fluid per Calorie; rehydrate slowly.', svg: box(670, 240, 220, 70, '#e3edf1', '1 mL per Calorie', C.blueD, 20) }
    ]),

  'l10-b20': fig('Signs of dehydration in older adults', '0 0 820 420',
    circ(260, 210, 140, '#f6ece2') + line('M200 186 q14 -10 28 0 M292 186 q14 -10 28 0', '#8a958c', 4),
    [
      { label: 'Confusion, speech', c: C.plumD, detail: 'Confusion and speech difficulty.', svg: Array.from({ length: 3 }, (_, i) => circ(200 + i * 50, 60, 10, '#b49ac0')).join('') + L(500, 70, 'Confusion, speech trouble', C.plumD) + line('M490 64 L310 70', C.plumD, 2) },
      { label: 'Sunken eyes', c: C.blueD, detail: 'Eyes look sunken in their sockets.', svg: ell(214, 194, 26, 16, '#c9b9c4', 'opacity:.6') + ell(306, 194, 26, 16, '#c9b9c4', 'opacity:.6') + L(500, 170, 'Sunken eyes', C.blueD) + line('M490 164 L336 192', C.blueD, 2) },
      { label: 'Dry, furrowed tongue', c: C.rose, detail: 'A dry tongue with lengthwise furrows, and dry mucous membranes in the nose and mouth.', svg: sh('M226 262 C230 300 290 300 294 262 Z', '#d98f80') + line('M260 268 L260 290', '#b9675a', 3) + L(500, 280, 'Dry, furrowed tongue', C.rose) + line('M490 274 L300 276', C.rose, 2) },
      { label: 'Upper-body weakness', c: C.goldD, detail: 'Weakness in the arms and upper body.', svg: L(500, 370, 'Upper-body weakness', C.goldD) },
      { label: 'Fluid target', c: C.deep, detail: '1 mL per Calorie, at least 1,500 mL (about 6 cups). Rehydrate a quarter to a third of the deficit each day.', svg: Array.from({ length: 6 }, (_, i) => rect(40 + i * 40, 380, 28, 34, 6, '#cfe0e8')).join('') }
    ], { hint: 'Thirst is a poor guide in older adults.' })
};
