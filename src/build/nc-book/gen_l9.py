# Builds l9.json: Lesson 9, Adult Nutrition (Chapters 16 and 17 of Nutrition Through the Life Cycle).
# Quiz questions are kept from the existing file (checked answers, no official key).
import json, os
H = os.path.dirname(os.path.abspath(__file__))
old = json.load(open(os.path.join(H, 'l9.json')))

def ch(label, ok, fb): return {'label': label, 'correct': ok, 'feedback': fb}
def V(title, kind, items): return {'title': title, 'kind': kind, 'items': [{'label': a, 'detail': b} for a, b in items]}

steps = [
 dict(id='l9-b1', title='The adult years',
  highYield='Adulthood is the long stretch between growing up and older age. What adults eat is shaped as much by where they live, work and shop as by personal choice.',
  teach=[
   'Chapter 16 splits adulthood into stages. In the twenties, people leave home, finish school, start work and learn to plan, buy and cook food. The thirties and forties bring more responsibility for others: children, a partner, a career. Around the fifties many are the "sandwich generation", caring for children and aging parents at the same time, and health concerns start to show up. By the early sixties many are moving toward retirement.',
   'The social determinants of health model looks past genes and personal habits to the conditions people live in: income, education, neighbourhood, access to affordable healthy food, and policy. Healthy People 2020 tracked adult goals like more people at a healthy weight, less sodium (from about 3,641 mg toward 2,300 mg), less added sugar and saturated fat, and more whole grains and calcium. Deaths from heart disease, cancer and stroke have fallen, but obesity and diabetes kept rising.',
   'Some groups carry more chronic disease. In the US data the book uses, Black and Hispanic adults are 77% and 66% more likely to be diagnosed with diabetes than White adults, American Indian adults have very high diabetes rates, Asian adults develop heart disease at a lower BMI and waist size, and African Americans tend to have more salt sensitivity and earlier high blood pressure. Racism, discrimination and less access to healthy food, housing and safe neighbourhoods all play a part.'],
  visual=V('Stages of adulthood', 'flow', [
   ('Twenties', 'Independence, school, first job, learning to plan and cook meals.'),
   ('Thirties and forties', 'Family, career and busy schedules make meals a juggling act.'),
   ('Fifties', 'The "sandwich generation": caring for kids and parents. Health concerns appear.'),
   ('Early sixties', 'Moving toward retirement, with more time for health and leisure.')]),
  keyPoints=['Adult eating is shaped by external factors, not only personal choice.', 'Healthy People goals shift responsibility to communities, employers, retailers and health care too.', 'Health disparities come from genes, environment, lifestyle and discrimination together.'],
  goodToKnow='The statistics in this chapter are American. Canadian numbers differ, but the patterns are similar.',
  act={'type': 'choice', 'prompt': 'What does the "sandwich generation" describe?', 'options': [
   ch('Adults in their twenties learning to cook', False, 'That is early adulthood.'),
   ch('Adults caring for their children and their aging parents at the same time', True, 'Yes. This often happens around the fifties, along with a career.'),
   ch('Adults who mostly eat sandwiches at work', False, 'It is about caregiving, not lunch.')]}),

 dict(id='l9-b2', title='How the body changes in adulthood',
  highYield='Bone builds until about 30 and muscle strength peaks at 25 to 30. After that, hormones shift and extra energy tends to be stored as fat, first under the skin and then deep in the belly.',
  teach=[
   'Growth stops in the twenties, but bone density keeps building until about age 30. How much peak bone mass you reach depends on calcium and weight-bearing exercise in earlier years. Around 40, men and women start to lose bone slowly. Low bone density is called osteopenia; weak, porous bones that break easily is osteoporosis. Muscle strength peaks at 25 to 30. Hearing loss can begin as early as 25, eyesight changes by 40, and blood vessels slowly stiffen.',
   'The end of reproduction brings climacteric changes. Perimenopause is the roughly four-year period when estrogen falls before periods stop. After menopause, women gain more belly fat, lose bone faster and have a much higher risk of heart disease. Estrogen helps supply calcium to bones, keeps blood vessel walls healthy, affects cholesterol and triglycerides, and keeps skin elastic, in both men and women. After 30, men slowly lose testosterone and muscle.',
   'Most adults between 20 and 64 take in a bit more energy than they use. Extra energy is stored first by enlarging fat cells under the skin (subcutaneous fat), then deep in the abdomen around the organs (visceral fat), and then in places like the liver, heart, vessels and muscle (ectopic fat). Visceral fat drives inflammation and insulin resistance, which are linked to diabetes, gallbladder disease, high blood pressure, stroke and heart disease.'],
  keyPoints=['Peak bone mass is reached by about 30; slow bone loss starts around 40.', 'Lower estrogen after menopause means faster bone loss, more belly fat and more heart disease risk.', 'Fat storage moves from subcutaneous to visceral to ectopic fat.'],
  mnemonic={'cue': 'Skin, Belly, Organs', 'explanation': 'Extra energy goes under the skin first, then deep into the belly, then into organs like the liver and heart.'},
  act={'type': 'order', 'prompt': 'Put the places extra fat is stored in order, first to last.', 'items': [
   {'label': 'Subcutaneous fat', 'detail': 'Fat cells under the skin get bigger'},
   {'label': 'Visceral fat', 'detail': 'Deep in the abdomen around the organs'},
   {'label': 'Ectopic fat', 'detail': 'In the liver, heart, blood vessels and muscle'}]}),

 dict(id='l9-b3', title='The gut microbiome',
  highYield='Everyone has a fairly stable gut microbe "fingerprint" set early in life. When the balance tips toward harmful microbes (dysbiosis), it can drive inflammation and affect weight, blood sugar and cholesterol.',
  teach=[
   'The gut microbiota (once called gut flora) is the community of bacteria and other microbes living in the intestine. It forms early in life and then shifts with age, diet, where we live, stress, supplements and medicines, but each person keeps a fairly stable pattern.',
   'A healthy microbiota supports the immune system, protects against harmful germs, helps digest food and ferments fibre we can\'t digest, makes vitamins (K, B12, biotin) and carnitine, renews the gut lining, controls how fast food moves through, and sends signals along the gut-brain axis. Gut dysbiosis, a loss of balance between helpful and harmful microbes, creates inflammation. It may cause sudden symptoms or slow changes in weight, insulin sensitivity, blood glucose and blood fats. Probiotics, prebiotics and fecal transplants can help some conditions.'],
  visual=V('What healthy gut microbes do', 'hub', [
   ('Immunity', 'Activate and support the immune system and protect against harmful germs.'),
   ('Fermenting fibre', 'Ferment fibre we can\'t digest, releasing short-chain fatty acids and energy.'),
   ('Vitamins', 'Make vitamin K, B12, biotin and carnitine.'),
   ('Gut lining', 'Help renew the cells lining the intestine.'),
   ('Motility', 'Help control how fast food moves through.'),
   ('Gut-brain axis', 'Send signals to the brain, including about appetite.')]),
  keyPoints=['Microbiota is set early but shifts with diet, age, stress and medicines.', 'Dysbiosis means the balance tips toward harmful microbes.', 'Dysbiosis is linked to inflammation, weight gain and blood sugar problems.'],
  act={'type': 'choice', 'prompt': 'Which vitamin do gut bacteria help make?', 'options': [
   ch('Vitamin C', False, 'Not one the book lists.'),
   ch('Vitamin K', True, 'Yes. Gut bacteria also make B12, biotin and carnitine.'),
   ch('Vitamin A', False, 'Vitamin A comes from food.')]}),

 dict(id='l9-b4', title='The continuum of nutritional health',
  highYield='Nutritional health runs from resilient and healthy, through hidden and then visible changes, to diagnosed disease, chronic disease and death. The earlier you step in, the more can be reversed.',
  teach=[
   'Good genes, habits, environment and luck can keep adults healthy for a long time. More often, these factors add up to "nutritional injury": a loss of function that starts inside cells. Early injury is small and reversible; if it continues, it becomes permanent. Chapter 1\'s principles still apply: health problems start in cells, both too little and too much cause harm, the body adapts to ups and downs in intake, and adequacy, variety and balance are the keys.',
   'The continuum has six stages. (1) Resilient and healthy: the body is in balance, and guidance focuses on "moderation, variety and balance" plus anticipatory guidance. (2) Altered substrate availability: intake doesn\'t match needs, reserves are drawn down (protein from muscle, calcium from bone), but only lab tests would show it. (3) Nonspecific signs and symptoms: belly fat, rising blood pressure and insulin resistance appear; screening should catch them, and counselling and medical nutrition therapy help. (4) Clinical condition: a diagnosis like atherosclerosis, osteoporosis, type 2 diabetes, cancer or depression, which is often the turning point for change. (5) Chronic condition: damage is permanent, so the goal is managing it and preventing complications. (6) Terminal illness and death.'],
  keyPoints=['Nutritional injury starts in cells and can be reversible early on.', 'Stage 2 changes are only visible in lab tests.', 'A clear diagnosis (stage 4) is often when adults finally make big changes.'],
  goodToKnow='As a Nutritionist, most of your work with healthy clients sits in stages 1 to 3, where change can still reverse the damage.',
  act={'type': 'order', 'prompt': 'Put the stages of the continuum of nutritional health in order.', 'items': [
   {'label': 'Resilient and healthy', 'detail': 'Balanced, organs working well'},
   {'label': 'Altered substrate availability', 'detail': 'Hidden changes, reserves drawn down'},
   {'label': 'Nonspecific signs and symptoms', 'detail': 'Belly fat, higher blood pressure, insulin resistance'},
   {'label': 'Clinical condition', 'detail': 'A medical diagnosis is made'},
   {'label': 'Chronic condition', 'detail': 'Permanent damage to tissues'},
   {'label': 'Terminal illness and death', 'detail': 'Body systems shut down'}]}),

 dict(id='l9-b5', title='Where adults\' energy goes',
  highYield='Basal metabolism uses 60 to 75% of daily energy, digesting food about 10%, and activity 20 to 40%. Metabolic rate drops about 2.0% per decade in women and 2.9% in men, mostly because adults move less and lose muscle.',
  teach=[
   'An energy requirement is the amount of food energy that keeps a stable, healthy weight while allowing normal activity. A healthy BMI for most adults is 18.5 to just under 25.',
   'Daily energy use has three parts. Basal metabolic rate (BMR) is the energy to keep cells and organs running at rest, 60 to 75% of the total. It is measured soon after waking, lying still, after a 10-hour fast, in a quiet comfortable room. The brain, liver, gut, heart and kidneys are less than 5% of body weight but use about 60% of BMR. The thermic effect of food (TEF), the energy to digest, absorb and process food, is about 10%. Activity thermogenesis, from exercise and everyday movement like fidgeting, is 20 to 40% and varies the most.',
   'From early adulthood, metabolic rate falls about 2.0% per decade in women and 2.9% in men, and fitness (VO2 max) drops 5 to 10% per decade between 25 and 65. In the Baltimore Longitudinal Study on Aging, men\'s intake fell 22%, from 2,700 to 2,100 Calories, between ages 30 and 80. Our bodies can match intake to need, but today\'s food environment and habits easily override that.'],
  keyPoints=['BMR is the biggest share: 60 to 75%.', 'TEF is about 10%; activity is 20 to 40% and the most variable.', 'Metabolic rate falls 2.0% (women) and 2.9% (men) per decade.'],
  mnemonic={'cue': '2 for her, 2.9 for him', 'explanation': 'Metabolic rate drops about 2.0% per decade in women and 2.9% in men.'},
  act={'type': 'sort', 'prompt': 'Match each part of energy use with its share of the day.', 'categories': ['60–75%', 'About 10%', '20–40%'], 'items': [
   {'label': 'Basal metabolic rate', 'category': 0, 'feedback': 'BMR keeps the body running at rest and is the largest part.'},
   {'label': 'Thermic effect of food', 'category': 1, 'feedback': 'Digesting and processing food uses about 10%.'},
   {'label': 'Activity thermogenesis', 'category': 2, 'feedback': 'Exercise plus everyday movement like fidgeting.'}]}),

 dict(id='l9-b6', title='Estimating energy needs',
  highYield='Mifflin-St Jeor: 10 × kg + 6.25 × cm − 5 × age, then +5 for men or −161 for women. Multiply by an activity factor. About 3,500 Calories make a pound, so 500 fewer a day loses about 1 lb a week.',
  teach=[
   'The Food and Nutrition Board based its Estimated Energy Requirements (EER) on the doubly labelled water method, which measures energy use in real life over several days using water tagged with heavy hydrogen and oxygen. The reference man is 5\'10" and 154 lb; the reference woman is 5\'4" and 126 lb. Add about 125 Calories (men) or 90 (women) for each extra 2 inches of height. People with a BMI of 25 to 40 need 120 to 400 more Calories a day to carry the extra weight. A sedentary woman aged 31 to 50 needs about 1,800 Calories; a sedentary man about 2,200 to 2,400.',
   'Resting energy expenditure (REE) can be measured with indirect calorimetry (breathing gases) or estimated. The Mifflin-St Jeor formula, made for healthy normal-weight and moderately overweight adults, uses weight in kg and height in cm: men REE = (10 × wt) + (6.25 × ht) − (5 × age) + 5; women REE = (10 × wt) + (6.25 × ht) − (5 × age) − 161. Multiply REE by an activity factor: the book uses 1.2 sedentary, 1.55 moderately active and 1.725 very active, and your test uses 1.4 for light activity. Formulas tend to underestimate lean, fit people and overestimate people with obesity.',
   'Quick estimates: about 15 Calories per pound keeps weight steady, 13 per pound for weight loss, 17 per pound for gain. A pound of body weight is about 3,500 Calories, so a 500-Calorie daily deficit loses about 1 lb a week (for example, walking 2 extra miles for 200 and skipping a cola and chips for 300). Just 100 extra Calories a day adds about 10 lb in a year.'],
  keyPoints=['Convert first: lb ÷ 2.2 = kg, inches × 2.54 = cm.', 'Women −161, men +5.', '500 Calories a day × 7 days ≈ 3,500 ≈ 1 lb.'],
  goodToKnow='Wearable trackers estimate energy use from steps, stairs and heart rate. Their accuracy varies, but feedback from them may help people reach goals.',
  act={'type': 'number', 'prompt': 'Michelle is 49, weighs 131 lb (59.5 kg) and is 5\'8" (172.7 cm). What is her REE? Round to the nearest whole number.', 'answer': 1270, 'tolerance': 4, 'unit': 'Calories', 'explanation': '(10 × 59.5) + (6.25 × 172.7) − (5 × 49) − 161 = 595 + 1,079 − 245 − 161 ≈ 1,270 Calories. Times 1.4 for light activity, that is about 1,780 Calories a day.'}),

 dict(id='l9-b7', title='Macronutrients and label math',
  highYield='Adult ranges (AMDR): fat 20–35%, carbohydrate 45–65%, protein 10–35% of Calories. To check a food: Calories from fat ÷ total Calories × 100.',
  teach=[
   'The Institute of Medicine sets wide ranges because many eating patterns can be healthy: fat 20 to 35% of Calories, carbohydrate 45 to 65%, and protein 10 to 35%. On 2,000 Calories, 20 to 35% fat is 400 to 700 Calories from fat. US adults eat about one-third of Calories from fat and half from carbohydrate.',
   'To see whether a food fits, divide its Calories from fat by its total Calories and multiply by 100. A snack mix with 220 Calories and 79 from fat gets 36% of its Calories from fat, just over the range. Daily Values on labels are based on 2,000 Calories: total fat 65 g, saturated fat 20 g, cholesterol 300 mg, sodium 2,400 mg (older labels), total carbohydrate 300 g. The % DV tells you how much of that a serving gives, and eating two servings doubles it.'],
  visual=V('Acceptable ranges for adults', 'layers', [
   ('Carbohydrate 45–65%', '900–1,300 Calories on a 2,000-Calorie day.'),
   ('Fat 20–35%', '400–700 Calories on 2,000.'),
   ('Protein 10–35%', '200–700 Calories on 2,000.')]),
  keyPoints=['Fat ÷ total × 100 = % of Calories from fat.', '20–35% of 2,000 = 400–700 fat Calories.', 'Check how many servings you actually eat.'],
  act={'type': 'number', 'prompt': 'A snack has 220 Calories, 79 of them from fat. What percent of its Calories come from fat? (Round to the nearest whole number.)', 'answer': 36, 'tolerance': 0, 'unit': '%', 'explanation': '79 ÷ 220 × 100 = 35.9%, about 36%. That is just above the 20–35% range.'}),

 dict(id='l9-b8', title='Risk nutrients for adults',
  highYield='Adults tend to get too much fat, sugar and sodium and too little fibre, calcium, vitamin D, potassium, magnesium, choline and vitamins A and E.',
  teach=[
   'Compared with recommendations, US adults in their twenties eat about twice the protein they need, but only about half the fibre (18 g for men and 14 g for women, against 38 and 25 g), nearly triple the sugar, and far too much sodium (about 4,400 mg for young men). Vitamin D intake is well under the RDA, and many women fall short on calcium.',
   'Fibre lowers the energy density of meals, slows stomach emptying and keeps you full. Viscous fibre (formerly called soluble), like oatmeal, forms a gel that lowers cholesterol absorption and LDL. Fermentable fibre (formerly called insoluble), like fruit skins and bran, is fermented by gut bacteria into short-chain fatty acids and supports a healthy microbiota. Vitamin D helps absorb calcium from the gut and keeps the kidneys from losing it; drinking other beverages in place of milk is one reason about half the population has low vitamin D levels.',
   'Vitamins A and E are fat-soluble antioxidants that stop free-radical chain reactions; vitamin A keeps skin and mucous membranes as a barrier, and vitamin E repairs cell membranes. Choline (eggs, meat) builds cell membranes and the neurotransmitter acetylcholine, and with folate and B12 turns homocysteine into methionine. Sodium narrows blood vessels and raises blood pressure; potassium relaxes them. Magnesium is a cofactor in energy production and protein synthesis; refined and processed foods and phosphate additives lower intake, and blood tests miss deficiency. Iron depletion lowers work performance, thinking and immunity; premenopausal women lose iron in menstrual blood.'],
  visual=V('Nutrients adults often lack', 'tiles', [
   ('Fibre', 'Adults get about half of the 38 g (men) and 25 g (women) they need.'),
   ('Calcium + vitamin D', 'About a third of adults, especially women, are low on calcium; half have low vitamin D.'),
   ('Potassium', 'Intake is well below 4,700 mg. It helps lower blood pressure.'),
   ('Magnesium', 'Low with refined, processed foods. A small handful of peanuts helps.'),
   ('Choline', 'Needed for cell membranes and acetylcholine. Eggs and meat are good sources.'),
   ('Sodium (too much)', 'About 4,400 mg for young men, far over the limit.')]),
  keyPoints=['Viscous fibre lowers LDL; fermentable fibre feeds gut bacteria.', 'Sodium raises blood pressure; potassium lowers it.', 'Low magnesium is linked to chronic inflammation.'],
  act={'type': 'sort', 'prompt': 'Match each nutrient with what it does.', 'categories': ['Viscous fibre', 'Potassium', 'Vitamin D', 'Choline'], 'items': [
   {'label': 'Forms a gel that lowers LDL cholesterol', 'category': 0, 'feedback': 'Oatmeal is a classic source.'},
   {'label': 'Relaxes blood vessels and lowers blood pressure', 'category': 1, 'feedback': 'Fruit, vegetables and low-fat dairy are good sources.'},
   {'label': 'Helps absorb calcium from the gut', 'category': 2, 'feedback': 'It also reduces calcium loss through the kidneys.'},
   {'label': 'Builds acetylcholine, a brain messenger', 'category': 3, 'feedback': 'Eggs and meat are good sources.'}]}),

 dict(id='l9-b9', title='Dietary guidance for adults',
  highYield='Use a total diet approach: a variety of nutrient-dense foods over time, in sensible portions. DASH, Mediterranean and vegetarian patterns all lower the risk of heart disease, cancer and diabetes.',
  teach=[
   'Dietary guidance systems combine the science, advice on what and how much to eat, tools like MyPlate, and community and policy action. Since 2010 the US guidelines use a total diet approach: meeting needs on average over days and seasons, not every single day. The Cancer Society and Heart Association agree on the basics: more fruit, vegetables, whole grains, fibre and low-fat dairy; healthy oils instead of saturated fat, no trans fat; fish, poultry, beans, nuts and tofu over processed meat; less added sugar (especially drinks and grain desserts); less sodium; regular activity; and energy balance.',
   'Two cautions. First, choose nutrient-dense foods. The food plans assume lean, unsweetened choices; with "typical" choices (a fried chicken patty, fries and soda instead of grilled chicken on a whole-grain bun with salad and milk) Calories run 15 to 30% (350–450) over target. Second, don\'t eat too much: MyPlate portions are smaller than packages and restaurant servings. Three patterns stand out: DASH (fruit, vegetables, low-fat dairy, low sodium), Mediterranean (vegetables, fish and seafood, olive oil) and vegetarian. All shift toward plants, less sodium and moderate healthy fat.'],
  visual=V('Three proven eating patterns', 'tiles', [
   ('DASH', 'Fruit, vegetables, low-fat dairy and low sodium.'),
   ('Mediterranean', 'Vegetables, fish and seafood, olive oil.'),
   ('Vegetarian', 'Fruit, vegetables and meat alternatives.')]),
  keyPoints=['Total diet approach: variety over time.', 'Typical (not ideal) choices add 350–450 Calories a day.', 'All three patterns are plant-forward and lower in sodium.'],
  act={'type': 'choice', 'prompt': 'Which pattern features vegetables, fish and seafood, and olive oil?', 'options': [
   ch('DASH', False, 'DASH features fruit, vegetables, low-fat dairy and low sodium.'),
   ch('Mediterranean', True, 'Yes.'),
   ch('Vegetarian', False, 'Vegetarian diets leave out meat and fish.')]}),

 dict(id='l9-b10', title='Water, drinks, caffeine and alcohol',
  highYield='Total water AI: 3.7 L for men and 2.7 L for women. A standard drink has about 13–15 g of alcohol (0.5 oz ethanol); moderation is up to 2 a day for men and 1 for women.',
  teach=[
   'The adequate intake for total water (from drinks and food) is 3.7 L (125 oz) for men and 2.7 L (91 oz) for women. Drinks supply about 80% and food about 20%. Thirst plus drinking with meals is usually enough, though long, hard exercise needs more. There\'s no upper limit, but water toxicity can happen.',
   'Adults drink about 400 Calories a day, mostly from soda, energy and sports drinks, alcohol, milk and juice. Sweet coffee drinks with syrup and whipped cream add a lot. Sugary drinks are linked to metabolic syndrome and fatty liver, and liquid Calories don\'t fill you up the same way. A sample day: water as the main drink (3 to 5 bottles of 12 oz), 3 to 4 cups of unsweetened coffee or tea, two 8-oz glasses of low-fat milk, a small 4-oz glass of 100% juice or a piece of fruit, and no sugary soda.',
   'Caffeinated drinks count toward fluid; they don\'t dehydrate you. Coffee contains compounds that may protect against liver disease, some cancers, Parkinson\'s, diabetes and weight gain. Very high doses can raise heart rate and blood pressure and cause headaches. Alcohol raises the risk of mouth, throat, stomach, liver, pancreas, colon and (in women) breast cancer, pancreatitis and preterm birth, and adds Calories. About 65% of US adults drink. If people drink, moderation means no more than 2 drinks a day for men and 1 for women. A drink is 12 oz regular beer (about 153 Calories), 5 oz wine (about 125) or 1.5 oz spirits.'],
  keyPoints=['Water AI: men 3.7 L, women 2.7 L total.', 'Caffeinated drinks count as fluid.', 'One drink ≈ 13–15 g alcohol ≈ 0.5 oz ethanol.'],
  mnemonic={'cue': '12 · 5 · 1.5', 'explanation': 'One standard drink is 12 oz beer, 5 oz wine or 1.5 oz spirits.'},
  act={'type': 'choice', 'prompt': 'About how many grams of alcohol are in one standard drink?', 'options': [
   ch('5–7 g', False, 'Too low.'),
   ch('13–15 g', True, 'Yes, about 0.5 oz of ethanol.'),
   ch('25–30 g', False, 'That is about two drinks.')]}),

 dict(id='l9-b11', title='Supplements, functional foods and phenolics',
  highYield='About half of adults take supplements. Functional foods give a benefit beyond basic nutrition, and plant phenolics work best eaten as food, not pills.',
  teach=[
   'About half of US adults take a supplement and a third take a multivitamin-mineral. Supplements raised intake of under-eaten nutrients, especially for people with low incomes. A functional food has a health benefit beyond basic nutrition. Conventional foods count (nuts for heart health, cruciferous vegetables for cancer risk). Modified foods are fortified (a nutrient added, like calcium in orange juice or iodine in salt), enriched (nutrients lost in processing put back, like B vitamins and iron in flour) or enhanced (formulated with a bioactive, like margarine with plant sterols). Medical foods are used under a doctor\'s supervision for a disease (like phenylalanine-free formula for PKU). Foods for special dietary use are sold in stores (gluten-free foods, sports drinks, meal replacements).',
   'About 7% of adults use herbal supplements, and the evidence for most is thin. The Office of Dietary Supplements is a reliable source. Phenolic compounds (flavonoids, resveratrol, anthocyanins, coumarins) give plants colour, flavour and aroma, and calm inflammation and oxidative stress. They work together with other nutrients, so food beats pills: hence "eat a rainbow". Herbs, nuts, spices, fruit, cocoa and coffee are among the richest sources.'],
  visual=V('Kinds of functional food', 'tiles', [
   ('Fortified', 'A nutrient added that wasn\'t there, like calcium in orange juice or iodine in salt.'),
   ('Enriched', 'Nutrients lost in processing put back, like B vitamins and iron in flour.'),
   ('Enhanced', 'Made with a bioactive, like margarine with plant sterols.'),
   ('Medical food', 'Prescription only, for a disease, like PKU formula.'),
   ('Special dietary use', 'Sold in stores: gluten-free foods, sports drinks, meal replacements.')]),
  keyPoints=['Supplements helped most for people with low incomes.', 'Medical foods need a doctor\'s supervision.', 'Polyphenols from food work better than synthetic supplements.'],
  act={'type': 'sort', 'prompt': 'Sort each product into its category.', 'categories': ['Fortified', 'Enriched', 'Medical food'], 'items': [
   {'label': 'Calcium-added orange juice', 'category': 0, 'feedback': 'Calcium isn\'t naturally in orange juice, so it is fortified.'},
   {'label': 'White flour with B vitamins and iron added back', 'category': 1, 'feedback': 'Putting back what processing removed is enrichment.'},
   {'label': 'Phenylalanine-free formula for PKU', 'category': 2, 'feedback': 'Medical foods are used under a doctor\'s care.'}]}),

 dict(id='l9-b12', title='Eating competence and hunger cues',
  highYield='The Satter Eating Competence Model aims for eaters who are positive, comfortable and flexible with food, and reliable about getting enough enjoyable, nourishing food. It has four parts: attitudes, food acceptance, regulation and context.',
  teach=[
   'Dietary guidelines focus on lowering disease risk. The Eating Competence Model adds the social and pleasurable side of eating. Its four components are: eating attitudes (interest in food, self-trust, harmony between wants, choices and amounts); food acceptance (enjoyment is the main motivator, and you can eat a less nutritious favourite or settle for a less-liked food when needed); regulation of food intake (eating by hunger and fullness, tolerating some hunger when a good meal is coming, stopping when satisfied, and accepting the weight that results); and eating context (structure, planned meals, and taking time to eat, so grazing isn\'t needed).',
   'Hunger cues run along a scale. Famished brings shakiness, crankiness and urgency, often from food insecurity or strict restraint. Hunger is a tolerable emptiness. Next, hunger goes away, but eating is still rewarding. Satiety, when food stops tasting as good and you feel ready to stop, is the most satisfying end point. Feeling full is pleasant now and then, such as at a celebration. Feeling stuffed is uncomfortable and usually brings regret.'],
  keyPoints=['Four parts: attitudes, acceptance, regulation, context.', 'Satiety is the most rewarding place to stop.', 'Famished hunger often comes from food insecurity or too much restraint.'],
  mnemonic={'cue': 'A-A-R-C', 'explanation': 'Attitudes, Acceptance, Regulation, Context: the four parts of eating competence.'},
  act={'type': 'order', 'prompt': 'Put the hunger and fullness cues in order, from most hungry to most full.', 'items': [
   {'label': 'Famished', 'detail': 'Shaky, cranky, urgent need to eat'},
   {'label': 'Hungry', 'detail': 'Tolerable emptiness'},
   {'label': 'Hunger goes away', 'detail': 'Relief, but still enjoying the food'},
   {'label': 'Satiety', 'detail': 'Ready to stop; food tastes less good'},
   {'label': 'Full', 'detail': 'Pleasant now and then'},
   {'label': 'Stuffed', 'detail': 'Uncomfortable, sluggish'}]}),

 dict(id='l9-b13', title='Physical activity for adults',
  highYield='Adults need at least 150 minutes a week of moderate activity (or 75 vigorous), plus muscle strengthening on 2 or more days. Short bouts count, and more brings more benefit.',
  teach=[
   'Healthy eating plus activity is the main pairing for preventing and managing obesity, heart disease, diabetes, high blood pressure, osteoporosis, several cancers and depression. Activity builds strength, balance and endurance, helps the heart and lungs, mood, thinking and sleep, and lowers blood pressure and cholesterol. Some benefits start right away, and any activity is better than none.',
   'Adults 18 to 64: 150 minutes a week of moderate activity, or 75 minutes of vigorous activity, or a mix, spread through the week; 300 minutes moderate (or 150 vigorous) for extra benefit; and muscle strengthening for all major muscle groups on 2 or more days. A brisk 30-minute walk 5 days a week does it. Use the talk test: if you can talk but not sing, it\'s moderate; if you can only say a few words before pausing for breath, it\'s vigorous. About half of US adults meet the guidelines, and a third did no activity in the past month.',
   'Even without cutting Calories, 150 minutes a week of brisk walking (4 mph) or 75 minutes of jogging (6 mph) reduces total and belly fat. Healthy adults who follow the guidelines don\'t need a special diet for exercise. Hard training changes needs: carbohydrate 6–10 g/kg, protein 1.2–1.7 g/kg, fat 20–35%. Weigh before and after exercise and drink 16–24 oz for every pound lost; dark urine means dehydration. Most ergogenic aids don\'t help and some harm; trainers use a "food first" approach.'],
  visual=V('Moderate or vigorous?', 'tiles', [
   ('Brisk walking', 'Moderate: you can talk but not sing.'),
   ('Raking leaves', 'Moderate.'),
   ('Water aerobics', 'Moderate.'),
   ('Running', 'Vigorous: only a few words between breaths.'),
   ('Swimming laps', 'Vigorous.'),
   ('Jumping rope', 'Vigorous.')]),
  keyPoints=['150 moderate or 75 vigorous minutes a week.', 'Strength training 2+ days a week.', 'Talk test: talk but not sing = moderate.'],
  act={'type': 'sort', 'prompt': 'Sort each activity by intensity.', 'categories': ['Moderate', 'Vigorous'], 'items': [
   {'label': 'Brisk walking', 'category': 0, 'feedback': 'Moderate.'},
   {'label': 'Golf, carrying your bag', 'category': 0, 'feedback': 'Moderate.'},
   {'label': 'Vacuuming', 'category': 0, 'feedback': 'Moderate.'},
   {'label': 'Running', 'category': 1, 'feedback': 'Vigorous.'},
   {'label': 'Basketball', 'category': 1, 'feedback': 'Vigorous.'},
   {'label': 'Hiking with a backpack', 'category': 1, 'feedback': 'Vigorous.'}]}),

 dict(id='l9-b14', title='Community programs and food insecurity',
  highYield='Good programs work at every level: individual counselling, social and environmental supports, and policy. Food insecurity affects over 12% of US households and much more in some groups.',
  teach=[
   'Interventions range from one-on-one education and counselling, to changes in the environment (calorie signs where food is sold, healthier vending, worksite menu rules, community gardens and farmers markets, limits on fast food outlets in low-income areas), to policy (enriching common foods changes intake without any behaviour change). "Sisters Together: Move More, Eat Better" is a model program for African American women. It is culturally relevant and community-based, meets in places like churches and beauty salons, partners with YWCAs, WIC and SNAP, and builds activities around what women said they wanted: more energy, less stress, looking and feeling good. Cooking and tasting classes, walking clubs and buddy systems increased fruit, vegetable and activity levels, and "booster" sessions help keep changes going.',
   'Food insecurity means having trouble providing enough food for all family members at some time in the year because of a lack of money or resources. It affects over 12% of US households, about 36% of households near poverty and about 32% of single women with children. The US poverty threshold was set in the 1960s as the cost of a basic food plan times 3, when food was a third of a household budget. SNAP is the largest food assistance program and increases spending on vegetables, fruit, grains and protein foods. Extension programs, food banks, soup kitchens and Meals on Wheels also help. Food security means steady access to safe, healthy, culturally acceptable food.'],
  keyPoints=['Combine individual, social, organizational and policy changes.', 'Programs work best when built on what the community says it needs.', 'Poverty threshold = food plan cost × 3.'],
  act={'type': 'order', 'prompt': 'Put the steps for starting a Sisters Together program in order.', 'items': [
   {'label': 'Assess needs and choose the audience', 'detail': ''},
   {'label': 'Find community resources and partners', 'detail': ''},
   {'label': 'Set realistic goals', 'detail': ''},
   {'label': 'Work with media to raise awareness', 'detail': ''},
   {'label': 'Choose core activities and events', 'detail': ''},
   {'label': 'Measure success', 'detail': ''}]}),

 dict(id='l9-b15', title='Obesity: why it happens',
  highYield='Obesity is a chronic disease, not just intake over output. In metabolic obesity the body\'s set point shifts higher; in hedonic obesity the reward of food overrides fullness signals.',
  teach=[
   'Fat cells are an active hormone-making organ. When fat builds up in the wrong amount and place, it releases signals that cause low-grade inflammation and insulin resistance. US adult obesity is near 40%, and about 74% of men and 67% of women are overweight or obese. Severe obesity (BMI over 40) is expected to reach 10% by 2030.',
   'Normally, signals like leptin, insulin and gut hormones keep weight near a "set point". In metabolic obesity, the set point itself shifts up because of genes and environment, including early food experiences. In hedonic obesity, the brain\'s reward response to tasty food overrides those signals, so people keep eating above their set point. Many genes raise risk, and epigenetics (diet, activity and exposures, even before birth) affects how they are expressed. That helps explain why some people with obesity are "metabolically healthy" and some normal-weight people are "metabolically obese". Gut microbes send appetite signals to the brain through hormones like ghrelin and peptide YY.',
   'Stress, depression and life changes (starting college, pregnancy) are linked to weight gain. The obesogenic environment is everything that pushes us to eat more and move less: ads, cheap tasty processed food, bigger packages and portions, and technology replacing movement. Obesity raises the risk of heart disease, type 2 diabetes, high blood pressure, fatty liver, sleep apnea, osteoarthritis, GERD, some cancers, infertility and depression, along with stigma, and can shorten life by 6 to 19 years.'],
  visual=V('Two paths to obesity', 'tiles', [
   ('Metabolic obesity', 'The set point moves up, so the body defends a higher weight.'),
   ('Hedonic obesity', 'The reward of food overrides fullness, so weight stays above the set point.'),
   ('Obesogenic environment', 'Ads, cheap tasty food, big portions and less movement.'),
   ('Inflammation', 'Excess fat sends signals that cause low-grade inflammation.')]),
  keyPoints=['Fat tissue is an active endocrine organ.', 'Metabolic = higher set point; hedonic = reward overrides fullness.', 'Obesity can shorten life by 6 to 19 years.'],
  act={'type': 'choice', 'prompt': 'Which describes hedonic obesity?', 'options': [
   ch('The body\'s set point shifts to a higher weight', False, 'That is metabolic obesity.'),
   ch('The pleasure of food overrides the body\'s fullness signals', True, 'Yes. Weight stays above the set point from ongoing overeating.'),
   ch('Weight gain caused only by a thyroid problem', False, 'Not how the book defines it.')]}),

 dict(id='l9-b16', title='Measuring obesity',
  highYield='BMI 25–29.9 is overweight and 30 or more is obese (classes I, II and III). Where fat sits matters more than weight, so measure the waist: in Canada and the US, high risk is 102 cm (40 in) or more for men and 88 cm (35 in) or more for women.',
  teach=[
   'BMI tracks body fat for most people but misleads for athletes and very muscular people, people with large dense bones, people who are dehydrated or swollen, and people with sarcopenic obesity (lost muscle and extra fat). Classes: underweight under 18.5, normal 18.5–24.9, overweight 25–29.9, obesity class I 30–34.9, class II 35–39.9, class III (severe) 40 or more.',
   'Fat sits in three places: under the skin and on the hips and thighs (subcutaneous), packed between the organs (visceral, the "apple" shape), and inside the liver, pancreas, heart and muscle (ectopic). Visceral fat is the riskiest, even at a normal BMI. Measure the waist just above the hip bone, level with the navel, after breathing out, with the tape snug but not tight. Cut-offs differ by ethnicity: about 94/80 cm for Europeans and 90/80 cm for South Asian and Chinese people. Weight gain since young adulthood matters too: gaining even under 5 kg raises risk, and 11 to 19 kg doubles it.',
   'A full assessment covers body measurements, weight and diet history, current eating, activity, lab values, medical history (including stress, depression and eating disorders), social situation, knowledge and readiness to change, ideally in a patient-centred interview.'],
  keyPoints=['BMI misleads for muscular people and sarcopenic obesity.', 'Waist: 102 cm men, 88 cm women (Canada and US).', 'Weight gained since young adulthood is a risk factor too.'],
  act={'type': 'sort', 'prompt': 'Sort each BMI into its class.', 'categories': ['Normal', 'Overweight', 'Obesity class I', 'Class III (severe)'], 'items': [
   {'label': 'BMI 22', 'category': 0, 'feedback': '18.5 to 24.9 is normal.'},
   {'label': 'BMI 27', 'category': 1, 'feedback': '25 to 29.9 is overweight.'},
   {'label': 'BMI 32', 'category': 2, 'feedback': '30 to 34.9 is class I.'},
   {'label': 'BMI 42', 'category': 3, 'feedback': '40 or more is class III.'}]}),

 dict(id='l9-b17', title='Helping adults manage weight',
  highYield='Losing just 5 to 10% of body weight improves health. Aim for ½ to 1 lb a week through a lower-Calorie eating plan, more activity and cognitive behavioural strategies.',
  teach=[
   'A 5 to 10% weight loss brings meaningful drops in metabolic risk. The US Preventive Services Task Force recommends referring everyone with a BMI of 30 or more (and 25–29.9 with a weight-related condition) to a comprehensive program combining diet, activity and behaviour therapy. Goals: prevent more gain, lose weight, keep it off, and prevent complications. A rate of ½ to 1 lb a week (up to 2) needs a daily deficit of about 300 (the book’s figure for ½ lb), 500 for 1 lb, or 1,000 for 2 lb.',
   'The eating plan is lower in Calories but otherwise healthy. Helpful strategies include a menu plan, tracking Calories or fat or carbs, portion control, 4 to 5 meals and snacks including breakfast, and 1 or 2 meal replacements a day. Very-low-energy diets (800 Calories) need medical supervision. Low-fat and low-carb diets both work; choose with the client. Cognitive behavioural therapy (12 to 16 weeks or more) builds skills, uses cognitive restructuring (spotting and replacing unhelpful thoughts) and stimulus control (managing cues to eat). Its 12 parts: realistic goals, a Calorie deficit, a meal plan that fits, skills, problem solving, self-monitoring, cognitive restructuring, stress management, support, regular exercise (30–60 minutes most days), maintenance and long-term habits.',
   'After about six months weight loss slows as metabolism adapts (the "energy gap", about 8 Calories per pound lost). Keeping weight off takes more activity (about 275 minutes a week in one study). It isn\'t true that everyone regains: up to half stay below their starting weight 1 to 5 years later. Successful maintainers keep tracking intake and weight, exercise more, and eat breakfast. Medications add a little extra loss. Bariatric ("metabolic") surgery, for a BMI of 40 or more (or 35 with serious conditions), is the most effective treatment; it restricts the stomach or bypasses part of the small intestine, and needs lifelong follow-up for vitamin and mineral deficiencies.'],
  visual=V('Parts of a successful program', 'hub', [
   ('Realistic goals', '½ to 1 lb a week, and a healthy goal weight.'),
   ('Eating plan', 'Fewer Calories but nutritious, and it fits the client\'s life and culture.'),
   ('Self-monitoring', 'Food, activity and weight records.'),
   ('Cognitive restructuring', 'Spotting and replacing unhelpful thoughts.'),
   ('Stimulus control', 'Managing the cues that lead to eating.'),
   ('Activity', '30–60 minutes most days, aerobic plus strength.'),
   ('Support and maintenance', 'Someone to check in with, and booster sessions.')]),
  keyPoints=['5–10% loss improves health.', 'CBT: cognitive restructuring plus stimulus control.', 'Maintenance needs more activity and ongoing support.'],
  act={'type': 'number', 'prompt': 'To lose 1 lb a week, how many fewer Calories a day are needed?', 'answer': 500, 'tolerance': 0, 'unit': 'Calories', 'explanation': '3,500 Calories ÷ 7 days = 500 Calories a day.'}),

 dict(id='l9-b18', title='Atherosclerosis and heart disease risk',
  highYield='Cardiovascular disease affects the heart, the brain (stroke) and the blood vessels, usually through atherosclerosis: plaque building up in artery walls. Belly fat is a risk factor; fat on the hips and thighs is not.',
  teach=[
   'Cardiovascular disease includes coronary heart disease, stroke and peripheral artery disease in the legs. Plaque starts forming in childhood and grows quietly for decades. It causes trouble when it narrows an artery enough to cause ischemia (too little blood to an area), or when it bursts and a clot forms, causing a heart attack or stroke. Fatty deposits collect over injured artery cells, then fibrous plaques (fat, cholesterol, collagen, muscle and white blood cells) harden and calcify. Inflammation, high homocysteine, belly fat and high glucose and insulin speed it up. Diet and lifestyle can slow it and even partly reverse it.',
   'Men get heart disease earlier; women catch up after menopause. Risk factors include high LDL, high non-HDL and triglycerides, low HDL (under 40), high blood pressure, smoking, diabetes, a family history of early heart disease (father or brother before 55, mother or sister before 65), age (men 45 and over, women 55 and over), BMI over 25 or 30, few vegetables, fruit and whole grains, a diet high in saturated and trans fat, little fish, under 150 minutes of activity a week, and unresolved stress or hostility. HDL takes extra cholesterol to the liver; LDL delivers it to cells, and the small, dense kind is the most damaging.',
   'LDL (mg/dL): under 100 desirable, 130–159 borderline high, 160–189 high, 190+ very high. HDL: under 40 low, 60+ protective. Triglycerides: under 150 desirable, 150–199 borderline, 200–499 high, 500+ very high. Screening starts at age 20 and repeats about every 5 years. People at high risk should see a dietitian.'],
  keyPoints=['CVD = heart, brain and blood vessels.', 'HDL under 40 is a risk factor; 60 or more protects.', 'Belly fat counts as a risk factor; hip and thigh fat does not.'],
  act={'type': 'choice', 'prompt': 'Which is NOT a risk factor for coronary heart disease?', 'options': [
   ch('HDL cholesterol under 40 mg/dL', False, 'Low HDL is a risk factor.'),
   ch('Extra fat on the hips and thighs', True, 'Right. Belly fat is a risk; hip and thigh fat is not.'),
   ch('A father who had heart disease at 50', False, 'Early heart disease in a father or brother before 55 counts.')]}),

 dict(id='l9-b19', title='Eating for heart health',
  highYield='Replace saturated fat with unsaturated fat (not with refined carbs), follow a DASH or Mediterranean pattern, cut sodium, and add plant sterols and viscous fibre. Lifestyle stays the base even when medication is used.',
  teach=[
   'Everyone from young adulthood on should follow a cardio-protective diet: plenty of vegetables, fruit, whole grains and legumes, healthy fats, fish, poultry, nuts and low-fat dairy, with less red meat, sweets and sugary drinks. Swapping saturated fat for polyunsaturated fat lowers LDL and heart disease, but swapping it for carbohydrate does not. The AHA/ACC targets: saturated fat under 7% of Calories (later 5–6%), avoid trans fat, sodium 2,400 mg or ideally 1,500 mg (or at least 1,000 mg less), and for weight loss 1,200–1,500 Calories for women and 1,500–1,800 for men, aiming for at least 3–5% loss. Population steps also help: media campaigns, front-of-package labels, healthy-food subsidies, taxes on unhealthy foods, worksite wellness, and supermarkets close to home.',
   'People at high risk follow Therapeutic Lifestyle Changes (TLC), with counselling and follow-up. Fat can be 30–35% of Calories if saturated fat stays under 7% and is replaced by fish, vegetable oils and olive oil. Plant stanols and sterols, 2–3 g a day in two servings with meals, block cholesterol absorption and lower LDL 7–15%. Viscous fibre, 5–10 g a day (1½ cups of cooked oatmeal has 3 g), lowers LDL 10–15% by trapping bile acids so the liver uses up cholesterol to make more. Statins, which block cholesterol production in the liver, lower LDL by 30 to almost 50% and are used when LDL is 190 or more, or lower if 10-year risk is high or diabetes is present.'],
  visual=V('Tools that lower LDL', 'tiles', [
   ('Swap saturated for unsaturated fat', 'Use fish, vegetable oils and olive oil; keep saturated fat under 7%.'),
   ('Plant stanols and sterols', '2–3 g a day with meals lowers LDL 7–15%.'),
   ('Viscous fibre', '5–10 g a day lowers LDL 10–15%. Oats, barley, beans, apples, citrus.'),
   ('Statins', 'Block cholesterol production in the liver; LDL down 30–50%.')]),
  keyPoints=['Replacing saturated fat with refined carbs doesn\'t help.', 'Stanols/sterols: 2–3 g a day.', 'Viscous fibre: 5–10 g a day.'],
  act={'type': 'number', 'prompt': '1½ cups of cooked oatmeal gives 3 g of viscous fibre. How many cups would give 6 g?', 'answer': 3, 'tolerance': 0, 'unit': 'cups', 'explanation': '6 g ÷ 3 g × 1.5 cups = 3 cups. In practice, mix sources: oats, barley, beans, lentils and fruit.'}),

 dict(id='l9-b20', title='Metabolic syndrome',
  highYield='Metabolic syndrome is diagnosed with any 3 of 5: a large waist, high triglycerides, low HDL, high blood pressure and high fasting glucose. It raises diabetes risk fivefold and heart disease two to four times.',
  teach=[
   'Metabolic syndrome (also called syndrome X) is a cluster of problems in one person that raises the risk of heart disease, stroke and type 2 diabetes. It affects almost a third of US adults, rising from about 10% in the twenties to 50% in the fifties and sixties. Waist size is the fastest-rising part. Because African Americans can have low triglycerides despite high insulin resistance, and South Asians develop it with only a little extra belly fat, some people may be at risk with just two signs.',
   'It comes from belly fat and insulin resistance: cells respond poorly to insulin, so the pancreas makes more, causing hyperinsulinemia. Inactivity and an inflammatory diet (high in Calories and saturated fat, low in whole grains, vegetables and fruit) add to it, as does a family history of diabetes, high blood pressure and early heart disease. It is also linked to fatty liver, kidney disease, sleep apnea, PCOS and dementia. Signs of insulin resistance include darkened skin at the back of the neck (acanthosis nigricans), a "buffalo hump" and a double chin.',
   'Screening starts at 45, or earlier with overweight plus one more risk factor; a tape measure is a cheap first screen. Treatment targets each problem, starting with healthy eating, more activity and weight loss. A Mediterranean pattern helps, and exercise improves blood pressure, cholesterol and insulin sensitivity even without weight loss.'],
  keyPoints=['Any 3 of 5 criteria.', 'Root causes: belly fat and insulin resistance.', 'Exercise helps even without weight loss.'],
  mnemonic={'cue': 'W-T-H-B-G', 'explanation': 'Waist, Triglycerides, HDL, Blood pressure, Glucose: the five things to check.'},
  act={'type': 'choice', 'prompt': 'A woman has a 37-inch waist, triglycerides of 180 mg/dL and HDL of 45 mg/dL. Her blood pressure and glucose are normal. Does she meet the criteria?', 'options': [
   ch('Yes, she has 3 of the 5', True, 'Right. Waist ≥35 in, triglycerides >150 and HDL under 50 (for women) make three.'),
   ch('No, she has only 2', False, 'Check HDL: the cut-off for women is under 50.'),
   ch('No, it needs all 5', False, 'Any 3 of the 5 is enough.')]}),

 dict(id='l9-b21', title='Diabetes',
  highYield='Type 1 is autoimmune (little or no insulin); type 2 is insulin resistance with faulty insulin release, linked to belly fat. Prediabetes (fasting 100–125 mg/dL) turns into type 2 in 5–10 years without action, but losing 7% of weight plus 150 minutes of activity a week cuts that risk by 58%.',
  teach=[
   'Type 1 diabetes (about 6% of cases) is an autoimmune disease that destroys the insulin-making beta cells of the pancreas; insulin injections are needed. Type 2 (about 91%) develops slowly: insulin is there but doesn\'t work well. Fat cells release stored fat into the blood, muscle takes up less glucose, and the liver keeps making glucose. Over 23 million US adults have diagnosed diabetes and over 84 million have prediabetes. The Diabetes Prevention Program showed that losing 7% of body weight and doing 150 minutes of activity a week cut conversion to diabetes by 58%, with benefits lasting over 10 years.',
   'High blood sugar causes frequent urination, thirst, hunger, fatigue, weight loss, blurred vision, infections and slow healing. Over time it damages small vessels (retinopathy in the eyes, nephropathy in the kidneys, neuropathy in the hands and feet) and speeds up atherosclerosis, so heart disease is the top cause of death in people with diabetes. Screen at 45, or earlier with a BMI of 25 or more (23 for Asian Americans) plus a risk factor: a parent or sibling with diabetes, gestational diabetes or a baby over 9 lb, high-risk ethnicity, inactivity, high blood pressure, low HDL or high triglycerides, or PCOS.',
   'Lab values: fasting glucose normal 70–100, prediabetes 100–125, diabetes 126 or more; 2-hour glucose tolerance test under 140 normal, 140–199 prediabetes, 200+ diabetes; A1C under 5.7% normal, 5.7–6.4% prediabetes, 6.5% or more diabetes. A1C reflects average blood sugar over about 3 to 4 months, and the usual treatment goal is under 7%.'],
  keyPoints=['DPP: 7% weight loss + 150 min/week = 58% less diabetes.', 'Fasting 126+ or A1C 6.5%+ = diabetes.', 'Heart disease is the top cause of death in diabetes.'],
  act={'type': 'sort', 'prompt': 'Sort each result.', 'categories': ['Normal', 'Prediabetes', 'Diabetes'], 'items': [
   {'label': 'Fasting glucose 92 mg/dL', 'category': 0, 'feedback': '70–100 is normal.'},
   {'label': 'Fasting glucose 112 mg/dL', 'category': 1, 'feedback': '100–125 is prediabetes.'},
   {'label': 'A1C 6.0%', 'category': 1, 'feedback': '5.7–6.4% is prediabetes.'},
   {'label': 'Fasting glucose 131 mg/dL', 'category': 2, 'feedback': '126 or more is diabetes.'},
   {'label': 'A1C 7.2%', 'category': 2, 'feedback': '6.5% or more is diabetes.'}]}),

 dict(id='l9-b22', title='Managing diabetes day to day',
  highYield='There is no single "diabetes diet". Keep carbohydrate consistent across meals using carb counting (15 g per serving; about 45 g per meal for women and 60 g for men) or the plate method.',
  teach=[
   'Care is patient-centred and team-based (doctor, nurse, dietitian and the person, who is the most important member), with ongoing diabetes self-management education and support (DSMES). Most people aim for an A1C under 7%, and losing 5 to 10% of body weight helps. The dietitian sets a Calorie level and balances food with activity and medication. The plan should respect culture and enjoyment, fit the person\'s literacy, budget and readiness, and focus on overall patterns rather than single foods.',
   'Eating at regular times with steady amounts of carbohydrate smooths out blood sugar. In carb counting, one serving of grain, starchy vegetable, fruit, legumes or milk has about 15 g of carbohydrate. Meals are usually 45 g (3 servings) for women and 60 g (4 servings) for men, and snacks 10 to 30 g. People on insulin can match their dose to the carbs. The plate method is simpler for beginners: on a 9-inch plate, fill half with non-starchy vegetables, a quarter with lean protein and a quarter with a grain or starchy food, plus fruit and a small glass of milk or yogurt on the side. The glycemic index is debated, with small benefits.',
   'Checking blood glucose with a meter shows how food and activity affect it. Daily aerobic plus resistance activity beats occasional hard bouts, and sitting should be broken up for 5 to 15 minutes each hour; people with type 1 may need less insulin or more carbohydrate around exercise. Metformin (less glucose released by the liver) is usually started with lifestyle changes. Other pills raise insulin, improve the response to it, slow carb digestion or increase glucose loss in urine, and some cause weight gain. Insulin is needed in type 1 and in type 2 when A1C is 10% or more. Bitter melon, cinnamon, fenugreek, ginseng and gymnema have weak evidence and can interact with medicines.'],
  keyPoints=['15 g carbohydrate per serving.', 'Plate: ½ vegetables, ¼ protein, ¼ starch.', 'Consistency matters more than one perfect meal.'],
  act={'type': 'number', 'prompt': 'Lunch is 2 slices of bread, an apple and a cup of milk. Each is one carb serving except the bread, which is two. How many grams of carbohydrate is that?', 'answer': 60, 'tolerance': 0, 'unit': 'g', 'explanation': '4 servings × 15 g = 60 g, the typical amount for a man\'s meal.'}),

 dict(id='l9-b23', title='Cancer',
  highYield='Most cancers start in epithelial tissue, the fast-dividing cells that line the skin and organs. Diet can push carcinogenesis forward (alcohol, processed and red meat, excess body fat) or hold it back (vegetables, fruit, whole grains, fibre).',
  teach=[
   'Cancer is a group of diseases in which genes malfunction and cells grow without control. Carcinogenesis has stages: activation, initiation (DNA is damaged by a carcinogen such as free radicals, a toxin, a virus or radiation), promotion (damaged cells divide over a 10 to 30 year lag), progression (uncontrolled growth), invasion and metastasis (spreading), and possibly remission. Most cancers start in epithelial tissue, which lines the skin, lungs, gut, breast, prostate and other organs, because those cells divide often and face the most exposure. Cancer is called preventable (many causes can be changed) and chronic (many people live for years after treatment).',
   'Each year over 1.7 million Americans are diagnosed. Smoking is the biggest cause, but obesity and insulin resistance, too much alcohol and poor diet also matter. Excess fat creates inflammation and a growth-promoting state with more insulin. Risk goes up with alcohol, processed and red meat, salt-preserved foods, sugary drinks, a Western diet, high-dose beta-carotene supplements, aflatoxins, adult weight gain and more body fat. Risk goes down with non-starchy vegetables and fruit, whole grains, fibre, coffee, a Mediterranean pattern, physical activity, and having breastfed.',
   'Prevention guidelines: be as lean as possible without being underweight, be active 30+ minutes a day and sit less, base meals on colourful plants and whole grains, limit energy-dense foods and sugary drinks, avoid salty and processed meats, keep red meat under 18 oz a week, and limit alcohol to 1 drink a day for women and 2 for men. During treatment, nausea, mouth sores, taste changes and anorexia (loss of appetite) are common, and cachexia (major loss of muscle and weight with inflammation) can develop; high-Calorie, high-protein foods and sometimes tube or IV nutrition help. Ginger can ease chemotherapy nausea.'],
  keyPoints=['Initiation → promotion (10–30 years) → progression → spread.', 'Most cancers start in epithelial tissue.', 'Red meat under 18 oz a week; avoid processed meat.'],
  act={'type': 'order', 'prompt': 'Put the stages of carcinogenesis in order.', 'items': [
   {'label': 'Initiation', 'detail': 'A carcinogen damages DNA'},
   {'label': 'Promotion', 'detail': 'Damaged cells divide over 10–30 years'},
   {'label': 'Progression', 'detail': 'Cancer cells grow out of control'},
   {'label': 'Invasion and metastasis', 'detail': 'Cancer spreads to other tissues'}]}),

 dict(id='l9-b24', title='HIV disease',
  highYield='Medicines have turned HIV into a long-term condition. Energy needs rise 9–15%, muscle is lost even when weight is stable, and heart disease and diabetes are now major concerns.',
  teach=[
   'HIV destroys immune cells. In the early latent stage, which can last weeks to 20 years, the body keeps the virus in check. AIDS is the advanced stage, when the immune system can no longer fight off infections or tumours. Antiretroviral (ARV) drugs changed HIV from a wasting, terminal disease to a chronic one, so diabetes, cancer and heart disease are becoming the main causes of death. About 1.1 million Americans live with HIV.',
   'HIV raises resting energy needs by 9 to 15%. Malabsorption, infection and inflammation lead to anemia and protein-energy malnutrition, and lean tissue is lost even when weight is maintained. Supplements restore blood levels of nutrients but don\'t change the viral load. Many people gain weight on ARVs, and obesity rates reach 60 to 70%. ARVs can also cause lipodystrophy, a shift in body fat: fat lost from the arms, legs, face and buttocks, and gained in the belly ("protease paunch"), the back of the neck ("buffalo hump") and the breasts. Newer drugs can cause glucose and bone problems.',
   'Nutrition care is individual: enough Calories to keep a healthy weight (about 17 Calories per lb to maintain, 20 to gain, 25 to reverse weight loss), protein of 100–150 g for men and 80–100 g for women, resistance exercise, a heart-healthy diet, calcium and vitamin D for bone, and meal timing that fits the medicines. In later stages, focus on energy-dense foods and managing nausea, diarrhea, mouth pain and taste changes. Stigma, isolation and food insecurity also need attention.'],
  visual=V('Energy for HIV (per pound of body weight)', 'layers', [
   ('Reverse weight loss: 25 Cal/lb', 'For someone losing weight.'),
   ('Gain weight: 20 Cal/lb', 'For gaining.'),
   ('Maintain: 17 Cal/lb', 'For keeping weight steady.'),
   ('Lose weight: 500–700 Cal/day less', 'For reducing weight.')]),
  keyPoints=['Energy needs up 9–15%.', 'Lipodystrophy: fat moves from the limbs and face to the belly and neck.', 'Protein 100–150 g (men), 80–100 g (women).'],
  act={'type': 'number', 'prompt': 'A man with HIV weighs 150 lb and needs to maintain his weight. About how many Calories a day does he need?', 'answer': 2550, 'tolerance': 0, 'unit': 'Calories', 'explanation': '150 lb × 17 Calories per lb = 2,550 Calories a day.'}),
]

