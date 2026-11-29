# Builds l10.json: Lesson 10, Nutrition and Older Adults (Chapters 18 and 19 of Nutrition Through the Life Cycle).
# Quiz questions are kept from the existing file (checked answers, no official key).
import json, os
H = os.path.dirname(os.path.abspath(__file__))
old = json.load(open(os.path.join(H, 'l10.json')))

def ch(label, ok, fb): return {'label': label, 'correct': ok, 'feedback': fb}
def V(title, kind, items): return {'title': title, 'kind': kind, 'items': [{'label': a, 'detail': b} for a, b in items]}

steps = [
 dict(id='l10-b1', title='What counts as old',
  highYield='Aging is not a disease, and everyone ages differently. How well someone can do the things they need to do (functional status) says more about health than age does.',
  teach=[
   'Aging is a natural, very individual process shaped by genes, lifestyle and disease. Healthy aging includes ongoing personal, social, cognitive and spiritual growth. Old age can be defined by years, by biology, by psychology or by social role. The DRIs use 70+ as an age group, the WHO uses 60, the US Older Americans Act Nutrition Program starts at 60, and Medicare starts at 65. In one survey, adults under 30 said old age starts at 60, while people over 65 said 75.',
   'Functional status, the ability to do daily tasks like phoning, grocery shopping, cooking and eating, is a better guide than age. Better questions than "How old are you?" are "Can you shop for food?" and "Can you see or smell well enough to tell if food has spoiled?" Older adults most want to stay independent in their own homes, and 72% of those 75 and over rate their health as good or better.',
   'Older adults need fewer Calories but the same or more nutrients, so food choices need to be nutrient-dense. The CDC estimates longevity depends 19% on genetics, 10% on access to health care, 20% on environment and 51% on lifestyle. In a study of over 3,000 older adults, a "Healthy Foods" pattern (fruit, vegetables, whole grains, poultry, fish, low-fat dairy; less meat, fried food, sweets and added fat) meant lower death rates and more healthy years. Good habits lead to compression of morbidity: a shorter period of illness at the end of life.'],
  visual=V('What longevity depends on (CDC)', 'layers', [
   ('Lifestyle 51%', 'After not smoking, diet and exercise matter most.'),
   ('Environment 20%', 'Pollution and surroundings.'),
   ('Genetics 19%', 'Genes account for less than a fifth.'),
   ('Health care 10%', 'Access to good care.')]),
  keyPoints=['Functional status beats chronological age.', 'Fewer Calories, same or more nutrients.', 'Compression of morbidity: a shorter time spent ill.'],
  act={'type': 'choice', 'prompt': 'Which best predicts an older adult\'s health and nutrition needs?', 'options': [
   ch('Chronological age', False, 'Two 80-year-olds can be very different.'),
   ch('Functional status', True, 'Yes. Can they shop, cook and eat on their own?'),
   ch('Retirement status', False, 'Retirement says little about health.')]}),

 dict(id='l10-b2', title='An aging population',
  highYield='Life expectancy (how long people live on average) keeps rising, but the human life span (the maximum) stays at about 110 to 120 years.',
  teach=[
   'US life expectancy at birth is 78.6 years, up from 47 in 1900. At 65, a person can expect about 19 more years. Gains came from vaccines, treating infections, fewer infant deaths, clean water, safe food, and fewer deaths from chronic disease. Women live longer than men, and the gap between Black and White Americans narrowed from 6.6 to 3.5 years between 1975 and 2015.',
   'Baby boomers (born 1946 to 1964) started turning 65 in 2011. About 15% of North Americans are 65 or older, heading to 19% by 2030, and people 85 and over are the fastest-growing group. This worldwide shift, from high birth and death rates to low ones, is called the demographic transition. A centenarian is 100 or older and a supercentenarian is 110 or older. The longest recorded life was Jeanne Calment of France, at 122.',
   'Healthy People 2020 goals for older adults included fewer functional limitations, more use of preventive services, fewer hospital stays for pressure ulcers and fewer emergency visits for falls. The biggest food change for older adults would be eating more vegetables and whole grains.'],
  keyPoints=['Life expectancy: 78.6 years; life span: 110–120 years.', '85+ is the fastest-growing group.', 'Demographic transition: from high to low birth and death rates.'],
  act={'type': 'choice', 'prompt': 'What is the projected human life span?', 'options': [
   ch('About 78.6 years', False, 'That is life expectancy at birth.'),
   ch('110–120 years', True, 'Yes. The maximum hasn\'t changed even as average lives get longer.'),
   ch('Over 150 years', False, 'No one has come close.')]}),

 dict(id='l10-b3', title='Theories of aging',
  highYield='Programmed theories say aging is built in: cells divide a set number of times (Hayflick) and telomeres shorten until cells can\'t divide (molecular clock). Wear-and-tear theories blame damage that builds up: free radicals, cross-linked proteins and a fast rate of living.',
  teach=[
   'No single theory explains aging. Genes account for up to a third of longevity, and the environment changes how genes are expressed. Nutritional genomics studies how genes and diet interact.',
   'Programmed aging: Hayflick found human cells divide only about 40 to 60 times before they stop (replicative senescence), which puts the human life span at 110 to 120 years. Blood, liver, kidney and skin cells regenerate, but brain and spinal cord cells don\'t. The molecular clock theory says telomeres, the protective caps on the ends of chromosomes, get shorter with every division until the chromosome can no longer copy itself.',
   'Wear and tear: errors and harmful by-products build up until cells are poisoned (cytotoxicity). Glucose sticking to proteins forms advanced glycation end-products (AGEs), and cross-links stiffen collagen in tendons, blood vessels and kidneys. The free-radical (oxidative stress) theory says unstable oxygen molecules damage cell membranes and immune cells. Smoking, ozone, sunlight and pollution add to the load. Antioxidant enzymes and dietary antioxidants (selenium, vitamins C and E, beta-carotene, lycopene, flavonoids, lutein) neutralize them. The rate-of-living theory says a faster metabolism means faster aging.'],
  keyPoints=['Hayflick: 40–60 cell divisions.', 'Telomeres: chromosome caps that shorten with each division.', 'Free radicals: unstable oxygen that damages cells; antioxidants neutralize them.'],
  mnemonic={'cue': 'Shoelace tips', 'explanation': 'Telomeres are like the plastic tips on shoelaces: as they wear away, the lace (chromosome) starts to fray.'},
  act={'type': 'sort', 'prompt': 'Sort each idea by type of theory.', 'categories': ['Programmed aging', 'Wear and tear'], 'items': [
   {'label': 'Cells divide only 40–60 times', 'category': 0, 'feedback': 'Hayflick\'s limited replication theory.'},
   {'label': 'Telomeres shorten with each division', 'category': 0, 'feedback': 'The molecular clock theory.'},
   {'label': 'Free radicals damage cell membranes', 'category': 1, 'feedback': 'Oxidative stress theory.'},
   {'label': 'Glucose cross-links proteins and stiffens collagen', 'category': 1, 'feedback': 'Damage that builds up over time.'},
   {'label': 'Living faster means aging faster', 'category': 1, 'feedback': 'The rate-of-living theory.'}]}),

 dict(id='l10-b4', title='Calorie restriction and long life',
  highYield='Calorie restriction means 25 to 30% fewer Calories while still meeting protein, vitamin and mineral needs. It lengthens life in many animals; in people the evidence is limited but intriguing.',
  teach=[
   'Mice, rats, flies and other animals on Calorie-restricted diets that still meet nutrient needs live longer with fewer age-related diseases, even when restriction starts in midlife. In rhesus monkeys, a Wisconsin study (70% of usual intake) found the control monkeys were three times as likely to die over 20 years, and the restricted monkeys kept more muscle and brain tissue. A National Institute on Aging study found no difference, possibly because its control monkeys were already lean.',
   'In people, small studies hint at benefits. Lean adults eating about 1,800 Calories for years had lower thyroid hormone (T3), a slower metabolism and less oxidative stress. Older Okinawans ate a nutrient-dense diet about 11% below their energy needs into midlife and had low disease rates and exceptional longevity. Many body measures work best in a middle range: famine causes malnutrition, and severe obesity shortens life.'],
  keyPoints=['CR = 25–30% fewer Calories, all nutrients met.', 'Okinawans ate about 11% below needs.', 'Too little and too much both shorten life.'],
  act={'type': 'choice', 'prompt': 'What is essential for calorie restriction as studied in aging research?', 'options': [
   ch('Cutting all fat from the diet', False, 'It is about total energy, not one nutrient.'),
   ch('Fewer Calories while still meeting protein, vitamin and mineral needs', True, 'Yes. Without enough nutrients, it becomes malnutrition.'),
   ch('Fasting every other day', False, 'That is a different approach.')]}),

 dict(id='l10-b5', title='Body composition and sarcopenia',
  highYield='From 30 to 70, lean body mass (muscle, bone and water) drops 2 to 3% per decade even if weight stays the same, adding up to as much as 15% muscle loss (sarcopenia). Fat doubles, mostly around the belly. Strength training is the only way to keep and build muscle.',
  teach=[
   'Shifts in the musculoskeletal system have the biggest effect on nutrition and resilience (the ability to bounce back from stress, illness or injury). Lean body mass falls 2 to 3% per decade from 30 to 70. Compared with someone aged 20 to 25, someone aged 70 to 75 has 12% protein instead of 19%, 53% water instead of 61%, and 30% fat instead of 14%. Weight may not change because fat replaces muscle, until the old swimsuit doesn\'t fit. Some fat is useful: it is an energy reserve during illness, keeps you warm and cushions falls. After 70, weight and fat start to fall.',
   'Weight and BMI peak between 50 and 59. In the Fels study, men gained 0.7 lb a year and women 1.2 lb, while losing muscle and gaining fat; active people gained muscle and lost fat. In the HERITAGE study, strength training worked just as well in older adults as in younger ones. Weight-bearing and resistance exercise build muscle and bone, and muscle holds more water than fat. "Use it or lose it."'],
  keyPoints=['Lean mass down 2–3% per decade from 30 to 70.', 'Sarcopenia: age-related loss of muscle mass and function.', 'Training response doesn\'t depend on age.'],
  act={'type': 'number', 'prompt': 'Body fat goes from 14% at age 20–25 to 30% at age 70–75. By how many percentage points does it rise?', 'answer': 16, 'tolerance': 0, 'unit': 'percentage points', 'explanation': '30 − 14 = 16 points, more than double, while protein (muscle) drops from 19% to 12%.'}),

 dict(id='l10-b6', title='Senses, mouth, appetite and thirst',
  highYield='Smell fades after 60 (about 75% of people over 80 have some loss), saliva thickens, and appetite and thirst signals weaken. Older people don\'t correct over- or under-eating as well, and they feel less thirsty when they are low on fluid.',
  teach=[
   'Body systems change with age: blood vessels stiffen; estrogen, testosterone, growth hormone and thyroid hormone drop; glucose tolerance falls; skin makes less vitamin D; saliva, stomach acid and digestive enzymes decrease; food moves more slowly; lean mass and resting metabolism fall; there are fewer nephrons in the kidneys; and appetite and thirst regulation is blunted. Some changes, like rising blood pressure, are usual but not normal.',
   'Taste and smell are strong until about 60. Then smell declines: about 75% of people over 80 have some loss, compared with 6% in their fifties, and women keep their sense of smell better than men. Colds, stroke, medicines and smoking also dull smell. Taste buds don\'t change much, but illness, medicines and dentures covering the palate affect taste. Less smell means less enjoyment and trouble noticing spoiled or burnt food. About 19% of people 65 and over have no natural teeth. Sticky foods and frequent sugary drinks feed tooth decay, and low vitamin C and zinc add to gum disease. Thick, scant saliva makes the mouth sore with hot, cold or rough foods; frequent sips of water and artificial saliva help.',
   'When young and older men were overfed or underfed for three weeks and then allowed to eat freely, the young men went back to their usual intake, but the older men kept overeating or undereating. After 24 hours without fluid, older men didn\'t feel thirstier or notice a dry mouth, drank less, and didn\'t fully rehydrate. Their kidneys also hold on to water less well. Water-loss dehydration affects about 20 to 30% of older adults.'],
  keyPoints=['Saliva decreases and thickens with age.', 'Appetite regulation is blunted: intake has to be more deliberate.', 'Thirst is less reliable, so drink by habit, not by feel.'],
  act={'type': 'choice', 'prompt': 'Which is NOT an age-related change that affects nutrition?', 'options': [
   ch('Less stomach acid', False, 'This is a real change. It affects B12 absorption.'),
   ch('More saliva', True, 'Right. Saliva decreases and becomes thicker with age.'),
   ch('A blunted thirst response', False, 'This is a real change.')]}),

 dict(id='l10-b7', title='Screening for nutrition risk',
  highYield='The DETERMINE checklist (Nutrition Screening Initiative) lists 10 warning signs. The MNA flags risk with 6 questions (BMI 23+ is least risk), and MUST uses BMI, unplanned weight loss and acute illness (BMI 20 or under flags malnutrition).',
  teach=[
   'Screening catches risk before illness. DETERMINE stands for Disease, Eating poorly, Tooth loss or mouth pain, Economic hardship, Reduced social contact, Multiple medicines, Involuntary weight loss or gain, Needs help with self-care, and Elder years above 80. Its score only weakly predicts outcomes, but it alerts older adults and caregivers, and it is required for the federally funded home-delivered meal program. The Mini Nutritional Assessment (MNA) short form has 6 items and needs no blood work. The Malnutrition Universal Screening Tool (MUST) has five steps: BMI, a weight-loss score, an acute disease score (no food for over 5 days scores 2), a total, and a care plan. It is most used in the UK and suits frail older adults.',
   'Other risk factors include hunger and poverty, disability, social isolation, depression, dementia, poor teeth, minority status and advanced age. Older Black adults are nearly twice as likely as White adults to have low incomes and food insecurity. A 71-year-old woman living alone at the poverty line would spend 24% of her income on food, compared with an average of 13%. Polypharmacy is common: 91% of people 65 and over take at least one prescription drug and 42% take five or more. Men who live alone eat less protein, calcium, zinc, fibre and vitamins than men who live with others, and shared meals last longer and supply more Calories.'],
  keyPoints=['DETERMINE: 10 warning signs, required for home-delivered meals.', 'MNA: BMI 23+ is least risk. MUST: BMI 20 or under flags risk.', '42% of older adults take 5 or more prescriptions.'],
  mnemonic={'cue': 'DETERMINE', 'explanation': 'Disease, Eating poorly, Tooth loss, Economic hardship, Reduced social contact, Multiple medicines, Involuntary weight change, Needs help, Elder years 80+.'},
  act={'type': 'sort', 'prompt': 'Match each feature with the screening tool.', 'categories': ['DETERMINE (NSI)', 'MNA', 'MUST'], 'items': [
   {'label': 'Required for home-delivered meal programs', 'category': 0, 'feedback': 'The NSI checklist.'},
   {'label': 'Six questions; BMI 23+ is least risk', 'category': 1, 'feedback': 'The Mini Nutritional Assessment short form.'},
   {'label': 'Scores BMI, weight loss and acute illness; most used in the UK', 'category': 2, 'feedback': 'The Malnutrition Universal Screening Tool.'}]}),

 dict(id='l10-b8', title='Energy, protein, fibre and fluid',
  highYield='Energy needs fall about 7 to 10 Calories a year (70 to 100 per decade). Vitamin and mineral needs are hard to meet below 1,600 Calories. Protein of 1.0 to 1.5 g/kg, spread across meals, may help prevent sarcopenia.',
  teach=[
   'The EER for an active man starts at 3,067 Calories at age 19 and drops 10 Calories for every year after; for women it starts at 2,403 and drops 7 a year. Real needs vary widely: measured BMR in healthy older adults ranged from about 1,000 to 2,060 Calories. Women 70 and over eat the least and are most at risk of malnutrition, even though 43% of adults 60+ have obesity. Below about 1,600 Calories, it is hard to meet vitamin and mineral needs, so active older adults have an advantage.',
   'Carbohydrate stays at 45 to 65% of Calories; on 1,900 Calories that is about 215 to 310 g. Fibre should be 14 g per 1,000 Calories, and older adults fall short; increase it slowly so gut bacteria adjust. Most older adults meet the protein RDA (0.8 g/kg), but those living alone, poor, with obesity or with limited function may not. Some studies suggest 1.0 to 1.5 g/kg. Protein works best with enough Calories, resistance exercise, high-quality sources (meat, milk, eggs) and spread evenly through the day, not tea and toast for breakfast. Losing muscle from inactivity raises protein needs. Fat stays at 20 to 35%; there is no longer a cholesterol limit, and eggs are a good food.',
   'Body water shrinks with age, so there is less margin for error. Aim for 1 mL of fluid per Calorie, at least 1,500 mL (2,000 Calories = 2 L, about 8 cups), or six or more glasses a day. Soups, stews, puddings, fruit and vegetables count. Milk, juice, shakes and low-salt soups add nutrients too.'],
  keyPoints=['EER: −10 Cal/year (men), −7 (women) after 19.', 'Below 1,600 Calories, nutrients are hard to meet.', 'Fluid: 1 mL per Calorie, at least 1,500 mL.'],
  act={'type': 'number', 'prompt': 'An active woman is 85. Using 2,403 Calories minus 7 for every year over 19, what is her EER?', 'answer': 1941, 'tolerance': 0, 'unit': 'Calories', 'explanation': '85 − 19 = 66 years. 66 × 7 = 462. 2,403 − 462 = 1,941 Calories.'}),

 dict(id='l10-b9', title='Vitamins of concern',
  highYield='Vitamin D: aged skin makes four times less, so older adults have the highest needs. B12: up to 30% have atrophic gastritis and can\'t free B12 from food, so synthetic B12 from fortified foods or supplements works better.',
  teach=[
   'Vitamin A: intakes are now below the RDA, but the body clears vitamin A more slowly with age, so stores rise and toxicity is a risk (upper limit 3,000 mcg), for example with fish liver oil on top of a multivitamin. Beta-carotene from food just tints skin orange, but beta-carotene supplements raised lung cancer risk in smokers.',
   'Vitamin D: aged skin makes about four times less, some medicines interfere, and many older people get little sun. Above about 42°N (Boston, Chicago, and most of Canada) the winter sun is too weak to make vitamin D from November to February; in Edmonton (52°N) from mid-October to mid-April. Older adults have the highest vitamin D recommendation of any age group; 800 to 1,000 IU is often needed to reach a blood level of 30 ng/mL (75 nmol/L). The upper limit is 4,000 IU. Too much causes high blood calcium, nausea, confusion and calcium deposits in soft tissue.',
   'Vitamin E intake is low; doses above about 400 IU may raise mortality and bleeding risk with aspirin, blood thinners and fish oil. Vitamin K helps clotting and bone; the key is a steady intake for people on warfarin. B12: blood levels fall with age, and up to 30% of older adults have atrophic gastritis, where too little stomach acid and pepsin means B12 can\'t be freed from food protein. Deficiency takes years, but its nerve damage (confusion, personality change, poor coordination) is permanent. B12 and folic acid are the two vitamins better absorbed in synthetic form. Folate is plentiful thanks to fortification, but high folic acid can hide the blood signs of B12 deficiency.'],
  visual=V('Vitamins to watch after 65', 'tiles', [
   ('Vitamin A', 'Stores build up with age. Avoid fish liver oil on top of a multivitamin.'),
   ('Vitamin D', 'Skin makes four times less. 800–1,000 IU is often needed.'),
   ('Vitamin E', 'Intake is low, but high-dose pills raise bleeding risk.'),
   ('Vitamin K', 'Keep intake steady on warfarin.'),
   ('Vitamin B12', 'Atrophic gastritis blocks absorption from food. Use fortified foods or supplements.'),
   ('Folate', 'Plenty from fortified grains; high doses can mask low B12.')]),
  keyPoints=['Above 42°N, no vitamin D from winter sun.', 'Atrophic gastritis is the most common cause of low B12.', 'B12 and folic acid absorb better in synthetic form.'],
  act={'type': 'choice', 'prompt': 'What is the most common reason older adults have low B12?', 'options': [
   ch('They don\'t eat enough animal foods', False, 'Total intake is usually above the RDA.'),
   ch('Atrophic gastritis: less stomach acid, so B12 can\'t be freed from food', True, 'Yes. Bacterial overgrowth and inflammation reduce acid and pepsin.'),
   ch('Too much folic acid destroys B12', False, 'Folic acid can hide the anemia but doesn\'t destroy B12.')]}),

 dict(id='l10-b10', title='Minerals and the food label',
  highYield='Calcium: 1,200 mg, but intakes average 800 to 900 mg and the upper limit (2,000 mg) is less than twice the RDA. Potassium helps offset sodium. On labels, older adults need more than 100% DV of calcium, vitamin D and vitamin C, and less than 100% of iron, vitamin A and zinc.',
  teach=[
   'Calcium recommendations dropped from 1,500 mg (1994) to an AI of 1,200 mg for adults 51+ (1997). Calcium absorption falls with age, and low intake is linked to colon cancer, overweight and high blood pressure. In the DASH trial, people with the highest calcium intake had the biggest drop in blood pressure. With so many fortified foods, too much is possible: kidney damage, calcium deposits, kidney stones, and less zinc, iron and magnesium absorbed. Iron needs drop after menopause to 8 mg, and older adults store it more readily; too much adds to oxidative stress. Magnesium (420 mg men, 320 mg women) is low in older diets; magnesium laxatives can cause overdose with diarrhea and dehydration.',
   'Sodium: few older adults reach the 1,200 mg AI. Even foods that don\'t taste salty add up: a bowl of cornflakes, 2 slices of bread, 2 oz deli roast beef and 3 cups of milk total 1,500 mg of sodium. Potassium (AI 4,700 mg) helps balance it, and drinks can supply nearly half: milk 365 mg and orange juice 445 mg per 8 oz.',
   'Daily Values on labels are based on 2,000 Calories and don\'t match older adults\' needs. The calcium DV is 1,000 mg, but the RDA at 71 is 1,200 mg, so a serving with 20% DV (200 mg) gives about 17% of an older adult\'s needs. The iron DV (18 mg) is more than twice an older adult\'s RDA (8 mg). Reading labels takes good eyesight, math and motivation.'],
  keyPoints=['Calcium UL (2,000 mg) is less than twice the RDA.', 'Older adults need >100% DV for calcium, D and C; <100% for iron, A and zinc.', 'Iron DV is more than double an older adult\'s needs.'],
  act={'type': 'number', 'prompt': 'A yogurt has 30% DV of calcium (DV = 1,000 mg). What percent of a 75-year-old\'s 1,200 mg RDA is that? Round to the nearest whole number.', 'answer': 25, 'tolerance': 0, 'unit': '%', 'explanation': '30% of 1,000 mg = 300 mg. 300 ÷ 1,200 × 100 = 25%.'}),

 dict(id='l10-b11', title='Supplements: when, who and what',
  highYield='Supplements help when diets fall short (poor appetite, absorption problems, restrictive eating), but they don\'t prevent disease in well-nourished older adults. Choose physiologic doses, check every source, and look for USP or NSF marks.',
  teach=[
   'Supplements are big business, but well-nourished older adults don\'t gain protection from them. An NIH panel found multivitamins may help prevent cancer only in poorly nourished people, don\'t prevent heart disease or cataracts, and may slow advanced macular degeneration only in high-risk people. Pill forms of vitamin A, E and beta-carotene turned out harmful where food forms were helpful. Supplements are worth considering with poor appetite (illness, lost taste or smell, depression), gut problems that block absorption, a poor diet due to loss of function, avoiding whole food groups, or tobacco, alcohol and drug use. About 48% of people 71+ take a multivitamin.',
   'Supplements aren\'t tested like drugs, and ads can make unproven claims. Four questions: Does it supply the missing nutrients? Does it have unwanted ones? Is the total dose safe with all supplements and fortified foods? Does it carry a USP or NSF mark for quality? Choose physiologic doses (not high-potency); older-adult formulas usually have no iron, less vitamin A, and more B12 and vitamin D. Older diets tend to lack choline, calcium, magnesium, potassium and vitamins A, D, E and K. Only about 7% of complementary medicine rests on sound evidence, and herbs like blue cohosh and chaparral can be toxic. Functional foods (calcium-fortified bread and juice, high-fibre cereals, yogurt with live cultures) can help, but "you can\'t overdose on food" doesn\'t apply to fortified foods.'],
  visual=V('Four questions before taking a supplement', 'flow', [
   ('Does it fill a gap?', 'Does it supply the nutrients that are actually missing?'),
   ('Anything unwanted?', 'Extra iron or vitamin A an older adult doesn\'t need?'),
   ('Is the total dose safe?', 'Add up all supplements and fortified foods against the upper limits.'),
   ('Is it tested?', 'Look for a USP or NSF mark for strength and purity.')]),
  keyPoints=['No disease prevention in well-nourished older adults.', 'Older-adult formulas: no iron, less A, more B12 and D.', 'Count fortified foods as supplements.'],
  act={'type': 'choice', 'prompt': 'How do physiologic-dose supplements for older adults usually differ from general ones?', 'options': [
   ch('More iron and more vitamin A', False, 'Older adults store both more easily.'),
   ch('No iron, less vitamin A, and more B12 and vitamin D', True, 'Yes. That matches older adults\' needs.'),
   ch('Mega-doses of every vitamin', False, 'Physiologic means close to normal needs, not high-potency.')]}),

 dict(id='l10-b12', title='Food safety, activity and community programs',
  highYield='Older adults are more vulnerable to foodborne illness. Exercise helps them as much as or more than younger people. Programs like home-delivered and congregate meals support independence.',
  teach=[
   'Foodborne illness is often mistaken for the flu. Symptoms can start 30 minutes to 3 weeks after eating. The main risky practices are holding food at the wrong temperature, poor hygiene, contaminated cutting boards and knives, and not cooking food long enough, and poor eyesight, smell or memory make these more likely. Wash hands and surfaces, keep raw and cooked foods apart, cook to safe temperatures, refrigerate within 2 hours, keep hot foods hot (60°C/140°F or higher) and cold foods cold (4°C/40°F or lower), and when in doubt, throw it out.',
   '"Exercise is a true fountain of youth." Older people benefit even more than younger ones, because strength training is the only way to keep and build muscle, and more muscle means more Calories and nutrients can be eaten. A screening checklist flags chest pain, recent heart attack, very high blood pressure, shortness of breath, unexplained weight loss, leg pain when walking, frequent falls and diabetes. Older adults follow the adult guidelines (150 minutes moderate aerobic activity, strength 2+ days a week) as able, add balance work if at risk of falling, drink water during exercise and get enough protein. Even nursing home residents benefit.',
   'Community programs include SNAP and, through the Older Americans Act, congregate meals (anyone 60+) and home-delivered meals (for people who are homebound). They provide at least a third of daily needs, use a dietitian, follow the Dietary Guidelines, ask for a donation instead of a fee, and help people "age in place", growing old in the community they choose. Store-to-Door, a volunteer grocery delivery service, started when one retired doctor asked older neighbours what they needed. Dan Buettner\'s Blue Zones (Okinawa, Sardinia, Costa Rica, Loma Linda) share habits like daily movement, stopping at 80% full (hara hachi bu), lots of beans and plants, a sense of purpose, and close family and community.'],
  visual=V('Blue Zone habits', 'hub', [
   ('Move naturally', 'Activity is part of daily life.'),
   ('80% full', 'Hara hachi bu: stop eating when 80% full.'),
   ('Plant-based', 'Beans, whole grains, vegetables, nuts and fruit; little meat.'),
   ('Purpose', 'A reason to get up in the morning (ikigai).'),
   ('Downshift', 'Make time to relieve stress.'),
   ('Belong', 'Faith community, family first, the right social circle.')]),
  keyPoints=['Hot foods 60°C+, cold foods 4°C or below; refrigerate within 2 hours.', 'Older people benefit from exercise as much as younger people.', 'Home-delivered meals reduce moves into institutions.'],
  act={'type': 'choice', 'prompt': 'True or false: older people do not benefit from exercise as much as younger people.', 'options': [
   ch('True', False, 'Age doesn\'t limit training effects.'),
   ch('False', True, 'Right. Older adults may benefit even more, because strength training is the only way to keep muscle.')]}),

 dict(id='l10-b13', title='Heart disease, stroke and high blood pressure',
  highYield='Heart disease is the leading cause of death in older adults. High blood pressure is the only chronic condition more common than arthritis in this group. DASH, Mediterranean and "Prudent" eating patterns lower the risk of stroke and high blood pressure.',
  teach=[
   'After 80, fewer than 15% of people are free of heart disease. Classic risk factors predict less in old age: high LDL and obesity weren\'t linked to heart events after 65 in one study, while kidney function, diabetes and inflammation predicted better. The 2013 AHA/ACC guidelines recommend a pattern rich in fruit, vegetables, whole grains, fish, low-fat dairy, poultry, nuts, legumes and vegetable oils, sodium of 2,300 mg or lower, saturated fat of 5 to 6% of Calories, and aerobic activity 3 to 4 times a week for about 40 minutes. With older clients, focus on one or two changes at a time, choose fruit and vegetables they can chew, blend them into soups and smoothies, skip the salt shaker, check whether medicines affect taste, and start with motivational interviewing. Eat fatty fish twice a week; fish oil pills haven\'t clearly reduced deaths.',
   'Stroke: a transient ischemic attack (TIA) is a brief shortage of blood to the brain that often comes before a stroke. About 85% of strokes are ischemic (a clot blocks a vessel); hemorrhagic strokes happen when a weak vessel bursts. Six months after a stroke, many survivors have depression, need help walking or have aphasia (trouble speaking or understanding), and relearning to chew and swallow can be part of rehab. Risk factors: long-term high blood pressure, family history, smoking (doubles risk), diabetes, atrial fibrillation, heavy drinking and poverty. More fruit and vegetables (especially cruciferous) and the Prudent, DASH and Mediterranean patterns lower stroke risk.',
   'High blood pressure damages vessels and kidneys. 2017 guidelines aim for systolic under 130. Black Americans have much higher death rates from it. Too much alcohol and salt, obesity, saturated fat, inactivity, smoking and low calcium and potassium raise it. DASH lowers blood pressure, especially after 50 and especially with sodium at 1,500 mg. About 75% of sodium comes from processed foods: a plain potato has 10–15 mg, a serving of chips 150–200 mg. Women following DASH most closely had 37% less heart failure.'],
  visual=V('DASH servings on 2,000 Calories', 'tiles', [
   ('Grains 6–8 a day', 'Mostly whole grains. 1 slice bread, ½ cup rice or pasta.'),
   ('Vegetables 4–5 a day', '1 cup raw leafy, ½ cup cooked.'),
   ('Fruit 4–5 a day', '1 medium fruit, ½ cup, ¼ cup dried.'),
   ('Low-fat dairy 2–3 a day', '1 cup milk or yogurt, 1½ oz cheese.'),
   ('Nuts, seeds, beans 4–5 a week', '⅓ cup nuts, 2 Tbsp seeds, ½ cup cooked beans.'),
   ('Sweets up to 5 a week', '1 Tbsp jam or sugar, ½ cup sorbet.')]),
  keyPoints=['High blood pressure is more common than arthritis in older adults.', 'About 85% of strokes are ischemic.', 'DASH works best with sodium at 1,500 mg.'],
  act={'type': 'choice', 'prompt': 'Which eating pattern was NOT linked to fewer strokes?', 'options': [
   ch('DASH', False, 'DASH was linked to fewer strokes.'),
   ch('Mediterranean', False, 'Mediterranean was linked to fewer strokes.'),
   ch('South Beach', True, 'Right. The Prudent, DASH and Mediterranean patterns were the ones linked to fewer strokes.')]}),

 dict(id='l10-b14', title='Diabetes and weight in older adults',
  highYield='More than 1 in 4 adults 65+ have diabetes. A1C goals relax with age and health: under 7.5% for healthy older adults, 8.0–8.5% for frail ones. For weight, a BMI under 23 raises mortality risk, and the lowest risk is in the overweight range.',
  teach=[
   'Diabetes raises the risk of amputation, macular degeneration, vision loss, cataracts, glaucoma and nerve damage about tenfold. High blood sugar also causes dehydration, loss of zinc, chromium and magnesium, poor sleep, waking at night to urinate, infections and slow healing. Low blood sugar (from some medicines, alcohol or aspirin) causes weakness, confusion and falls; in one study, falls rose each year from 22% to 31%. Carbohydrate advice doesn\'t change with age: keep it consistent and choose vegetables, fruit, whole grains, legumes and dairy. Don\'t cut protein below the RDA for diabetic kidney disease, and skip routine antioxidant supplements. Many older adults have trouble hearing (52% of men) or seeing (about 20%), so check understanding and remember carb counting needs eyesight and memory. Ask about traditional remedies like nopales (prickly pear cactus), fenugreek or bitter melon.',
   'Obesity in older adults is complicated. BMI cut-offs came from younger people, and BMI hides fat gain and muscle loss. Mortality is lowest at a BMI of about 24 to 31 and rises below 23 and above 33 to 35. Extra weight can even protect during illness. Waist measures predict risk better. Fitness matters too: fit people with a BMI of 30 to 35 lived longer. Sarcopenic obesity is low muscle plus too much fat. Weight that is lost contains more lean tissue than weight that comes back, so repeated dieting adds fat. Obese older adults are now advised to focus on maintaining weight rather than losing it, plus aerobic and strength exercise.'],
  visual=V('BMI and older adults', 'layers', [
   ('Under 23', 'Mortality risk rises; check diet and health.'),
   ('24 to 31', 'Lowest mortality risk in older adults.'),
   ('Over 33 to 35', 'Mortality starts to rise again.'),
   ('MNA 23+, MUST over 20', 'The screening tools\' least-risk levels.')]),
  keyPoints=['A1C under 7.5% (healthy) or 8.0–8.5% (frail).', 'Diabetes raises amputation and vision loss risk tenfold.', 'Obese older adults: maintain weight and exercise.'],
  act={'type': 'choice', 'prompt': 'Diabetes leads to a tenfold greater risk of all of these EXCEPT:', 'options': [
   ch('Amputations', False, 'Diabetes does raise this risk tenfold.'),
   ch('Cataracts and glaucoma', False, 'These are on the list.'),
   ch('High blood lipids', True, 'Right. The tenfold list is amputation, macular degeneration, vision loss, cataracts, glaucoma and nerve damage.')]}),

 dict(id='l10-b15', title='Osteoporosis',
  highYield='Osteoporosis is a bone density 2.5 or more standard deviations below a healthy young adult; 1 to 2.5 below is osteopenia. Women can lose up to 20% of bone in the first 5 to 7 years after menopause. Calcium, vitamin D, protein and weight-bearing exercise are the foundation.',
  teach=[
   'Osteoporosis means "porous bone". Bone density is measured with a DXA scan. Women outnumber men four to one; after 50, half of women and a quarter of men will break a bone because of it. Men lose bone later (bigger frames, slower testosterone loss), but prostate cancer treatment that lowers androgens doubles their bone loss. Peak bone mass is reached between 18 and 30, and calcium in the teen years builds bigger, denser bones. Hip fractures are dangerous: 10 to 20% of people die within a year from complications, and half have lasting disability. Spinal fractures are often silent and cause shrinking height and a hunched upper back (kyphosis, or dowager\'s hump).',
   'Bones and teeth hold 99% of the body\'s calcium. Blood calcium comes first, for nerves, muscles and clotting. When blood calcium drops (or vitamin D is low or phosphate high), parathyroid hormone (PTH) rises and raises blood calcium by absorbing more from food, losing less in urine and releasing calcium from bone. Calcitonin slows that release. Aging slowly raises PTH and lowers vitamin D production, both of which thin bone. Antacids that bind phosphorus also slow bone building.',
   'Risk factors you can\'t change: being female, a family history, being White or Asian, a small, thin frame, early menopause, low testosterone and long-term steroid use. Ones you can change: muscle loss, long-term low phosphorus, heavy drinking, malnutrition, and low calcium and vitamin D. Aim for 1,200 mg calcium and 800–1,000 IU vitamin D. Higher protein helps bone when calcium is adequate. Have milk or yogurt drinks with meals, eat plenty of fruit and vegetables, and limit sodium (it raises calcium loss in urine). Split supplements through the day: calcium carbonate with food, calcium citrate with or without food (better if stomach acid is low). SSRI antidepressants are linked to bone loss.'],
  keyPoints=['DXA: −2.5 SD or lower = osteoporosis; −1 to −2.5 = osteopenia.', 'PTH pulls calcium from bone when blood calcium is low.', 'Calcium carbonate with food; citrate any time.'],
  act={'type': 'sort', 'prompt': 'Sort each osteoporosis risk factor.', 'categories': ['Can\'t change', 'Can change'], 'items': [
   {'label': 'Being female', 'category': 0, 'feedback': 'Not modifiable.'},
   {'label': 'Mother broke a hip', 'category': 0, 'feedback': 'Family history isn\'t modifiable.'},
   {'label': 'Small, thin frame', 'category': 0, 'feedback': 'Not modifiable.'},
   {'label': 'Low calcium and vitamin D', 'category': 1, 'feedback': 'Can be improved with food or supplements.'},
   {'label': 'Heavy drinking', 'category': 1, 'feedback': 'Modifiable.'},
   {'label': 'Muscle loss (sarcopenia)', 'category': 1, 'feedback': 'Strength training helps.'}]}),

 dict(id='l10-b16', title='The mouth and the gut',
  highYield='Dry mouth (xerostomia) is mostly caused by medicines. GERD causes heartburn and acid regurgitation. Constipation is common, but "regular" can mean anywhere from three times a day to three times a week.',
  teach=[
   'Fewer older adults are losing all their teeth, but it is still twice as common among people with low incomes. Full dentures give only about 20% of natural chewing power, so cutting, grating, blending and soups help keep the diet varied. Xerostomia (dry mouth) comes mostly from medicines (diuretics, antidepressants, antihistamines, sedatives) and head and neck cancer treatment, and often brings taste loss and a sore tongue. Good oral hygiene, sugar-free gum or candy, frozen fruit bits and frequent sips of water help. Periodontal disease affects 46% of US adults; vitamin C and zinc deficiency and poorly controlled diabetes make it worse.',
   'GERD happens when stomach contents flow back into the esophagus because the lower esophageal sphincter doesn\'t close well. The main symptoms are heartburn and acid regurgitation, plus belching, hoarseness and chest pain. Alcohol, obesity and smoking make it worse. Help: lower-fat meals, smaller meals, staying upright for a few hours after eating, less alcohol and caffeine, protein spread through the day, and avoiding personal triggers like spicy food, chocolate, peppermint, citrus and tomato. H. pylori causes ulcers, not GERD.',
   'B12 absorption needs stomach acid and pepsin to free it from food, then intrinsic factor to absorb it in the small intestine. Atrophic gastritis, antacids, acid-blocking drugs (PPIs, H2 blockers) and metformin interfere. High methylmalonic acid (MMA) plus high homocysteine confirms B12 deficiency. Adults 51+ should get B12 from fortified foods or supplements, and 500 to 1,000 mcg a day corrects mild deficiency. Constipation affects about a quarter of women and 16% of men over 65. Medicines, low fibre, dehydration, calcium supplements and inactivity contribute. Fibre, fluid and muscle tone are all needed. Colon "cleanses" have no evidence behind them. Power Pudding (applesauce, bran and prune juice) is used in care homes instead of laxatives.'],
  keyPoints=['Dentures give about 20% of natural chewing power.', 'GERD: heartburn and acid regurgitation.', 'Fibre + fluid + muscle tone together prevent constipation.'],
  act={'type': 'order', 'prompt': 'Put the steps of B12 absorption from food in order.', 'items': [
   {'label': 'Stomach acid and pepsin free B12 from food protein', 'detail': ''},
   {'label': 'B12 binds a carrier protein', 'detail': ''},
   {'label': 'In the small intestine, B12 binds intrinsic factor', 'detail': ''},
   {'label': 'The B12-intrinsic factor pair is absorbed into the blood', 'detail': ''}]}),

 dict(id='l10-b17', title='Arthritis and memory loss',
  highYield='Osteoarthritis is the most common arthritis and a leading cause of disability; losing weight and certain exercises reduce pain. Alzheimer\'s disease causes 60 to 80% of dementia; a Mediterranean diet and physical activity are linked to less decline.',
  teach=[
   'Half of adults 65+ have arthritis, most often in the knees, spine, hands and hips. Osteoarthritis breaks down cartilage and bone in the joints, with inflammation, pain, stiffness and swelling, and makes shopping, cooking, cleaning up and enjoying food harder. Rheumatoid arthritis is an autoimmune disease. Obesity, joint injuries and muscle weakness are risk factors you can change: extra weight loads the joints and fat tissue releases inflammatory signals. Losing even 1 lb takes load off the knees. Glucosamine and chondroitin reduced moderate to severe knee pain in trials, but product quality varies a lot. Evidence for herbs, GLA oils and "anti-inflammatory diets" is weak, so a DASH or Mediterranean pattern is the advice.',
   'Mild cognitive impairment (MCI) is memory or thinking loss beyond normal aging that doesn\'t stop independent living. Dementia is progressive decline in memory, thinking, decisions and language. It is a result of other diseases, not a disease itself. Alzheimer\'s (beta-amyloid plaques and tau tangles) causes 60 to 80% of cases and affects about 10% of people 65+ and 32% of those 85+. Some causes can be partly reversed: dehydration confusion, B12 deficiency, low blood sugar, medicine changes. Low B12 and folate raise homocysteine, which harms blood vessels, but high-dose B vitamins haven\'t slowed Alzheimer\'s. A Mediterranean diet and physical activity are each linked to less decline.',
   'As dementia advances, confusion, agitation, loss of appetite cues, chewing and swallowing problems and pacing (which burns extra Calories) lead to weight loss. Help: a calm dining room without noise or busy patterned dishes, plenty of time, finger foods, drinks between bites, adaptive utensils (non-slip mats, built-up handles, mugs without saucers), and a caregiver for kitchen safety.'],
  visual=V('Mealtime help for someone with dementia', 'tiles', [
   ('Calm setting', 'No loud noise, no busy patterned plates, nothing extra on the table.'),
   ('Time', 'Allow plenty of time and keep the focus on eating.'),
   ('Finger foods', 'Easier than utensils as coordination declines.'),
   ('Drinks between bites', 'Helps both hydration and swallowing.'),
   ('Adaptive tools', 'Non-slip mats, built-up handles, mugs without saucers.'),
   ('Extra Calories', 'Pacing and wandering burn more energy.')]),
  keyPoints=['Losing 1 lb takes load off the knees.', 'Alzheimer\'s causes 60–80% of dementia.', 'Mediterranean diet + activity linked to less decline.'],
  act={'type': 'choice', 'prompt': 'What is the main nutrition goal for someone with Alzheimer\'s disease?', 'options': [
   ch('A strict low-fat diet', False, 'Restrictions risk weight loss.'),
   ch('Nutrient-dense, acceptable food with enough fluid and energy', True, 'Yes. There\'s no cure, so the goal is maintaining intake and weight.'),
   ch('High-dose B vitamins to reverse the disease', False, 'They lowered homocysteine but didn\'t slow decline.')]}),

 dict(id='l10-b18', title='Medicines and food',
  highYield='Polypharmacy (many and/or inappropriate medicines) raises the risk of side effects, hospital stays and death. Medicines change appetite, taste and nutrient needs, and warfarin needs a steady vitamin K intake.',
  teach=[
   'Over 40% of adults 65+ take five or more prescriptions; heart medicines are about half of them. The Beers Criteria list medicines to use with caution in older adults. More medicines mean more errors, especially with poor eyesight or memory, and costs can force hard choices between food and pills. In an Australian study, men taking 10 or more medicines had more weight loss, weakness and inactivity. One woman\'s glaucoma drops left a bitter taste, so she drank water to wash it away, got up at night to urinate (nocturia) and fell down the stairs. Ask creative questions.',
   'Examples: digitalis can cause poor appetite and nausea; statins raise liver enzymes; diuretics deplete sodium, potassium, calcium and magnesium (and thiamin with furosemide); beta-blockers can cause constipation and dry mouth; diabetes medicines can cause low blood sugar if eating is erratic, and metformin can cause poor appetite and diarrhea; some antidepressants cause dry mouth and constipation; theophylline (for COPD) causes nausea; antibiotics cause nausea, diarrhea and mouth sores. Steroids cause weight gain. Warfarin needs consistent vitamin K: cooked kale, collards, spinach and turnip greens have over 500 mcg per cup and broccoli about 200, while apples, bananas, potatoes and corn have under 5.'],
  visual=V('Vitamin K in foods (watch with warfarin)', 'layers', [
   ('Very high: over 500 mcg/cup', 'Cooked kale, collards, spinach, turnip and beet greens.'),
   ('High: 50–500 mcg', 'Broccoli, mustard greens, raw spinach, green leaf lettuce, okra.'),
   ('Moderate: 10–50 mcg', 'Blueberries, carrots, cauliflower, celery, grapes, iceberg lettuce.'),
   ('Low: under 10 mcg', 'Apples, bananas, oranges, potatoes, corn, squash, sweet potatoes.')]),
  keyPoints=['Over 40% take 5+ prescriptions.', 'Diuretics deplete potassium, magnesium and calcium.', 'Warfarin: keep vitamin K steady, don\'t avoid it.'],
  act={'type': 'sort', 'prompt': 'Sort each food by its vitamin K content.', 'categories': ['Very high', 'Low'], 'items': [
   {'label': 'Cooked kale', 'category': 0, 'feedback': 'Over 1,000 mcg a cup.'},
   {'label': 'Cooked collards', 'category': 0, 'feedback': 'Over 800 mcg a cup.'},
   {'label': 'Cooked spinach', 'category': 0, 'feedback': 'About 1,000 mcg a cup.'},
   {'label': 'Banana', 'category': 1, 'feedback': 'Under 5 mcg.'},
   {'label': 'Potato', 'category': 1, 'feedback': 'Under 5 mcg.'},
   {'label': 'Apple', 'category': 1, 'feedback': 'Under 5 mcg.'}]}),

 dict(id='l10-b19', title='Unplanned weight loss',
  highYield='In older adults, being underweight is far more serious than being overweight. Losing 5% or more of body weight in 3 to 6 months without trying is a red flag. Refeed with 30–35 Calories/kg and 1.0–1.5 g protein/kg (1.5–2.0 if severely depleted).',
  teach=[
   'There is no agreed definition of underweight in older adults. The WHO grades thinness as BMI 17.0–18.49 (grade 1), 16.0–16.99 (grade 2) and under 16 (grade 3), but mortality already rises below a BMI of 23. Unintentional weight loss is a proven sign of malnutrition and can signal hidden disease. Causes include protein-energy malnutrition, illness, poverty, loss of function, taste and smell changes, depression and overly strict diets (low salt, low cholesterol, diabetic). Older adults have less ghrelin (the hunger hormone), and leptin and other signals from fat tissue suppress appetite. Malnutrition weakens immunity, muscle, breathing and healing.',
   'Find the cause first. Protein and energy supplements give a small weight gain (2–4%), fewer deaths and shorter hospital stays, though they can cause nausea or diarrhea. Refeeding and rehydration should be gradual and guided by an experienced dietitian. Energy: about 30–35 Calories per kg. Protein: 1.0–1.5 g/kg, up to 1.5–2.0 if severely depleted, spread through the day (less with kidney or liver failure). Fluid: 1 mL per Calorie. Eat and exercise to rebuild muscle. Grief is a common cause: bereavement disrupts shopping, cooking and eating, especially after losing a spouse. Widowed people who still enjoy meals and have social support cope with fewer health problems.'],
  visual=V('Refeeding targets', 'tiles', [
   ('Energy', '30–35 Calories per kg a day.'),
   ('Protein', '1.0–1.5 g/kg; 1.5–2.0 g/kg if severely depleted.'),
   ('Fluid', '1 mL per Calorie; rehydrate slowly.'),
   ('Muscle', 'Pair food with strength exercise.')]),
  keyPoints=['% usual weight = current ÷ usual × 100.', 'BMI under 23 raises mortality in older adults.', 'Bereavement is a common trigger for weight loss.'],
  act={'type': 'number', 'prompt': 'A woman usually weighs 120 lb and now weighs 100 lb after 3 months. What percent of her usual weight is she? Round to the nearest whole number.', 'answer': 83, 'tolerance': 0, 'unit': '%', 'explanation': '100 ÷ 120 × 100 = 83%. She lost 17% in 3 months, a serious red flag.'}),

 dict(id='l10-b20', title='Dehydration',
  highYield='Seven signs strongly linked to dehydration: upper-body weakness, speech difficulty, confusion, dry nose and mouth, furrows on the tongue, a dry tongue and sunken eyes. Rehydrate slowly, about a quarter to a third of the deficit each day.',
  teach=[
   'Dehydration is fluid loss from cells that disrupts metabolism. Aging alone doesn\'t cause it, but illness, weaker thirst, kidneys that concentrate urine less well, less effective antidiuretic hormone, swallowing problems, depression, dementia, trouble reaching water or the bathroom, and fear of incontinence all add up. Losing 1% of body weight brings thirst (in young people); 4–6% flushed skin, sleepiness, apathy, nausea, tingling and headache; 8% dizziness, slurred speech, weakness and confusion; 12% delirium; 20% is the survival limit. Dehydration raises heart rate and the risk of urinary tract infections, pneumonia, pressure ulcers and confusion, and confusion makes drinking even harder.',
   'Aim for 1 mL per Calorie, at least 1,500 mL (about 6 cups). Water is best. Tea has flavonoids, coffee and tea add potassium, milk adds protein and calcium, cranberry juice reduces UTIs in women, and juice counts as fruit. To rehydrate, replace about a quarter to a third of the deficit each day, as water or a 5% glucose solution. Thickened liquids count for people with swallowing problems, and offering drinks every hour and with medicines raises intake. Near the end of life, many people stop eating and drinking; this often brings drowsiness and less congestion, and ice chips or artificial saliva ease dry mouth.'],
  keyPoints=['Fever alone didn\'t identify dehydration.', 'Fluid: 1 mL per Calorie, at least 1,500 mL.', 'Rehydrate ¼ to ⅓ of the deficit per day.'],
  act={'type': 'choice', 'prompt': 'Which is NOT one of the seven signs strongly linked to dehydration in older adults?', 'options': [
   ch('Sunken eyes', False, 'This is one of the seven.'),
   ch('Hearing difficulty', True, 'Right. Speech difficulty is on the list, but hearing difficulty is not.'),
   ch('Longitudinal furrows on the tongue', False, 'This is one of the seven.')]}),
]

