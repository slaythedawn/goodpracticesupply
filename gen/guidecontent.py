# The nine guides the Learn index has been advertising.
#
# Every one was a card linking to "#". The index is open to search, so it was a
# page inviting Google to index nine promises the site could not keep.
#
# House rules, because this is health-adjacent copy on a site that sells
# consumables and nothing else:
#
#   - Consumables only. Never imply we supply a medicine, a peptide or a
#     hormone, in any form.
#   - Technique is described in terms of the equipment: gauge, length, angle.
#     Never a dose, never a site for a named drug, never a frequency.
#   - The directions that came with the medicine, and the prescriber, come
#     first and are said to come first.
#   - No therapeutic outcome claims.
#   - Australian spelling, Australian rules, no em dashes.
#
# Each guide: slug, title (the h1), meta (the reading time shown on the index),
# blurb (the card body), desc (the search snippet), answer (the one line that
# answers the question the title asks, shown first and quoted by assistants),
# body (sections), faq, related.

A_NOTE = ('General information about the equipment, not medical advice. The '
          'directions that came with your medicine and the person who '
          'prescribed it come first, every time.')

GUIDES = [

{
 'slug': 'needle-numbers-explained',
 'title': 'What the numbers on a needle mean',
 'meta': 'Guide · 6 min',
 'blurb': 'Gauge, length, units on the barrel, and why the scale runs backwards.',
 'desc': ('Gauge, length and the unit scale on a syringe barrel, explained. Why '
          '31G is finer than 27G, what the millimetres measure, and which number '
          'matters for what.'),
 'answer': ('A higher gauge number means a thinner needle. On a label marked '
            '31G × 6 mm, 31G is the gauge and 6 mm is the length. The scale on '
            'the syringe barrel measures the liquid.'),
 'body': [
  ('Gauge is thickness, and bigger means finer', [
   'The number before the G describes the outer diameter. A 31G needle is finer '
   'than 29G, which is finer than 27G, which is finer than 23G.',
   'Wall thickness affects the opening inside the needle. Two needles can have '
   'the same gauge and different inner diameters. The '
   '[needle gauge chart](/learn/needle-gauge-chart) compares both measurements.',
   'Under ISO 6009, the hub colour for a 23G single use hypodermic needle is '
   'deep blue. Some colours repeat. Orange can mean 25G or 34G, so check the '
   'number on the pack. The standard excludes pen needles.',
  ]),
  ('Length is measured in millimetres or inches', [
   'The second number is how long the needle is, given in millimetres for short '
   'needles and sometimes in inches for longer ones. A 4mm pen needle and a '
   '38mm intramuscular needle are doing completely different jobs.',
   'Length decides which layer of tissue the tip reaches. That is a question for '
   'whoever prescribed the medicine, because it depends on the medicine and on '
   'you, not on a rule of thumb from a website.',
  ]),
  ('The units on the barrel measure liquid, not the needle', [
   'A U-100 insulin syringe is graduated in units rather than millilitres. U-100 '
   'means the scale assumes a concentration of one hundred units per millilitre, '
   'so one hundred units fills exactly 1mL and a single unit mark is one '
   'hundredth of a millilitre.',
   'The same unit number represents a different volume on U-100 and U-40 '
   'scales. [Reading a syringe](/learn/reading-a-syringe) explains how to '
   'check the scale and the spacing of the marks on the barrel.',
  ]),
 ],
 'faq': [
  ('Is a higher gauge number a bigger needle?',
   'No, the opposite. A higher number is a finer needle. 31G is finer than 27G.'),
  ('Does a finer needle hurt less?',
   'Gauge describes the outside width. If discomfort is a concern, ask your '
   'prescriber before changing needle size.'),
  ('What does the G stand for?',
   'G stands for gauge. A 25G needle has an outside diameter of about 0.51 mm.'),
  ('Can I use a U-100 syringe for a U-40 product?',
   'No. The graduations assume a different concentration, so the same mark means '
   'a different amount of liquid. Match the syringe to what the vial says.'),
 ],
 'related': ['gauge-comparison', 'reading-a-syringe', 'subcutaneous-technique'],
},

{
 'slug': 'gauge-comparison',
 'title': '29G, 30G or 31G: which should I buy?',
 'meta': 'Guide · 5 min',
 'blurb': 'The trade between comfort and how long you spend drawing up.',
 'desc': ('The practical difference between 29G, 30G and 31G needles: comfort, '
          'how long drawing up takes, and when the thicker one is the better '
          'choice anyway.'),
 'answer': ('All three work. 31G is the most comfortable and the slowest to draw '
            'through, 29G is the quickest to fill and the easiest to feel, and 30G '
            'sits between them. If the liquid is thick or oily, go thicker.'),
 'body': [
  ('What actually changes between them', [
   'Very little, and that is worth saying plainly. All three are fine needles in '
   'the same family, and the difference between them is a fraction of a '
   'millimetre of outer diameter. Nobody is going to get a different result from '
   'their medicine because they chose 30G over 31G.',
   'What does change is comfort and draw time. A 31G needle is the most '
   'comfortable of the three and the slowest to pull liquid through. A 29G fills '
   'noticeably faster and you will feel it more. Whether that trade is worth it '
   'depends on how much you are drawing and how often.',
  ]),
  ('When to go thicker on purpose', [
   'Viscosity is the main reason. A thin watery solution moves through a 31G '
   'without complaint. An oil moves very slowly, sometimes slowly enough that '
   'you give up and squeeze, which is how a plunger gets forced and a dose gets '
   'lost.',
   'The usual answer for anything viscous is to draw up with a wider needle and '
   'swap to a finer one to inject. A drawing-up needle is blunt and wide, which '
   'fills a barrel in seconds rather than a minute, and it cannot be injected '
   'with by accident. It is a second needle per dose and it is worth it.',
   'The other reason is dexterity. Very fine needles bend if they meet '
   'resistance and are fiddly to handle. If you find that frustrating, a 29G is '
   'not a worse choice, it is a different one.',
  ]),
  ('Length matters more than gauge', [
   'If you are trying to decide between these three, you are optimising the '
   'thing that matters least. Length decides which layer of tissue the tip '
   'reaches, and that is a genuine clinical question rather than a comfort '
   'preference.',
   'Australian and international guidance has moved towards shorter needles for '
   'injections under the skin over the last decade, which is why 4mm pen needles '
   'are now standard. Which length suits you is a question for your prescriber.',
   'Once you know the pair you want, the '
   '[syringes and needles](/shop/syringes-needles) range lists every gauge and '
   'length in the range.',
  ]),
 ],
 'faq': [
  ('Is 31G always the best choice?',
   'No. It is the most comfortable and the slowest to draw through. If you are '
   'pulling anything viscous, a wider needle to draw up will save you more '
   'frustration than the finer needle saves you discomfort.'),
  ('Will a finer needle change how the medicine works?',
   'No. The needle delivers the liquid; it does not change it.'),
  ('Can I reuse a needle to save money?',
   'No. They are single use. A used needle is blunter, which hurts more, and '
   'reusing one is how an infection starts. Buying in bulk is the way to make '
   'this cheap.'),
 ],
 'related': ['needle-numbers-explained', 'subcutaneous-technique', 'sharps-disposal-australia'],
},

{
 'slug': 'reading-a-syringe',
 'title': 'Reading a syringe',
 'meta': 'Guide · 8 min',
 'blurb': 'Units, millilitres, where each mark falls, and making sure the two are not confused.',
 'desc': ('Where each mark falls on a syringe barrel. What 0.4mL and 0.5mL look like '
          'on a 1mL syringe, what U-100 means, and how to read the plunger rather '
          'than the tip.'),
 'answer': ('On a 1mL syringe the barrel is usually marked every 0.01mL, with a numbered '
            'line every 0.1mL, so 0.5mL is the halfway mark and 0.4mL is the one below '
            'it. On a U-100 insulin syringe the same barrel is marked in units instead, '
            'where 100 units is 1mL, so 0.4mL reads as 40 units. Read at the flat top of '
            'the rubber stopper, not its pointed tip.'),
 'body': [
  ('Find out which scale you are holding', [
   'Look at the barrel. If the numbers run 10, 20, 30 up to 50 or 100 and the word '
   'units appears, it is an insulin syringe. If they run 0.2, 0.4, 0.6 and so on, or '
   '1, 2, 3, it is marked in millilitres.',
   'The two are not interchangeable and there is no conversion you can do in your head '
   'reliably, because it depends on the concentration of what is in the vial. Read the '
   'vial first, then match the syringe to what it says.',
  ]),
  ('Where the marks fall on a 1mL barrel', [
   'A 1mL syringe is the one most of these questions are about, and on almost every '
   'one the smallest line is 0.01mL. The lines are grouped in tens, with a longer '
   'numbered line every 0.1mL, which gives you ten numbered steps from empty to full.',
   'So the halfway mark is 0.5mL. The one below it is 0.4mL, four numbered lines up '
   'from the tip. Anything ending in five, like 0.25mL or 0.45mL, sits on the fifth '
   'small line past a numbered one, which is the slightly longer line midway between '
   'two numbers on most barrels.',
   'Count the lines on the syringe in your hand before you rely on any of that. Most '
   'makers follow the same pattern and not all of them do, and the barrel is the thing '
   'telling the truth, not a web page.',
  ]),
  ('The same barrel in units, on a U-100 syringe', [
   'U-100 describes the concentration the scale assumes: one hundred units per '
   'millilitre. On a 1mL U-100 syringe the 100 mark and the 1mL mark are the same '
   'place, which makes the arithmetic easy. One unit is 0.01mL, ten units is 0.1mL, '
   'and fifty units is half the barrel.',
   'That is why an insulin syringe exists as a separate thing. At these volumes a '
   'millilitre scale is hard to read and a unit scale is not.',
   'U-40 syringes exist for products at forty units per millilitre, which in Australia '
   'is mostly veterinary. The same mark on a U-40 barrel is a different amount of '
   'liquid, so the two are not interchangeable either. Read the vial before you choose '
   'the syringe.',
  ]),
  ('Reading the plunger, not the tip', [
   'The measurement is taken at the flat top of the rubber stopper inside the barrel, '
   'the face nearest the needle, not at the pointed tip in front of it. The stopper is '
   'a cone and the two ends can be two or three small lines apart, which at these '
   'volumes is a real difference rather than a rounding one.',
   'Hold the syringe upright at eye level rather than looking down at it. Reading a '
   'scale from above shifts where the line appears to sit, and on a 0.01mL graduation '
   'that shift is larger than the amount you are trying to measure.',
   'Half unit syringes exist if you need finer resolution than a whole unit. Whether '
   'you need one is a question for your prescriber, not a preference.',
  ]),
  ('Bigger barrels, and why 6mL is a question about the wrong syringe', [
   'Past 1mL the barrels get coarser, because they have to. A 3mL syringe is usually '
   'marked every 0.1mL, a 5mL every 0.2mL, and a 10mL every 0.2mL with numbers every '
   'millilitre or two. The [needle gauge chart](/learn/needle-gauge-chart) covers the '
   'needle end of the same decision.',
   'This is why looking for 6mL on a syringe and not finding it usually means the '
   'barrel is wrong rather than the number. Six millilitres does not exist on a 1mL or '
   'a 3mL syringe at all. It is a little over halfway up a 10mL barrel.',
   'The same logic places the other volumes people go looking for and cannot find. One '
   'and a half millilitres is halfway up a 3mL barrel, on the numbered line between the '
   '1 and the 2, and a 1mL syringe does not reach it. Two millilitres is two thirds of '
   'the way up that same 3mL barrel, and a little under halfway up a 5mL one. Three '
   'millilitres fills a 3mL syringe to the top, which is the one case where the easiest '
   'mark on the barrel to read is the end of it.',
   'Choose the smallest barrel that holds what you need. Measuring 0.4mL in a 10mL '
   'syringe means reading a volume smaller than two of its smallest lines, and the same '
   '0.4mL in a 1mL syringe sits on a numbered mark. The barrel decides how precisely '
   'you can read it, which is the whole reason there is more than one size.',
  ]),
 ],
 'table': ('A 1mL barrel, both ways',
           ['Millilitres', 'Units on a U-100 syringe', 'Where it sits on the barrel'],
           [['0.05mL', '5 units', 'halfway to the first numbered line'],
            ['0.1mL', '10 units', 'the first numbered line'],
            ['0.2mL', '20 units', 'the second numbered line'],
            ['0.25mL', '25 units', 'midway between the second and third'],
            ['0.3mL', '30 units', 'the third numbered line'],
            ['0.4mL', '40 units', 'the fourth numbered line'],
            ['0.5mL', '50 units', 'halfway up the barrel'],
            ['0.6mL', '60 units', 'the sixth numbered line'],
            ['0.75mL', '75 units', 'midway between the seventh and eighth'],
            ['0.8mL', '80 units', 'the eighth numbered line'],
            ['1mL', '100 units', 'the last line, a full barrel']]),
 'faq': [
  ('How many units are in a millilitre?',
   'On a U-100 syringe, one hundred. That is what the U-100 means. On a U-40 syringe it '
   'is forty, so the same mark is a different amount of liquid.'),
  ('What is 0.4mL on a syringe?',
   'On a 1mL barrel it is the fourth numbered line up from the tip, a little under half '
   'the barrel. On a U-100 insulin syringe the same place reads 40 units.'),
  ('Where is 0.5mL on a 1mL syringe?',
   'Exactly halfway. It is the easiest mark on the barrel to find, which is why it is '
   'worth using as the landmark you count from.'),
  ('Where is 2mL on a syringe?',
   'It depends which barrel you are holding. On a 3mL syringe it is two thirds of the '
   'way up, on the second numbered line. On a 5mL syringe it sits a little under '
   'halfway. It is not a mark on a 1mL syringe at all.'),
  ('What does 1.5mL look like on a syringe?',
   'Halfway up a 3mL barrel, on the line between the 1 and the 2. A 1mL syringe does '
   'not reach it, so if you cannot find the mark you are almost certainly holding a '
   'barrel that is too small for it.'),
  ('Why can I not find 6mL on my syringe?',
   'Because the barrel is almost certainly too small for it. Six millilitres is not a '
   'mark on a 1mL or a 3mL syringe. You want a 10mL barrel, where it sits a little over '
   'halfway.'),
  ('Why do insulin syringes have a fixed needle?',
   'Because a detachable needle holds a small amount of liquid in its hub, and at unit '
   'volumes that dead space is a meaningful share of what you drew up. A fixed needle '
   'has almost none.'),
  ('Where exactly do I read the measurement?',
   'At the flat top of the rubber stopper, the face closest to the needle. Not the '
   'pointed tip in front of it, and not from an angle.'),
 ],
 'related': ['needle-numbers-explained', 'reconstitution-basics', 'gauge-comparison'],
},

{
 'slug': 'first-injection',
 'title': 'Your first injection, step by step',
 'meta': 'Guide · 8 min',
 'blurb': 'Before, drawing up, injecting, and what to do afterwards.',
 'desc': ('What to have ready before a first self-injection and how the '
          'equipment works. General information about the consumables, not '
          'instruction for any medicine.'),
 'answer': ('Have your medicine, the right syringe or pen needle, alcohol swabs '
            'and a sharps container on a clean surface before you start. The '
            'technique itself, including where and how much, comes from whoever '
            'prescribed it.'),
 'body': [
  ('What this page is and is not', [
   'This describes the equipment and the order things happen in. It does not '
   'tell you where to inject, how much, or how often, because those depend '
   'entirely on the medicine and on you, and they come from the person who '
   'prescribed it and from the leaflet in the box.',
   'If you have been handed a script and nobody walked you through the '
   'practical side, that is worth a phone call to the prescribing clinic or a '
   'pharmacist. Most will talk you through it, and many will do it in person '
   'the first time. It is a normal thing to ask for.',
  ]),
  ('Before you start', [
   'Clear a surface and wash your hands properly. Lay out what you need so you '
   'are not hunting for something mid way: the medicine, the syringe or pen '
   'needle, an alcohol swab, something clean to hold over the site afterwards, '
   'and the sharps container open and within reach.',
   'Check the medicine. Look at the expiry, look at the liquid, and read the '
   'label to confirm it is what you think it is and at the concentration you '
   'think it is. If it looks cloudy when it should be clear, or has anything '
   'floating in it, do not use it.',
   'Let it come to room temperature if it has been refrigerated and the '
   'directions say to. Cold liquid stings more going in. How long that takes is '
   'on the leaflet.',
  ]),
  ('Drawing up, if you are using a syringe', [
   'Swab the rubber stopper on the vial and let it dry before the needle goes '
   'through it.',
   'Draw air into the syringe to match the volume you are taking out, push it '
   'into the vial, then invert and draw. The air replaces the liquid you remove '
   'and stops a vacuum forming, which is what makes a vial fight you.',
   'Tap the barrel to bring bubbles to the top and push them back into the '
   'vial. A small bubble in a subcutaneous injection is not the emergency the '
   'internet suggests, but it does mean you have less liquid than the scale '
   'says, which is the real reason to clear it.',
   'If the liquid is thick, draw up with a wider blunt needle and swap to a '
   'finer one to inject. Never inject with a drawing-up needle.',
  ]),
  ('Afterwards', [
   'The needle goes straight into the sharps container, immediately, without '
   'recapping it. Recapping is when most needlestick injuries happen. This is '
   'the one part of the process where the advice is the same for everyone.',
   'A spot of blood is common and not a problem. Hold something clean over it '
   'rather than rubbing. If a site is hot, swollen, increasingly painful over '
   'the following days, or you feel unwell, that is a call to your prescriber '
   'rather than a thing to wait out.',
   'Write down what you did and when, at least for the first few. It is much '
   'easier to have a useful conversation with your prescriber when you can '
   'answer questions about what actually happened.',
   'If the packaging numbers were the confusing part, '
   '[what the numbers on a needle mean](/learn/needle-numbers-explained) goes '
   'through gauge, length and the unit scale on the barrel.',
  ]),
 ],
 'faq': [
  ('Do I need to swab my skin first?',
   'Advice varies and depends on the setting and the medicine. Follow what your '
   'prescriber told you. If you do swab, let it dry before the needle goes in.'),
  ('What if I see a small air bubble?',
   'For an injection under the skin it is not dangerous, but it means you have '
   'less liquid than the scale shows. Tap it to the top and push it back into '
   'the vial before you measure.'),
  ('Is it normal to bleed a little?',
   'Yes. Hold something clean over the spot rather than rubbing it.'),
  ('Can I put the cap back on the needle before binning it?',
   'No. Recapping is when most needlestick injuries happen. Straight into the '
   'sharps container.'),
 ],
 'related': ['subcutaneous-technique', 'sharps-disposal-australia', 'reading-a-syringe'],
},

{
 'slug': 'subcutaneous-technique',
 'title': 'Injecting under the skin',
 'meta': 'Guide · 6 min',
 'blurb': 'Angle, pinching the skin, and why short needles changed the advice.',
 'desc': ('What subcutaneous means, why guidance moved to shorter needles, and '
          'what the angle and the skin pinch are for. Equipment information, not '
          'advice.'),
 'answer': ('Subcutaneous means into the fat layer under the skin rather than into '
            'muscle. Modern short needles usually go straight in at ninety degrees '
            'without a pinch, which is why guidance changed. Your prescriber sets '
            'the site and the length.'),
 'body': [
  ('What the layer is', [
   'Under the skin and above the muscle there is a layer of fat. A subcutaneous '
   'injection puts the medicine there, where it is absorbed more slowly and more '
   'steadily than it would be from muscle.',
   'How thick that layer is varies enormously between people and between sites '
   'on the same person. That is the whole reason needle length is a clinical '
   'decision rather than a preference.',
  ]),
  ('Why the advice about angles changed', [
   'The old instruction to pinch a fold of skin and go in at forty five degrees '
   'came from an era of longer needles. With a 12mm or 13mm needle, going '
   'straight in risked reaching muscle on a lean person, so you lifted the fat '
   'away from the muscle first and came in shallow.',
   'Short needles removed the problem. A 4mm pen needle is shorter than the '
   'distance to muscle at the usual sites on almost everyone, so it goes '
   'straight in at ninety degrees and the pinch becomes unnecessary. This is why '
   'diabetes guidance in Australia and internationally moved to the shortest '
   'available needle.',
   'If you are using a longer needle, the older technique may still apply. '
   'Which applies to you depends on the needle you have and on your build, and '
   'it is a question for your prescriber rather than a rule you can take off a '
   'page.',
  ]),
  ('Rotating sites', [
   'Injecting into the same spot repeatedly changes the tissue there. It can '
   'become lumpy or hardened, and tissue in that state absorbs unpredictably, '
   'which makes the medicine itself less consistent.',
   'The fix is to move. Work systematically rather than randomly, so you can '
   'actually remember where you have been, and give each area time before you '
   'come back to it. Which areas are available to you is part of what your '
   'prescriber should have set out.',
   'Feel the area before you inject. If it is lumpy, hard, bruised or sore, use '
   'somewhere else and mention it at your next appointment.',
   'The gauge and the length are the two numbers that decide how this feels, and '
   '[what the numbers on a needle mean](/learn/needle-numbers-explained) explains '
   'why the gauge scale runs backwards.',
  ]),
 ],
 'faq': [
  ('Do I still need to pinch the skin?',
   'With a short needle, usually not. With a longer one it may still apply. It '
   'depends on the needle and on you, so follow what your prescriber told you.'),
  ('What angle should I use?',
   'Short needles generally go straight in at ninety degrees. Longer needles may '
   'call for a shallower angle. The needle you have determines the answer.'),
  ('Why does the same dose feel different in different spots?',
   'Because the fat layer is not the same thickness everywhere, and tissue that '
   'has been injected repeatedly absorbs differently. That is what rotating is '
   'for.'),
 ],
 'related': ['intramuscular-technique', 'gauge-comparison', 'first-injection'],
},

{
 'slug': 'intramuscular-technique',
 'title': 'Injecting into muscle',
 'meta': 'Guide · 7 min',
 'blurb': 'Drawing up with one needle and injecting with another.',
 'desc': ('Why intramuscular injections use two needles, what the gauges and '
          'lengths are for, and why the drawing-up needle never goes into '
          'anyone.'),
 'answer': ('An intramuscular injection goes through the fat into the muscle, so it '
            'needs a longer needle than a subcutaneous one. Draw up with a wide '
            'blunt needle and swap to a sharp one to inject. The site, the length '
            'and the dose come from your prescriber.'),
 'body': [
  ('Why there are two needles', [
   'Intramuscular injections are usually oils or thicker solutions, and they go '
   'into a vial with a rubber stopper. Both of those argue for a different '
   'needle at each stage.',
   'Drawing up through a fine needle is slow, and doing it repeatedly through a '
   'rubber stopper blunts the tip and cores small pieces of rubber into the '
   'vial. A drawing-up needle is wide and usually blunt, so it fills the barrel '
   'quickly and cannot be injected with by accident. Some are sharp fill '
   'needles for going through a stopper, which is a different thing again.',
   'You then swap to a sharp needle of the right gauge and length to inject. '
   'One vial, two needles, both into the sharps container afterwards.',
  ]),
  ('What the length is doing', [
   'A subcutaneous needle is short on purpose so it stops in the fat. An '
   'intramuscular needle has to pass through that fat and reach the muscle '
   'underneath, so it is longer. Common lengths run from about 25mm to 38mm.',
   'How much fat the needle has to cross varies between people and between '
   'sites, which is exactly why the length is chosen for you rather than picked '
   'off a shelf. Too short and the medicine lands in fat, where an oil in '
   'particular absorbs badly and can sit as a painful lump. Too long is its own '
   'problem.',
   'This is not a judgement you should make from a website, and we are not '
   'going to pretend otherwise. Your prescriber picks it.',
  ]),
  ('Practical notes on the equipment', [
   'Luer-lock rather than luer-slip for anything viscous. A slip tip is a push '
   'fit, and pushing a thick oil generates enough pressure to separate the '
   'needle from the barrel. A lock screws on and cannot.',
   'Warming an oil in your hands for a minute makes it noticeably easier to '
   'push. Do not heat it any other way.',
   'Draw slowly. Pulling hard on a small syringe against a thick liquid is how '
   'you get a barrel full of bubbles that then take longer to clear than the '
   'slow draw would have taken.',
   'If the gauge and length numbers are not yet second nature, '
   '[what the numbers on a needle mean](/learn/needle-numbers-explained) covers '
   'them, and the [syringes and needles](/shop/syringes-needles) range lists '
   'what each one lists.',
  ]),
 ],
 'faq': [
  ('Can I inject with the drawing-up needle?',
   'No. Blunt fill needles are not sharp enough and the wide bore is '
   'unnecessarily traumatic. They also go blunter still after a stopper.'),
  ('Why luer-lock and not luer-slip?',
   'A slip tip can separate under pressure, and a thick oil generates plenty of '
   'it. A lock screws on.'),
  ('How do I know what length I need?',
   'From your prescriber. It depends on the site and on your build, and it is '
   'not something to estimate.'),
  ('Why is my oil so slow to draw?',
   'Viscosity and a narrow needle. Draw up with a wider blunt needle, and warm '
   'the vial in your hands for a minute first.'),
 ],
 'related': ['subcutaneous-technique', 'gauge-comparison', 'sharps-disposal-australia'],
},

{
 'slug': 'reconstitution-basics',
 'title': 'Mixing a powder with sterile water',
 'meta': 'Guide · 8 min',
 'blurb': 'How much to add, how to avoid contaminating the bottle, how long it keeps.',
 'desc': ('What bacteriostatic water is, why the volume you add sets the '
          'concentration, and how to keep a multi-use vial clean. Our range is '
          'equipment only.'),
 'answer': ('Reconstituting means adding sterile liquid to a powder to dissolve it. '
            'The volume you add decides the concentration, so it decides what every '
            'mark on the syringe is worth afterwards. Use the volume your '
            'prescriber specified.'),
 'body': [
  ('What we do and do not supply', [
   'Our range is the equipment: vial adapters, drawing-up needles, syringes and '
   'swabs. Water for injection is a medicine and comes from your pharmacy, as the '
   'compound does. We are not going to tell you what to put in the vial or how '
   'much of it to use.',
   'This page is about the equipment and the arithmetic. Everything specific to '
   'a compound comes from whoever is managing your treatment.',
  ]),
  ('Bacteriostatic water and sterile water are different', [
   'Sterile water for injection is exactly that and nothing else. Once you '
   'pierce the stopper it is a single use product, because there is nothing in '
   'it to stop bacteria growing.',
   'Bacteriostatic water contains benzyl alcohol, usually around nine tenths of '
   'a per cent, which inhibits bacterial growth and allows a vial to be entered '
   'more than once over a period of days. That is what makes a multi-dose vial '
   'practical.',
   'Benzyl alcohol is not suitable for everyone, and which diluent is right is '
   'part of the prescribing decision rather than a preference.',
  ]),
  ('The volume you add sets the concentration', [
   'This is the part people get wrong. The powder is a fixed amount. The liquid '
   'you add is what changes, and it determines how much powder ends up in each '
   'unit on the syringe.',
   'Put simply: add twice as much water and every mark on the barrel is worth '
   'half as much. Nothing about the powder changed. Which is why the volume has '
   'to be the one you were told to use, and why writing it on the vial matters.',
   'Our reconstitution calculator does the arithmetic if you have the strength '
   'and the volume. It does not tell you what either of them should be.',
  ]),
  ('What the benzyl alcohol is actually doing', [
   'Bacteriostatic water is sterile water with roughly 0.9 per cent benzyl '
   'alcohol in it, and bacteriostatic is the precise word: it inhibits bacterial '
   'growth rather than killing what is already there. It is a preservative, not a '
   'steriliser, and it is the entire difference between the two products.',
   'That preservative is why a vial can be entered more than once. Sterile water '
   'for injection has nothing in it to stop something growing, so the moment the '
   'stopper is punctured the clock is short and the vial is a single use item in '
   'practice whatever its volume.',
   'Both are the liquid a powder is dissolved in. In Australia water for '
   'injection is on the register as a medicine, so it comes from a pharmacy.',
  ]),
  ('Vial sizes, and how long an opened one is good for', [
   'Bacteriostatic water is commonly sold in 10mL, 20mL and 30mL glass vials. The '
   'size to buy is the one you will finish, because the useful life of an opened '
   'vial is set by the date on it and by how many times it has been entered, not '
   'by how much is left in it.',
   'Read the vial for that figure rather than a general rule, and it is usually '
   'shorter than people assume. Write the date you first punctured it on the '
   'label, because that is the number you will want later and will not remember.',
   'Store it as the carton says, which for these is room temperature and out of '
   'light. [Storing supplies](/learn/storing-supplies) covers the rest of the '
   'drawer, and a vial that has spent an afternoon in a hot car is not the vial '
   'you think it is.',
  ]),
  ('Keeping the vial clean', [
   'Swab the stopper before every entry and let it dry. Every time, not just the '
   'first.',
   'Add the water slowly, down the inside wall of the vial rather than straight '
   'onto the powder. Then swirl or roll it gently until it dissolves. Do not '
   'shake it. Many of these compounds are fragile and shaking is what foams and '
   'damages them.',
   'A vial adapter seats once in the stopper and gives you a clean luer port to '
   'work through, which means you are not pushing a needle through the same '
   'piece of rubber over and over. On a vial you will enter many times it pays '
   'for itself in coring alone.',
   'Label it. Date, what is in it, and the volume you added. In a month you will '
   'not remember, and guessing is not an option.',
   'Two needles make this easier than one: a wide blunt one to draw with and a '
   'fine one to inject with. Both are in '
   '[syringes and needles](/shop/syringes-needles), alongside the '
   '[swabs](/shop/diluents-swabs) that go with them.',
  ]),
 ],
 # A comparison of the three diluents rather than a dilution table. The searches
 # behind this page are "what is bacteriostatic water" and "bacteriostatic water
 # vs sterile water", which are questions about the liquid, and the liquid is the
 # part people ask about. The business does not supply it: the register entries
 # read on 14 December 2026 class water for injection as a medicine. What it gets
 # mixed with is not on this page by design.
 'table': ('The three of them side by side',
           ['', 'Bacteriostatic water', 'Sterile water for injection',
            'Sodium chloride 0.9%'],
           [['What is in it', 'Sterile water plus about 0.9% benzyl alcohol',
             'Sterile water, nothing else', 'Sterile water plus 0.9% salt'],
            ['Preservative', 'Yes, benzyl alcohol', 'None', 'None'],
            ['Entries per vial', 'More than one, within the date on the label',
             'One in practice', 'One in practice'],
            ['Common sizes', '10mL, 20mL, 30mL glass', '10mL, 20mL',
             '10mL ampoule, 30mL sachet'],
            ['Usual job', 'A diluent you come back to',
             'A diluent used once', 'Cleaning and irrigation'],
            ['Where it comes from', 'A pharmacy', 'A pharmacy',
             'A pharmacy, or a supplier for irrigation sachets']]),

 'faq': [
  ('How much water should I add?',
   'The volume your prescriber specified. It sets the concentration, so it '
   'changes what every mark on the syringe means.'),
  ('What is bacteriostatic water?',
   'Sterile water with about 0.9 per cent benzyl alcohol added as a preservative. '
   'The preservative inhibits bacterial growth, which is what lets a vial be '
   'entered more than once. It is a diluent, and it comes from a pharmacy.'),
  ('How long does an opened vial last?',
   'The date on the label governs it, and it is usually shorter than people '
   'expect. Write the date you first punctured it on the vial.'),
  ('Can I use tap water or saline?',
   'No to tap water, ever. Sodium chloride for injection is a diluent for some '
   'products and not others. Use what the directions specify.'),
  ('How long does it keep once mixed?',
   'That depends on the compound and the diluent, and it is on the directions '
   'that came with it. Bacteriostatic water allows repeated entry over a period; '
   'sterile water does not.'),
  ('Why should I not shake it?',
   'Many of these compounds are fragile. Shaking foams the solution and can '
   'damage them. Swirl or roll gently instead.'),
 ],
 'related': ['reading-a-syringe', 'storing-supplies', 'needle-numbers-explained'],
},

{
 # Rewritten on 4 December 2026 against the council and state pages read for the
 # directory on 2 December. The earlier version said no state allows a sealed
 # container in a household bin and that no collection point takes a plastic
 # bottle. Queensland Health and several council pages say otherwise, and the
 # directory quotes them, so this page now says what those pages say.
 #
 # Keep the live count of verified answers in the directory, where it is
 # generated from the regional data. Local services change independently.
 'slug': 'sharps-disposal-australia',
 'title': 'Sharps disposal near you, state by state',
 'meta': 'Guide · 8 min',
 'blurb': 'Where a full container goes, what each state says about the household bin, and how to find the answer for your own council.',
 'desc': ('Where to take a full sharps container near you: council counters, '
          'pharmacies, hospitals and public bins, what each state says, and how to '
          'find your council’s answer.'),
 'answer': ('Check your council’s waste page for a local sharps collection point. '
            'Options can include a council service centre, a waste facility, a '
            'participating pharmacy, a hospital or a community sharps bin. '
            'Our directory covers 145 councils across nine regions, plus the ACT.'),
 'body': [
  ('Sharps disposal near you: where to look first', [
   'Start with the [council finder](/directory). If your area is outside the directory, '
   'search your council’s website for “sharps” or “needle disposal” and read its waste page.',
   'The directory links to council sources for nine regions. It covers '
   '[Sydney](/directory/sharps-disposal-sydney), 33 councils, '
   '[Melbourne](/directory/sharps-disposal-melbourne), 31 councils, '
   '[Brisbane and South East Queensland](/directory/sharps-disposal-brisbane), 12 '
   'councils, [Perth](/directory/sharps-disposal-perth), 31 councils, '
   '[Adelaide](/directory/sharps-disposal-adelaide), 19 councils, '
   '[Hobart](/directory/sharps-disposal-hobart), 6 councils, '
   '[Newcastle and the Hunter](/directory/sharps-disposal-newcastle), 6 councils, '
   '[Geelong](/directory/sharps-disposal-geelong), 4 councils, and '
   '[Darwin](/directory/sharps-disposal-darwin), 3 councils. '
   '[Canberra](/directory/sharps-disposal-canberra) has a single page, because the '
   'ACT has no councils. Each list says the day it was checked.',
   'Some councils publish no clear advice about household sharps. If the directory '
   'has no confirmed answer for your area, ring the council or ask your pharmacy '
   'which local services take a full container.',
   'Sharps containers are in our range. We are not a collection service and we do '
   'not take full containers back, so the routes below are the ones that apply.',
  ]),
  ('Where a full container goes', [
   'Four kinds of place take them. Which ones exist near you depends on the council.',
   'Council service centres and waste facilities. Many Melbourne councils direct '
   'residents to a council counter. Some swap a full container for an empty one. In South East '
   'Queensland it is more often a council waste facility.',
   'Participating pharmacies. Many Sydney council pages name them. '
   'Participation is voluntary, and some council '
   'pages say a pharmacy can accept only a medical grade sharps container. Ring '
   'before you make the trip.',
   'Public hospitals and community health centres. Some councils in Sydney and '
   'South East Queensland list these services. '
   'Needle and syringe program outlets take containers in some areas too.',
   'Public sharps bins. Some councils fix bins in public toilets and other places. '
   'Some are there for a syringe found in a park. Others are community sharps bins '
   'that take a sealed household container. The council page says which.',
   'Some councils direct residents to other services instead of taking sharps themselves.',
  ]),
  ('The container', [
   'A purpose-made sharps container is '
   'rigid and puncture resistant, with a lid that closes for good and a fill line. '
   'Seal it at the line, which is usually about three quarters full, and do not press '
   'the contents down to make room.',
   'A household container is a different matter, and councils do not agree about it. '
   'Some council pages accept a rigid, puncture-resistant plastic container with a '
   'screw-top lid, such as an empty laundry liquid bottle. Others take only an '
   'approved sharps container. Several rule out glass by name. If you are not using '
   'a purpose-made container, read your council page before you carry it anywhere.',
   'Official pages do not all name the same standard for the container. The '
   'Victorian Department of Health names AS 4031 and AS/NZS 4261. The Tasmanian '
   'tattooing guidelines issued in 2026 name AS 23907:2023. Others say only that a '
   'container should meet the relevant Australian Standard. '
   '[Sharps and clinical waste rules by state](/directory/sharps-rules-by-state) '
   'links to each of those pages.',
   'NSW Health’s community sharps guidance advises against recapping, bending '
   'or breaking needles.',
  ]),
  ('Can a sharps container go in the household bin?', [
   'Loose sharps never go in a household bin, and nothing sharp goes in the '
   'recycling or the green waste. No council or state page we read allows either.',
   'A sealed container in the general waste bin is where the answers split. It is '
   'the reason to read your own council’s page rather than a general guide, this '
   'one included.',
   'South Australia prohibits it. SA Health says the disposal of medical sharps in '
   'household waste and recycling bins is prohibited under the state’s waste '
   'policy. See the [Adelaide directory](/directory/sharps-disposal-adelaide) for local options.',
   'Queensland allows it in places. Queensland Health says that in some council '
   'areas used sharps can legally be placed in a household rubbish bin if they are '
   'sealed inside an appropriate disposal container, and tells residents to check '
   'with their council first. See the [South East Queensland directory](/directory/sharps-disposal-brisbane).',
   'Western Australia is mixed. The state health department’s page allows a sealed, '
   'rigid container in the domestic rubbish bin for a needle found in the community '
   'when nothing else is possible. For household sharps, check the '
   '[Perth directory](/directory/sharps-disposal-perth) for your council’s instructions.',
   'In [Sydney](/directory/sharps-disposal-sydney) and [Melbourne](/directory/sharps-disposal-melbourne), '
   'most council pages direct residents to a collection point.',
   'Where your council offers a collection point, that is the route its page is '
   'asking you to use.',
  ]),
  ('What differs by state', [
   'New South Wales. Arrangements are made council by council. Sydney councils '
   'mostly rely on participating pharmacies, with public hospitals, community '
   'health centres and community sharps bins alongside them.',
   'Victoria. Almost entirely a council service. Greater Melbourne has 31 councils. '
   'Most run a counter that takes full containers, and who can use it and which '
   'containers it accepts change from one council to the next.',
   'Queensland. Hospitals, council waste facilities and public sharps bins, and in '
   'some council areas the general waste bin for a sealed container. Queensland '
   'Health says to check with the council.',
   'South Australia. Household waste and recycling bins are prohibited for medical '
   'sharps. Some Adelaide councils take sharps themselves and others name '
   'chemists or health services.',
   'Western Australia. Greater Perth council pages list options including a '
   'pharmacy, a waste facility, a hospital or the council office. The state health '
   'department says most pharmacies and health services do not take used needles '
   'and syringes back, so ask before you take a container in.',
   'For Tasmania and the Northern Territory, see the local lists for '
   '[Hobart](/directory/sharps-disposal-hobart) and [Darwin](/directory/sharps-disposal-darwin). '
   'The [Canberra directory](/directory/sharps-disposal-canberra) covers the ACT.',
  ]),
  ('If the sharps come from a business', [
   'Council counters and pharmacy schemes are for households. Some '
   'Melbourne council pages say businesses or commercial quantities are '
   'excluded, and several tell a business to use a private contractor. Queensland '
   'Health says a service or business that generates sharps must have an '
   'arrangement with a commercial waste service provider, and gives cosmetic '
   'injectable clinics and massage clinics as examples.',
   'For a clinic, a studio or any other business, we list '
   '[clinical waste collectors](/directory/clinical-waste-collectors) and the '
   '[state pages on sharps and clinical waste](/directory/sharps-rules-by-state).',
  ]),
  ('Travelling with sharps', [
   'Several airlines ask passengers to request a sharps container from the cabin '
   'crew. [Flying with needles](/directory/flying-with-needles) links to each '
   'airline’s guidance on carrying needles and disposing of them on board.',
  ]),
 ],
 # A table rather than another paragraph, because the searches this page is
 # shown for are state and city variants: sharps container disposal nsw, sharps
 # container disposal qld, where to dispose of sharps containers brisbane. A row
 # answers that shape better than a sentence does.
 #
 # No addresses and no opening hours. Link to the current regional lists above.
 'table': ('What the pages say, by state',
           ['State or territory', 'What its pages say', 'Where to start'],
           [['NSW', 'Council by council. Sydney councils mostly name participating '
                    'pharmacies, then hospitals and community health centres',
             'Your council waste page, or our Sydney list'],
            ['VIC', 'Council by council. Most Melbourne councils take full '
                    'containers at a service centre',
             'Your council waste page, or our Melbourne list'],
            ['QLD', 'Hospitals, council waste facilities and public sharps bins. '
                    'Some council areas allow a sealed container in the general '
                    'waste bin',
             'Your council, as Queensland Health advises, or our South East '
             'Queensland list'],
            ['SA', 'Household waste and recycling bins are prohibited for medical '
                   'sharps. Collection options vary by council',
             'Your council, or our Adelaide list'],
            ['WA', 'Collection points vary by council',
             'Your council, or our Perth list'],
            ['TAS, NT', 'Check local council services', 'Our Hobart and Darwin lists'],
            ['ACT', 'The territory provides local guidance', 'Our Canberra list']]),
 'faq': [
  ('Where is the nearest sharps disposal to me?',
   'Search the directory by suburb or postcode for your council. Check its waste '
   'page or ring the council to confirm where you can take a full container.'),
  ('Can I put a sharps container in the wheelie bin?',
   'It depends on where you live. South Australia prohibits it. Queensland Health '
   'says some council areas allow a sealed container in the household rubbish bin, '
   'and tells residents to check with their council first. Most Sydney and Melbourne '
   'council pages we read send sharps to a collection point instead. Loose sharps '
   'never go in a household bin, and nothing sharp goes in the recycling or the '
   'green waste.'),
  ('Can I use a hard plastic bottle instead?',
   'Some councils accept a rigid, puncture-resistant plastic container with a '
   'screw-top lid, and some accept only an approved sharps container. '
   'Check your council’s requirements first. Never use glass.'),
  ('Do pharmacies take full containers?',
   'Many do and many do not, because participation is voluntary rather than required. '
   'Many Sydney councils list participating pharmacies. '
   'Ring first. A pharmacy that does not accept them can usually tell you which '
   'nearby one does.'),
  ('Where do I dispose of a full sharps container?',
   'At a council counter or waste facility, a participating pharmacy, a public '
   'hospital or community health centre, or a community sharps bin, depending on '
   'your council. Never loose, and never in the recycling. The table above says '
   'where to start in each state.'),
  ('Can I take a full container back to you?',
   'No. Sharps containers are in our range, but we are not a collection service, so '
   'the routes above are the ones that apply.'),
  ('Is sharps disposal free?',
   'Some Sydney and Melbourne councils offer a free service for residents. '
   'Check with your council for any fees. The empty '
   'container is free in some council areas and sold in others.'),
  ('What do I do if I am stuck by a used needle?',
   'Healthdirect advises washing the area with soap and water, covering the wound '
   'without squeezing it and seeking immediate medical care from a doctor or '
   'hospital emergency department.'),
 ],
 'related': ['storing-supplies', 'first-injection', 'artg-explained'],
},
{
 'slug': 'artg-explained',
 'title': 'ARTG search: look a product up and read the entry',
 'meta': 'Guide · 6 min',
 'blurb': 'How to search the register, what each line of an entry means, and '
          'the difference between listed, registered and neither.',
 'desc': ('How to search the ARTG for a product, what each line of an entry '
          'means, the difference between listed, registered and included, and '
          'why some goods are on neither.'),
 'answer': ('The ARTG is the Therapeutic Goods Administration’s public register '
            'of therapeutic goods that can be supplied in Australia. Anyone can '
            'search it on the TGA website by ARTG number, sponsor or product '
            'name. An entry names the sponsor, the manufacturer and the kind of '
            'product, and a medical device entry also gives its class.'),
 'body': [
  ('What the register is', [
   'The Australian Register of Therapeutic Goods is maintained by the '
   'Therapeutic Goods Administration. Therapeutic goods supplied in Australia '
   'generally have to be included on it, and the entry is held by a sponsor, '
   'which is the Australian entity responsible for the product.',
   'The register is public. If a product claims an ARTG number you can look it '
   'up and see what was actually approved, which is more useful than the claim '
   'itself.',
  ]),
  ('How to search the register', [
   'The search is on the TGA website, at tga.gov.au/resources/artg. It is free '
   'to use.',
   'If you have an ARTG number, search for the number. One number is one entry, '
   'so it is the quickest route and the hardest to get wrong. Each entry also '
   'has its own page, at tga.gov.au/resources/artg/ followed by the number.',
   'A medicine has to show its number on the label, as AUST R or AUST L '
   'followed by digits. A medical device does not have to show one, so for a '
   'syringe, a needle or a dressing there is often no number on the box. Ask '
   'the supplier for it, or search by name.',
   'When you search by name, the sponsor’s name usually works better than the '
   'brand on the pack. An entry is titled with the sponsor’s name and a plain '
   'description of the product, such as an antiseptic swab or a hypodermic '
   'needle, and the brand name may not appear in it at all.',
  ]),
  ('How to read an entry', [
   'ARTG ID is the number. ARTG date is the day the entry started.',
   'Sponsor is the Australian company that is legally responsible for the '
   'product. It should match the Australian company named on the pack.',
   'Manufacturer is who makes it. This is often a different company, and often '
   'overseas.',
   'Therapeutic good type says whether the entry is for a medicine, a medical '
   'device or something else. For a device, the licence class is its risk '
   'class, from Class I upwards. Class Is is a Class I device that is supplied '
   'sterile.',
   'Licence status says whether the entry is current. The TGA also publishes '
   'entries that have been cancelled, with the reason.',
   'Each entry has a summary you can download. It sets out what the entry '
   'covers in more detail than the page does.',
  ]),
  ('What an entry tells you, and what it does not', [
   'An entry tells you that a named Australian sponsor has put that kind of '
   'product on the register and is answerable for it. It does not tell you that '
   'the TGA has tested the box in your hand, and it is not a mark of quality.',
   'A device entry covers a kind of device from one manufacturer. One entry can '
   'sit behind several sizes and pack counts, so the entry will not always name '
   'the exact item you are holding.',
   'If you cannot find a product, that is not proof of anything. Ask the '
   'supplier for the ARTG number. A supplier of a therapeutic good should be '
   'able to give it to you.',
  ]),
  ('Listed, registered, and included', [
   'Registered goods have been individually evaluated by the TGA for quality, '
   'safety and, where it applies, effectiveness. This is the higher scrutiny '
   'pathway and it is where higher risk products sit.',
   'Listed goods go through a lower risk pathway. The sponsor certifies that the '
   'product meets the applicable requirements and uses only permitted '
   'ingredients and permitted claims. The TGA audits rather than evaluating '
   'every one before supply.',
   'Medical devices are neither listed nor registered. They are included on the '
   'register, and they are classified by risk, from Class I up. The '
   'requirements scale with the class. A syringe and an implant are not treated '
   'the same way and should not be.',
  ]),
  ('Why some things are on neither', [
   'Not everything in a treatment room is a therapeutic good. Paper towel, couch '
   'roll and facial tissues are not, and looking for an ARTG number on a box of '
   'tissues will not find one.',
   'That is why we show approval status per product, from a real value for that '
   'specific product, rather than printing a blanket claim across a catalogue. A '
   'site that puts the same regulatory line on cotton wool and on a syringe is '
   'telling you nothing about either.',
   'Where a product in our range has an entry, the number belongs on its page. '
   'Where it does not, nothing should appear, and nothing does.',
  ]),
 ],
 'faq': [
  ('Is registered better than listed?',
   'It is a different pathway for different risk, not a quality ranking. '
   'Registered products are individually evaluated; listed ones go through a '
   'lower risk route with auditing.'),
  ('Can I look up an ARTG number myself?',
   'Yes. The register is public and free to search on the TGA website, at '
   'tga.gov.au/resources/artg. Search for the number, the sponsor or the '
   'product name, and the entry will tell you what was included and who '
   'sponsors it.'),
  ('Is the ARTG number printed on the pack?',
   'On a medicine, yes: the label carries AUST R or AUST L and a number. A '
   'medical device such as a syringe or a dressing does not have to show its '
   'number, so you may need to ask the supplier or search by the sponsor’s '
   'name.'),
  ('Why can I not find a brand name in the ARTG search?',
   'Because an entry is titled with the sponsor’s name and a plain description '
   'of the product, and a device entry covers a kind of device, not a brand. '
   'Search for the Australian company named on the pack instead.'),
  ('Does everything in your range have an ARTG entry?',
   'No, and it should not. Paper towel and tissues are not therapeutic goods. '
   'We show the status per product where it applies and show nothing where it '
   'does not.'),
 ],
 'related': ['storing-supplies', 'sharps-disposal-australia', 'needle-numbers-explained'],
},

{
 'slug': 'storing-supplies',
 'title': 'Storing supplies correctly',
 'meta': 'Guide · 3 min',
 'blurb': 'Temperature, light, and how to read a batch and expiry.',
 'desc': ('How to store consumables so they are still sterile when you need '
          'them: temperature, light, humidity, and what batch numbers and expiry '
          'dates are for.'),
 'answer': ('Keep consumables in their packaging, somewhere cool, dry and out of '
            'direct sunlight, and use the oldest stock first. The expiry date on a '
            'sterile item is the date its sterility is guaranteed to, not a '
            'best-before.'),
 'body': [
  ('Sterile packaging is the product', [
   'A sterile syringe is only sterile while its wrapper is intact. A pouch that '
   'has been opened, torn, crushed or got damp is no longer a sterile item, '
   'whatever the date on it says.',
   'Which means the packaging is not something to get rid of to save space. '
   'Leave things in their boxes and blisters until the moment you use them, and '
   'check the pouch before you open it.',
  ]),
  ('Cool, dry, dark', [
   'Room temperature, out of direct sunlight, away from heat and away from '
   'damp. A linen cupboard is usually fine. A car boot in an Australian summer '
   'is not, and neither is a windowsill or the cupboard above the kettle.',
   'Adhesives are the most temperature sensitive things in a normal supply '
   'cupboard. Tape and plasters that have been hot go gummy or stop sticking '
   'altogether, and there is no way back from that.',
   'Anything that says refrigerate belongs in a fridge at the stated '
   'temperature, not in the freezer and not in the door where the temperature '
   'swings every time it opens. Most consumables do not need refrigeration; the '
   'medicine often does.',
  ]),
  ('Batch numbers and expiry dates', [
   'The batch or lot number identifies the production run. It exists so that if '
   'a problem is found, the affected run can be traced and recalled precisely '
   'rather than pulling everything. It is the reason keeping the box is useful.',
   'The expiry date on a sterile single use item is the date the manufacturer '
   'guarantees sterility and performance to. It is not a best-before and it is '
   'not conservative padding. Past it, the guarantee is gone.',
   'Use the oldest first. Put new stock behind old stock rather than on top of '
   'it, and check dates when something arrives rather than when you reach for '
   'it in a hurry.',
  ]),
 ],
 'faq': [
  ('Can I use something just past its expiry date?',
   'The manufacturer no longer guarantees it is sterile. For a single use '
   'sterile item, that is the whole point of the item.'),
  ('Does anything here need refrigerating?',
   'Most consumables do not. Check the packaging, and follow it where it says '
   'otherwise. The medicine is a separate question and usually a stricter one.'),
  ('What is the batch number for?',
   'Tracing a production run if a fault is found, so a recall can be precise. '
   'It is a good reason to keep the box until the contents are used.'),
  ('Where should I not store supplies?',
   'A car, a bathroom, a windowsill, or anywhere above a heat source. Heat and '
   'damp are what ruin adhesives and packaging.'),
 ],
 'related': ['artg-explained', 'reconstitution-basics', 'sharps-disposal-australia'],
},

# The four below are the first of the evergreen product guides. The searches
# behind them are large and plain (alcohol wipes, hydrocolloid dressing, crepe
# bandage, micropore tape) and the people making them want to know what a thing
# is, not which wound to put it on. So each page describes the product type:
# what it is made of, how it holds, what it absorbs. Which one a particular
# wound or joint needs is said, each time, to be somebody else's decision.

{
 'slug': 'wound-dressing-types',
 'title': 'Wound dressing types, and what each one is',
 'meta': 'Guide · 5 min',
 'blurb': 'Gauze, non-adherent, island, hydrocolloid and foam, by the job each one does.',
 'desc': ('The main types of wound dressing in plain terms: gauze, non-adherent '
          'pads, island dressings, hydrocolloid and foam, and what each is built '
          'to do.'),
 'answer': ('Most dressings do one of three jobs. Gauze and non-adherent pads cover '
            'and absorb, and need something to hold them on. Island dressings add '
            'an adhesive border so they hold themselves. Hydrocolloid and foam '
            'dressings manage moisture. Check the care plan for when to change a dressing.'),
 'body': [
  ('Three jobs, not thirty products', [
   'A dressing aisle looks like thirty different things. It is mostly three '
   'jobs: covering and absorbing, holding itself in place, and managing how wet '
   'the surface underneath stays. Knowing which job a dressing does tells you '
   'more than the name on the box.',
   'Which dressing a particular wound needs is a clinical decision, and it '
   'changes as the wound changes. This page describes what each type is, so the '
   'name on a care plan or a first aid list means something.',
  ]),
  ('Gauze and non-adherent pads', [
   'Gauze swabs are squares of woven or non-woven fabric. The pack lists the '
   'size and number of layers. Check the label for the word “sterile” if your '
   'care plan specifies sterile gauze.',
   'A non-adherent pad has a contact layer designed to reduce sticking. Some '
   'have a perforated film over an absorbent pad. A separate pad may need '
   '[tape](/learn/medical-tape-types) or [a bandage](/learn/bandage-types) to hold it.',
  ]),
  ('Island dressings', [
   'An island dressing has a pad in the middle of an adhesive sheet. The border '
   'holds the pad in place. A product may have a fabric or film backing.',
   'Check whether the dimensions printed on the pack describe the central pad '
   'or the whole dressing including the border.',
  ]),
  ('Hydrocolloid and foam', [
   'A hydrocolloid dressing contains particles that form a gel when they absorb '
   'fluid. The dressing sticks in place.',
   'A foam dressing has an absorbent pad. Check whether the pack specifies an '
   'adhesive border or a plain pad that needs a separate fixing.',
   'For wear time, follow the product instructions and the schedule from the '
   'clinician managing the wound.',
  ]),
  ('What stays out of the cupboard', [
   'Film dressings, alginates, hydrogels and antimicrobial dressings exist too. '
   'They are chosen by a nurse or doctor for a specific wound rather than kept '
   'on a shelf on the off chance.',
   'When a wound is slow to heal, the answer is an assessment and not a '
   'different box. That is the work of a wound nurse practitioner. '
   '[Wound Care Solutions](ext:wound-care-solutions) in Wonthaggi, Victoria, is '
   'one such practice, with clinic appointments, home visits across Gippsland '
   'and telehealth. Others are listed by state in the directory of '
   '[private wound care services](/directory/wound-care-services).',
   'Check the pouch, expiry date and storage directions on the pack. '
   '[Storing supplies correctly](/learn/storing-supplies) covers what to look for.',
   'If you have an ARTG number, the [ARTG search guide](/learn/artg-explained) '
   'shows how to look up the entry and read it.',
  ]),
 ],
 'table': ('The common types side by side',
           ['Type', 'Construction', 'What to check on the pack'],
           [['Gauze swab', 'Woven or non-woven square', 'Size, layers and sterility'],
            ['Non-adherent pad', 'Absorbent pad with a contact layer', 'Fixing method'],
            ['Island dressing', 'Pad with an adhesive border', 'Pad size and overall size'],
            ['Hydrocolloid', 'Adhesive dressing that forms a gel', 'Size and wear instructions'],
            ['Foam', 'Absorbent foam pad', 'With or without an adhesive border']]),
 'faq': [
  ('What is the difference between a hydrocolloid and a foam dressing?',
   'A hydrocolloid forms a gel as it takes up fluid. A foam dressing absorbs '
   'fluid into a pad. Your clinician can advise which dressing suits the wound.'),
  ('What is a non-adherent dressing?',
   'It has a contact layer designed to reduce sticking. Check the pack for '
   'how to hold the pad in place.'),
  ('Are island dressings waterproof?',
   'Check the packaging for the word “waterproof” and follow the instructions for that product.'),
  ('Does a dressing need to be sterile?',
   'Ask the clinician managing the wound what your care plan requires. Check '
   'the pack for the sterile marking, seal and expiry date.'),
 ],
 'related': ['bandage-types', 'medical-tape-types', 'storing-supplies'],
},

{
 'slug': 'alcohol-swabs-and-wipes',
 'title': 'Alcohol swabs vs alcohol wipes, and do they expire?',
 'meta': 'Guide · 2 min',
 'blurb': 'How to compare the label, pad size, packaging and expiry date on alcohol swabs and wipes.',
 'desc': ('Compare alcohol swabs and wipes by their labels. See what 70% isopropyl '
          'alcohol means, how to read pad sizes and where to check the expiry date.'),
 'answer': ('Yes, alcohol swabs can expire. Look for an expiry date on the box '
            'or sachet. To compare a swab with a wipe, check the intended use on '
            'the label first. Two products can list the same alcohol percentage '
            'and have different directions.'),
 'body': [
  ('What is in a swab sachet?', [
   'An alcohol prep pad is a small pad packaged with alcohol. The sachet can '
   'tell you what the pad contains, how big it is and whether it is for single use.',
   'Our proposed [alcohol swabs](/shop/diluents-swabs/alcohol-swabs) are two ply '
   'pads measuring 65 × 30 mm, each wrapped in foil. Two ply describes the two '
   'layers of fabric in one pad. A box of 200 refers to the number of swabs.',
  ]),
  ('What 70% isopropyl alcohol means', [
   'The percentage describes the alcohol concentration in the liquid on the pad. '
   'It tells you nothing about the pad size, the number of layers or what the '
   'manufacturer designed the product for.',
   'When comparing two boxes, check the ingredient name alongside the percentage. '
   'Then read the directions on each box. Ask the clinic or prescriber if the '
   'product differs from the one specified in your instructions.',
  ]),
  ('How to compare a swab with a wipe', [
   'The word “wipe” can appear on packs for hands, skin, equipment or hard '
   'surfaces. Look for the stated use before comparing sizes or pack counts.',
   'A tub of wipes has a shared lid. Individually wrapped swabs have a separate '
   'seal around each pad. Check whether the directions refer to opening a tub, '
   'a resealable pack or a single sachet.',
  ]),
  ('Where to find the expiry date', [
   'Look for an expiry date or “EXP” on the box and individual wrapper. '
   '“LOT” identifies the batch and “MFG” can mark the manufacturing date. '
   'The example label below shows these details together.',
   'Follow the storage directions on the packaging. If you cannot read the '
   'date, check with the manufacturer or supplier using the batch number. '
   '[Storing supplies correctly](/learn/storing-supplies) explains why it helps '
   'to keep the outer box.',
  ]),
 ],
 'faq': [
  ('Are alcohol swabs and alcohol wipes the same thing?',
   'The names alone do not tell you. Check the intended use, ingredients, pad '
   'size and directions on both packs.'),
  ('Do alcohol swabs expire?',
   'Yes. Check the expiry date on the box or sachet. The batch number identifies '
   'the production lot.'),
  ('Does 70% tell me what a wipe is for?',
   'It gives the concentration. Read the intended use and directions on the pack '
   'to see what the wipe is for.'),
  ('Can I use an alcohol swab on a phone or a bench?',
   'Check the device maker’s cleaning instructions and the surfaces listed on '
   'the product label.'),
 ],
 'related': ['first-injection', 'storing-supplies', 'artg-explained'],
},

{
 'slug': 'medical-tape-types',
 'title': 'Medical tape types: paper, zinc oxide, kinesiology',
 'meta': 'Guide · 5 min',
 'blurb': 'Which tape holds a dressing, which straps a joint, and why they are not the same roll.',
 'desc': ('Paper tape, fixation tape, zinc oxide strapping tape, elastic adhesive '
          'bandage and kinesiology tape compared by backing, stretch, adhesive '
          'and job.'),
 'answer': ('Medical tapes split into two families. Dressing tapes, such as paper '
            'tape and non-woven fixation tape, are gentle and made to hold a '
            'dressing on skin. Strapping tapes, such as rigid zinc oxide tape and '
            'elastic adhesive bandage, are strong and made to support a joint. '
            'Kinesiology tape is a third thing: elastic, light and worn for days.'),
 'body': [
  ('Tape for holding a dressing', [
   'Paper tape is the light, white, slightly papery roll found in every first '
   'aid kit. The backing is a porous non-woven fabric and the adhesive is a '
   'gentle acrylic. It breathes, it tears by hand, and it comes off without much '
   'argument, which is why it is used on thin or fragile skin. Many people ask '
   'for it as Micropore, which is one manufacturer’s brand name for it.',
   'Non-woven [fixation tape](/shop/wound-care/fixation-tape) is the next step '
   'up. It is softer and gives a little across its width, so it follows a body '
   'part that moves instead of lifting at the edges. It comes in narrow rolls '
   'for securing an edge and in wide rolls that cover a whole dressing.',
   'Both are judged on two things that pull against each other: how well they '
   'hold and how kindly they come off. A tape that holds like strapping tape is '
   'the wrong tape for skin that tears easily.',
  ]),
  ('Tape for strapping a joint', [
   '[Rigid strapping tape](/shop/taping-supports/rigid-strapping-tape) is a '
   'woven cotton or rayon tape with a strong zinc oxide adhesive. It does not '
   'stretch at all, and that is the point of it: it limits how far a joint can '
   'move. It tears straight across by hand. Sports trainers and physiotherapists '
   'get through it by the carton.',
   'Elastic adhesive bandage, usually shortened to EAB, has the same sort of '
   'adhesive on a backing that stretches lengthwise. It goes over rigid tape to '
   'lock it down, or on its own where some give is wanted. It is cut with '
   'scissors rather than torn.',
   'Strapping adhesive is aggressive by design. An underwrap or a layer of '
   'hypoallergenic fixation tape often goes on first, so the strong tape sticks '
   'to that and not to skin.',
  ]),
  ('Kinesiology tape', [
   'Kinesiology tape is a thin cotton elastic tape with an acrylic adhesive laid '
   'down in a wave pattern. It stretches along its length, breathes, survives a '
   'shower and is made to be worn for several days. Unlike rigid tape it does '
   'not hold a joint still.',
   'It is sold in rolls to cut to length and in pre-cut strips. How it is '
   'applied, and what it is meant to achieve, is a question for a '
   'physiotherapist. This page is only about what the tape is.',
  ]),
  ('Widths, and looking after the roll', [
   'Dressing tapes run from 1.25cm to 10cm or more. Narrow suits fingers, 2.5cm '
   'is the general purpose roll, and wide rolls cover a whole dressing. '
   'Strapping tape is usually 25mm for fingers and thumbs, 38mm for most jobs '
   'and 50mm for larger joints.',
   'Adhesive is the most heat sensitive thing in a supply cupboard. A roll that '
   'has sat in a hot car goes gummy or stops sticking, and it does not recover. '
   '[Storing supplies correctly](/learn/storing-supplies) covers where to keep '
   'it.',
  ]),
 ],
 'table': ('The common tapes side by side',
           ['Tape', 'Backing', 'Stretch', 'Tears by hand', 'Made for'],
           [['Paper tape', 'Porous non-woven', 'None', 'Yes',
             'Light dressings, fragile skin'],
            ['Fixation tape', 'Soft non-woven', 'A little, across the width', 'Yes',
             'Dressings on areas that move'],
            ['Rigid strapping tape', 'Woven cotton or rayon', 'None', 'Yes',
             'Limiting joint movement'],
            ['Elastic adhesive bandage', 'Woven elastic cotton', 'Lengthwise', 'No',
             'Over rigid tape, or flexible support'],
            ['Kinesiology tape', 'Thin cotton elastic', 'Lengthwise', 'No',
             'Days of wear without restricting a joint']]),
 'faq': [
  ('What is Micropore tape?',
   'A brand name for paper tape: a light, breathable, hypoallergenic tape that '
   'tears by hand and holds light dressings. Other manufacturers make equivalent '
   'paper tapes.'),
  ('What is zinc oxide tape used for?',
   'Rigid strapping. It is a non-stretch tape with a strong zinc oxide adhesive, '
   'used to limit joint movement, mostly in sport and physiotherapy.'),
  ('Is kinesiology tape the same as strapping tape?',
   'No. Strapping tape is rigid and restricts movement. Kinesiology tape is '
   'elastic and does not. They are different products for different jobs.'),
  ('Which tape is gentlest on skin?',
   'Of the common ones, paper tape. Skin that is very fragile or reacts to '
   'adhesive is worth raising with a nurse or pharmacist before choosing.'),
 ],
 'related': ['wound-dressing-types', 'bandage-types', 'storing-supplies'],
},

{
 'slug': 'bandage-types',
 'title': 'Bandage types: crepe, conforming and cohesive',
 'meta': 'Guide · 5 min',
 'blurb': 'What each roll is made of, how it stays on, and which one belongs in a first aid kit.',
 'desc': ('Crepe, conforming, cohesive, elasticised and triangular bandages '
          'explained: what each is made of, how it stays on, the widths and what '
          'each is made to do.'),
 'answer': ('A bandage holds a dressing, gives support, or both. Conforming '
            'bandages are light and only hold a dressing. Crepe bandages hold and '
            'give light support. Cohesive bandages stick to themselves and need no '
            'fastening. Triangular bandages are cloth, used mostly as slings.'),
 'body': [
  ('A bandage is not a dressing', [
   'The dressing is the layer against the wound. The bandage is what goes around '
   'it. Most confusion about which bandage to buy clears up once those are kept '
   'separate: the [dressing](/learn/wound-dressing-types) is chosen for the '
   'wound, and the bandage is chosen for the body part and for how much support '
   'is wanted.',
  ]),
  ('Conforming and gauze bandages', [
   'A conforming bandage is a light, open weave roll that stretches and moulds '
   'to whatever it is wrapped around. It is the modern version of the plain '
   'gauze bandage and is often still called one. It holds a dressing in place '
   'and gives almost no support.',
   'Most need a strip of tape or a clip at the end. Some are made lightly '
   'cohesive, so the layers grip each other and the end stays down by itself.',
  ]),
  ('Crepe bandages', [
   '[Crepe](/shop/wound-care/crepe-bandages) is cotton, or a cotton blend, woven '
   'with crimped threads so that it stretches along its length. It holds a '
   'dressing down and gives light support and gentle pressure, which makes it '
   'the general purpose roll in a first aid kit.',
   'Cotton crepe relaxes as it warms and as it is worn, so a wrap that felt firm '
   'in the morning is looser by the afternoon. It can be washed, and it loses '
   'some stretch each time.',
   'Elasticised bandages are a different thing. They have elastic threads '
   'running through them and keep their pressure, where crepe lets go of it. '
   'Australian first aid guidance for pressure immobilisation after a snake bite '
   'asks for a broad elasticised bandage in preference to crepe, and a first aid '
   'course is the place to learn how one is put on.',
  ]),
  ('Cohesive bandages', [
   'A cohesive bandage sticks to itself and to nothing else. It needs no tape or '
   'clip, it does not pull hair or skin when it comes off, and it tears by hand. '
   'It suits awkward shapes such as fingers, elbows and heels, and it is often '
   'what holds the cotton wool on after a blood test.',
   'It does not relax the way crepe does. The tension it goes on with is the '
   'tension it keeps, which is why it is unrolled first and laid on rather than '
   'pulled tight off the roll. Latex free versions are the norm now, and the box '
   'says so.',
  ]),
  ('Triangular bandages, and widths', [
   'A triangular bandage is a large triangle of cotton or non-woven cloth, '
   'roughly a metre along each short side. Open, it is a sling. Folded, it is a '
   'broad or narrow bandage, or a pad. It is on the contents list of nearly '
   'every workplace first aid kit.',
   'Roll bandages are sold by width. As a rough guide, 2.5 to 5cm fits fingers '
   'and hands, 7.5cm fits wrists, forearms and ankles, 10cm fits knees and lower '
   'legs, and 15cm fits thighs and the trunk.',
   'Compression bandaging for a diagnosed condition is a separate matter. It is '
   'prescribed, measured and applied by a clinician, and it is not something to '
   'improvise from a first aid kit.',
  ]),
 ],
 'table': ('The common bandages side by side',
           ['Bandage', 'Made of', 'How it stays on', 'Support'],
           [['Conforming or gauze', 'Light open weave that stretches',
             'Tape or clip, some grip themselves', 'Very little'],
            ['Crepe', 'Cotton crepe weave', 'Clip, tape or a tucked end', 'Light'],
            ['Cohesive', 'Elastic fabric that grips itself', 'Sticks to itself',
             'Light to moderate'],
            ['Elasticised', 'Fabric with elastic threads', 'Clip or tape',
             'Firm, and it holds its pressure'],
            ['Triangular', 'Cotton or non-woven cloth', 'Tied or pinned',
             'As a sling']]),
 'faq': [
  ('What is a crepe bandage used for?',
   'Holding a dressing in place and giving light support. It stretches along its '
   'length and loosens as it is worn, so it needs checking and rewrapping rather '
   'than being left.'),
  ('What is the difference between a crepe and a conforming bandage?',
   'A conforming bandage is lighter and only holds a dressing on. A crepe '
   'bandage is heavier and gives light support as well.'),
  ('Do cohesive bandages stick to skin?',
   'No. They grip their own layers and nothing else, which is why they come off '
   'without pulling hair.'),
  ('What size is a triangular bandage?',
   'Sizes vary by maker. Most are around 110cm along the two short sides and '
   'about 155cm along the long one.'),
 ],
 'related': ['wound-dressing-types', 'medical-tape-types', 'storing-supplies'],
},

{
 'slug': 'surgical-mask-levels',
 'title': 'Surgical mask levels 1, 2 and 3: what they mean',
 'meta': 'Guide · 5 min',
 'blurb': 'What the three barrier levels measure, the figures behind each, and why a mask is not a respirator.',
 'desc': ('Surgical mask Level 1, 2 and 3 under AS 4381:2015: the three tests, '
          'the figures for each level, the uses Queensland Health gives for '
          'each, and why none is a respirator.'),
 'answer': ('The Australian standard for single use face masks in health care, '
            'AS 4381:2015, grades them Level 1, 2 or 3. The level is a barrier '
            'rating set by three tests: '
            'bacterial filtration efficiency, differential pressure and fluid '
            'resistance. '
            'The main difference is fluid resistance, which is 80, 120 and 160 mmHg '
            'for Levels 1, 2 and 3.'),
 'body': [
  ('Where the levels come from', [
   'The levels belong to an Australian Standard, AS 4381:2015, Single use face '
   'masks for use in health care. It sorts masks into three barrier levels, and '
   'a mask earns its level by passing three tests at the figures set for that '
   'level.',
   'The figures on this page come from Queensland Health\'s guidance on '
   'protective equipment for health care, which adapts them from the standard. '
   'That guidance is dated October 2020 and is marked as under review, so check '
   'the standard itself before relying on a figure.',
  ]),
  ('The three tests', [
   'Queensland Health\'s table sets out three tests and the figure each level '
   'has to meet.',
   'Bacterial filtration efficiency: Level 1 has to reach at least 95 per cent, '
   'and Levels 2 and 3 at least 98 per cent.',
   'Differential pressure: Level 1 has to come in below 4.0 mm of water per '
   'square centimetre, and Levels 2 and 3 below 5.0.',
   'Fluid resistance is the pressure at which the mask still stops synthetic '
   'blood getting through: 80 mmHg for Level 1, 120 for Level 2 and 160 for '
   'Level 3. Queensland Health calls this the characteristic that matters most '
   'when a level is being chosen. All three levels are fluid resistant, and the '
   'resistance rises with each one.',
  ]),
  ('What each level is for, according to Queensland Health', [
   'Queensland Health\'s table, adapted from the standard, gives a use for each '
   'level.',
   'Level 1 is for general purpose medical procedures where the wearer is not '
   'at risk of blood or body fluid splash.',
   'Level 2 is for emergency departments, dentistry, and changing dressings on '
   'small or healing wounds, where minimal blood droplet exposure may occur.',
   'Level 3 is for all surgical procedures, major trauma first aid, and any '
   'area where the health care worker is at risk of blood or body fluid splash.',
   'Which level a task calls for is not something a supplier\'s page can '
   'decide. The '
   '[surgical mask in our range](/shop/gloves-ppe/surgical-masks-level-2) is '
   'being sourced as a Level 2 mask, and its page says the specification is not '
   'final until supply is confirmed. It sits with the rest of the '
   '[gloves and PPE](/shop/gloves-ppe).',
  ]),
  ('A surgical mask is not a respirator', [
   'Queensland Health describes a surgical mask as loose fitting: a physical '
   'barrier between the wearer\'s mouth and nose and the immediate environment, '
   'used for blocking splashes and large particle droplets, that does not '
   'achieve a close seal to the face. The same guidance says surgical masks are '
   'not suitable for protecting the wearer from airborne infectious agents.',
   'A P2 or N95 respirator is a different product. The guidance describes '
   'respirators as designed to form a very close seal around the nose and '
   'mouth, and tested to remove a minimum of 95 per cent of solid and liquid '
   'aerosols that do not contain oil. The '
   'standard it names for P2 respirators is AS/NZS 1716:2012, not the mask '
   'standard. A Level 3 mask is not a step towards a respirator, and the two '
   'are not interchangeable.',
  ]),
  ('Ratings from other standards', [
   'AS 4381:2015 is not the only standard. The Therapeutic Goods '
   'Administration lists EN 14683:2019, ASTM F2100-20 and YY 0469-2011 beside '
   'it as standards for surgical and medical face masks.',
   'The TGA says that, because of their lack of '
   'resistance to fluid penetration, masks designed to Type I or Type II of '
   'EN 14683:2019 may not be suitable for use in medical or surgical settings.',
  ]),
  ('When a mask is a medical device', [
   'According to the TGA, a face mask is a medical device when it is presented '
   'as preventing the transmission of disease between people, or as suitable '
   'for surgical, clinical or medical use. A mask sold on those terms has to be '
   'in the Australian Register of Therapeutic Goods. A mask sold to the general '
   'public for non-medical purposes is not a medical device and is not '
   'regulated by the TGA.',
   '[ARTG search](/learn/artg-explained) covers how to look a product up and '
   'what the entry does and does not tell you.',
  ]),
 ],
 'table': ('The three levels side by side. Figures from Queensland Health, adapted from AS 4381:2015',
           ['Test', 'Level 1', 'Level 2', 'Level 3'],
           [['Bacterial filtration efficiency', 'At least 95%', 'At least 98%',
             'At least 98%'],
            ['Differential pressure, mm H2O per cm2', 'Below 4.0', 'Below 5.0',
             'Below 5.0'],
            ['Fluid resistance, minimum pressure', '80 mmHg', '120 mmHg',
             '160 mmHg']]),
 'faq': [
  ('What is the difference between Level 1, 2 and 3 surgical masks?',
   'Mostly fluid resistance: 80, 120 and 160 mmHg in the figures Queensland '
   'Health gives from AS 4381:2015. Level 1 '
   'also has a lower filtration figure, at least 95 per cent against at least '
   '98 per cent for Levels 2 and 3.'),
  ('Is a Level 3 mask the same as a P2 or N95?',
   'No. Every surgical mask is loose fitting and does not seal to the face. A '
   'P2 or N95 is a respirator, which Queensland Health describes as designed '
   'to form a very close seal around the nose and mouth.'),
  ('Which level of mask do I need?',
   'This page cannot decide that for you. Queensland Health\'s table gives a '
   'use for each level, and this page lists them. Ask whoever is responsible '
   'for infection control where you work.'),
  ('Can a surgical mask be reused?',
   'No. The standard is for single use masks. Queensland Health\'s guidance '
   'says a mask is changed when it becomes soiled or wet and is never put back '
   'on after it has been removed.'),
 ],
 'related': ['artg-explained', 'storing-supplies', 'bandage-types'],
},

]

BY_SLUG = {g['slug']: g for g in GUIDES}