flash = [
 ('Sandwich generation', 'Adults, often in their fifties, caring for children and aging parents at the same time.'),
 ('Peak bone mass', 'Reached by about age 30; slow bone loss starts around 40.'),
 ('Perimenopause', 'About 4 years of falling estrogen before periods stop. Raises heart disease risk.'),
 ('Effects of less estrogen', 'Faster bone loss, more belly fat, higher heart disease risk.'),
 ('Order of fat storage', 'Subcutaneous, then visceral, then ectopic (liver, heart, muscle).'),
 ('Gut dysbiosis', 'Loss of balance between helpful and harmful gut microbes, causing inflammation.'),
 ('Continuum of nutritional health', 'Healthy → altered substrate → nonspecific signs → clinical → chronic → terminal.'),
 ('Share of energy from BMR', '60–75% of daily energy use.'),
 ('Thermic effect of food', 'About 10% of energy needs.'),
 ('Metabolic rate decline', 'About 2.0% per decade (women) and 2.9% (men).'),
 ('Mifflin-St Jeor (women)', '10 × kg + 6.25 × cm − 5 × age − 161.'),
 ('Mifflin-St Jeor (men)', '10 × kg + 6.25 × cm − 5 × age + 5.'),
 ('Calories in 1 lb of fat', 'About 3,500. A 500-Calorie daily deficit loses about 1 lb a week.'),
 ('Quick maintenance estimate', '15 Calories per lb (13 to lose, 17 to gain).'),
 ('AMDR for adults', 'Fat 20–35%, carbohydrate 45–65%, protein 10–35%.'),
 ('% Calories from fat', 'Fat Calories ÷ total Calories × 100.'),
 ('Viscous vs fermentable fibre', 'Viscous (soluble) lowers LDL; fermentable (insoluble) feeds gut bacteria.'),
 ('Water AI', 'Men 3.7 L, women 2.7 L total water a day.'),
 ('Standard drink', '13–15 g alcohol (0.5 oz ethanol): 12 oz beer, 5 oz wine, 1.5 oz spirits.'),
 ('Fortified vs enriched', 'Fortified adds a nutrient that wasn\'t there; enriched replaces what processing removed.'),
 ('Eating Competence Model', 'Attitudes, food acceptance, regulation of intake, eating context.'),
 ('Activity guideline', '150 min moderate or 75 min vigorous a week, plus strength 2+ days.'),
 ('Talk test', 'Talk but not sing = moderate. Only a few words = vigorous.'),
 ('Food insecurity', 'Trouble providing enough food for everyone in the family at some time in the year.'),
 ('Metabolic vs hedonic obesity', 'Metabolic: set point shifts higher. Hedonic: food reward overrides fullness.'),
 ('Obesogenic environment', 'Everything that encourages overeating and too little movement.'),
 ('High-risk waist (Canada/US)', 'Men 102 cm (40 in), women 88 cm (35 in).'),
 ('Meaningful weight loss', '5–10% of body weight.'),
 ('Cognitive restructuring', 'Spotting and replacing unhelpful automatic thoughts.'),
 ('Stimulus control', 'Managing the cues that trigger eating.'),
 ('Areas affected by CVD', 'The heart, the brain (stroke) and the blood vessels.'),
 ('Not a heart disease risk factor', 'Extra fat on the hips and thighs.'),
 ('LDL categories', '<100 desirable, 130–159 borderline, 160–189 high, 190+ very high.'),
 ('Plant stanols and sterols', '2–3 g a day lowers LDL 7–15%.'),
 ('Viscous fibre for LDL', '5–10 g a day lowers LDL 10–15%.'),
 ('Metabolic syndrome', 'Any 3 of: large waist, TG >150, low HDL, BP ≥130/85, fasting glucose ≥110.'),
 ('Diabetes Prevention Program', '7% weight loss + 150 min activity = 58% less diabetes.'),
 ('Diabetes cut-offs', 'Fasting ≥126 mg/dL or A1C ≥6.5%.'),
 ('Carb serving', 'About 15 g. Meals ~45 g (women), ~60 g (men).'),
 ('Plate method', '½ non-starchy vegetables, ¼ lean protein, ¼ starch.'),
 ('Where most cancers start', 'Epithelial tissue.'),
 ('Cachexia', 'Major loss of muscle and weight with inflammation and negative energy balance.'),
 ('Red meat limit for cancer prevention', 'Under 18 oz a week.'),
 ('HIV energy', 'Maintain 17, gain 20, reverse loss 25 Calories per lb.'),
 ('Lipodystrophy', 'Fat redistribution with HIV drugs: loss from limbs and face, gain in belly and neck.'),
]

out = {'lesson': 9, 'book': old['book'],
 'kicker': 'Lesson 9 of your course, built from Chapters 16 and 17 of your Nutrition Through the Life Cycle textbook. Test practice uses checked answers, because there is no official key for this test.',
 'steps': steps, 'flashcards': [{'front': a, 'back': b} for a, b in flash], 'quiz': old['quiz']}
json.dump(out, open(os.path.join(H, 'l9.json'), 'w'), ensure_ascii=False, indent=1)
print('l9', len(steps), 'steps', len(flash), 'cards', len(old['quiz']), 'quiz')