flash = [
 ('Functional status', 'The ability to do daily tasks (shop, cook, eat) and live independently.'),
 ('Compression of morbidity', 'A shorter period of illness and lost function at the end of life.'),
 ('Longevity (CDC)', '51% lifestyle, 20% environment, 19% genetics, 10% health care.'),
 ('Life expectancy vs life span', 'Life expectancy: average length of life (78.6 US). Life span: maximum, 110–120 years.'),
 ('Fastest-growing age group', 'People 85 and older.'),
 ('Demographic transition', 'Shift from high birth and death rates to low ones.'),
 ('Centenarian / supercentenarian', '100+ / validated 110+.'),
 ('Hayflick limit', 'Human cells divide about 40–60 times.'),
 ('Telomeres', 'Caps on chromosome ends that shorten with each division (molecular clock).'),
 ('Free radical theory', 'Unstable oxygen damages cells; antioxidants neutralize it.'),
 ('Calorie restriction', '25–30% fewer Calories while meeting protein, vitamin and mineral needs.'),
 ('Sarcopenia', 'Age-related loss of muscle mass and function (up to 15%).'),
 ('Lean mass decline', '2–3% per decade from 30 to 70.'),
 ('Body fat at 20–25 vs 70–75', '14% vs 30%.'),
 ('Olfactory loss after 80', 'About 75% have some loss of smell.'),
 ('Older men after over- or underfeeding', 'Didn\'t correct their intake the way young men did.'),
 ('Water-loss dehydration in older adults', 'About 20–30%.'),
 ('DETERMINE', 'Disease, Eating poorly, Tooth loss, Economic hardship, Reduced social contact, Multiple medicines, Involuntary weight change, Needs help, Elder 80+.'),
 ('MNA least-risk BMI', '23 or more.'),
 ('MUST malnutrition flag', 'BMI 20 or less.'),
 ('Energy needs with age', 'Drop about 7–10 Calories a year (70–100 per decade).'),
 ('Calorie level where nutrients get hard to meet', 'Below 1,600 Calories.'),
 ('Protein for older adults', '1.0–1.5 g/kg may help, spread over meals.'),
 ('Fluid rule', '1 mL per Calorie, at least 1,500 mL.'),
 ('Vitamin D in older skin', 'About four times less is made.'),
 ('Vitamin D latitude', 'Above about 42°N, winter sun makes no vitamin D.'),
 ('Atrophic gastritis', 'Less stomach acid and pepsin; B12 can\'t be freed from food. Up to 30% of older adults.'),
 ('Vitamins better absorbed synthetic', 'B12 and folic acid.'),
 ('Calcium AI 51+', '1,200 mg. UL 2,000 mg.'),
 ('Label adjustments for older adults', 'Aim >100% DV for calcium, D and C; <100% for iron, A and zinc.'),
 ('Older-adult supplement formulas', 'No iron, less vitamin A, more B12 and D.'),
 ('USP mark', 'Shows a supplement meets standards for strength, quality and purity.'),
 ('Hot and cold holding', 'Hot 60°C (140°F) or higher; cold 4°C (40°F) or lower.'),
 ('Congregate meal eligibility', 'Anyone 60 or older.'),
 ('Hara hachi bu', 'Stop eating when 80% full.'),
 ('Most common chronic condition in older adults', 'High blood pressure, ahead of arthritis.'),
 ('Ischemic vs hemorrhagic stroke', 'Ischemic: a clot blocks a vessel (about 85%). Hemorrhagic: a vessel bursts.'),
 ('Diets linked to fewer strokes', 'Prudent, DASH and Mediterranean.'),
 ('A1C goal, healthy older adults', 'Under 7.5% (8.0–8.5% if frail or with complications).'),
 ('Diabetes tenfold risks', 'Amputation, macular degeneration, vision loss, cataracts, glaucoma, nerve damage.'),
 ('Lowest-mortality BMI in older adults', 'About 24–31.'),
 ('Osteoporosis T-score', '2.5+ SD below a young adult. Osteopenia: 1–2.5 below.'),
 ('Prostate cancer treatment and bone', 'Androgen deprivation doubles bone loss.'),
 ('PTH', 'Raises blood calcium: more absorption, less urine loss, release from bone.'),
 ('Calcium carbonate vs citrate', 'Carbonate with food; citrate with or without (better with low stomach acid).'),
 ('Xerostomia', 'Dry mouth, mostly from medicines.'),
 ('GERD main symptoms', 'Heartburn and acid regurgitation.'),
 ('B12 deficiency lab signs', 'High MMA and high homocysteine.'),
 ('Alzheimer\'s share of dementia', '60–80%.'),
 ('Polypharmacy', 'Using many and/or inappropriate medicines.'),
 ('Warfarin and vitamin K', 'Keep vitamin K intake steady.'),
 ('Unintentional weight loss', '5% or more in 3–6 months.'),
 ('Refeeding', '30–35 Cal/kg; protein 1.0–1.5 g/kg (1.5–2.0 if severe).'),
 ('Seven signs of dehydration', 'Upper-body weakness, speech difficulty, confusion, dry mucous membranes, tongue furrows, dry tongue, sunken eyes.'),
 ('Rehydration pace', '¼ to ⅓ of the fluid deficit per day.'),
]

out = {'lesson': 10, 'book': old['book'],
 'kicker': 'Lesson 10 of your course, built from Chapters 18 and 19 of your Nutrition Through the Life Cycle textbook. Test practice uses checked answers, because there is no official key for this test.',
 'steps': steps, 'flashcards': [{'front': a, 'back': b} for a, b in flash], 'quiz': old['quiz']}
json.dump(out, open(os.path.join(H, 'l10.json'), 'w'), ensure_ascii=False, indent=1)
print('l10', len(steps), 'steps', len(flash), 'cards', len(old['quiz']), 'quiz')
