"""Shopping guides and their index, separate from the original clinical text exports."""
import json
from pathlib import Path

from guidecontent import PUBLISHED_GUIDES as EXISTING_GUIDES


BUYING_GUIDES = [
{
 'slug': 'blood-glucose-meter-test-strips',
 'title': 'Blood glucose monitors and matching test strips',
 'meta': 'Guide · 3 min',
 'blurb': 'Check the full meter name against the strip label, then work out how many strips are in the box.',
 'desc': 'Match blood glucose test strips to a meter using two Australian manufacturer examples. Compare vial counts and see what to include in a product enquiry.',
 'answer': 'To find replacement test strips for a blood glucose monitor, copy the full model name from the meter. Look for that exact model on the strip maker’s compatibility list before comparing vial sizes. One brand can have several different strip ranges.',
 'body': [
  ('Which name goes on the list?', [
   'Imagine someone has written “glucose strips, 100” on the cupboard list. You know how many to look for. You still need the name on the meter and the name on the strip box. Write them on separate lines so the next person can check both.',
   'Start with the model printed on the meter or its original box. Keep any letters or extra words at the end. If you have the previous strip box, copy the product name and item code too. Leave out personal details, readings and the device serial number.',
  ]),
  ('Two meters from the same maker', [
   'Accu-Chek Australia lists three meters for its Guide test strips. They are the Guide, Guide Me and Guide Link. Someone with a Guide Me will find the extra word on the meter, even though the strip box says Guide.',
   'The same manufacturer lists Performa strips for its Performa meter. The brand appears on both strip ranges, so a list that only says “Accu-Chek” leaves the choice unresolved.',
   'These are examples from the manufacturer’s Australian pages. Good Practice Supply has yet to confirm compatible models for its proposed strips. Both the [blood glucose meter](/shop/diagnostics/blood-glucose-meter) and the strips sit outside the first range.',
  ]),
  ('How many strips are in a box?', [
   'Multiply the strips in one vial by the number of vials in the box. With the [proposed test strip packs](/shop/diagnostics/blood-glucose-test-strips), a box of two 50 strip vials would contain 100 strips. Two vials of 100 would give you 200.',
   'For a carton, check what the outer count refers to. A count of ten could mean ten individual vials or ten boxes. Ask for the number of vials in the whole carton before working out a total.',
  ]),
  ('An example enquiry', [
   '“My meter is an Accu-Chek Guide Me. The previous box says Guide test strips. Which meters will your proposed strips fit, and how many vials would come in a box?”',
   'Use the [product enquiry form](/contact) to ask about a specific pack. You can also register interest in a proposed vial size on the product page.',
  ]),
 ],
 'table': ('Details to copy from the packaging', ['Label', 'Example entry'], [
    ['Meter model', 'Accu-Chek Guide Me'],
    ['Matching strip name', 'Accu-Chek Guide'],
    ['Pack details to check', 'Strips per vial and vials per box'],
 ]),
 'faq': [
  ('Can I match strips by the colour of the box?', 'Colour alone does not identify compatible models. Check the full meter name against the manufacturer’s list for the exact strip product.'),
  ('What if I cannot find my model on the strip list?', 'Leave the match open and ask the meter manufacturer or a pharmacist to confirm it. Include the full model name and the strip product code if you have it.'),
 ],
 'related': ['storing-supplies', 'sharps-disposal-australia'],
},

{
 'slug': 'incontinence-products',
 'title': 'Incontinence products for wear and bed protection',
 'meta': 'Guide · 3 min',
 'blurb': 'Match a shaped pad, pull-up or bluey to its label and count the items in a carton.',
 'desc': 'Compare incontinence pads, pull-up pants and flat underpads. Check absorbency, size and pack counts, then see what to copy for a repeat enquiry.',
 'answer': 'A shaped incontinence pad sits inside underwear. Pull-up pants are worn like underwear. A flat underpad, also called a bluey, goes on a bed or chair. If your shopping list simply says “pads”, check which of these the person wants before comparing packs.',
 'body': [
  ('What do “moderate” and “medium” mean?', [
   'On our [incontinence pads and pants page](/shop/clinic-disposal/incontinence-pads), “moderate” and “maximum” describe the absorbency of the shaped pads. “Medium” and “large” describe the size of the pull-ups. The proposed pull-up sizes go by hip measurement.',
   'Continence Health Australia lists fit, style and absorbency as separate features. When matching pull-ups, copy the size and any measurement range printed on the pack. Look for the absorbency wording separately.',
   'The pads and pants are outside our first range. We are sourcing [blueys and underpads](/shop/clinic-disposal/blueys-underpads). All sizes and pack counts here are proposed and may change.',
  ]),
  ('How much of the bed does a bluey cover?', [
   'The proposed sizes are 60 × 60 cm and 60 × 90 cm. To picture the difference, use a tape measure to mark out a 60 cm square on the bed. The rectangular bluey would cover another 30 cm in one direction.',
   'These measurements include the edges. If you want to compare the absorbent part of each pad, ask for the dimensions of the core.',
  ]),
  ('How many individual items are in a carton?', [
   'Read the unit beside each number. A carton of four packs of 14 would give you 56 pull-ups. Four boxes of 50 blueys would give you 200 underpads.',
   'If you have two unopened packs of 14 and six left in an open pack, you have 34 individual items. Count each size and absorbency separately.',
  ]),
  ('What to include in a repeat enquiry', [
   'If you are shopping for someone else, ask which pack they want again. Copy the brand, full product name and code from the pack. Leave personal health details out of the message.',
   'You could use the [contact form](/contact) to ask, “I’m looking for the same rectangular blueys, 60 × 90 cm, in boxes of 50. Does the proposed carton contain four boxes of that size?”',
  ]),
 ],
 'table': ('Proposed carton counts',
           ['Product', 'Contents', 'Total'],
           [['Pads or pants', '4 packs of 14', '56'],
            ['Pads or pants', '8 packs of 14', '112'],
            ['Blueys', '4 boxes of 50', '200']]),
 'faq': [
  ('Is a bluey the same as a fitted mattress protector?',
   'A bluey lies flat on part of the bed. A fitted protector goes around the mattress.'),
  ('What if the old pack has gone?',
   'Look for the product name and code on a previous receipt. Ask the supplier to check which size and pack count go with that code.'),
 ],
 'related': ['storing-supplies', 'paper-towel-dispenser-refills'],
},

{
 'slug': 'paper-towel-dispenser-refills',
 'title': 'Paper towel dispenser refills and hand towels',
 'meta': 'Guide · 2 min',
 'blurb': 'Find the dispenser model, read a refill label and count the sheets in a carton.',
 'desc': 'Check paper towel dispenser codes, compare folded and open hand towel measurements and work out how many sheets are in a refill carton.',
 'answer': 'Find the maker and model code on your paper towel dispenser. Copy the refill code from the current wrapper and check it against the maker’s refill list for that model.',
 'body': [
  ('Which code belongs to the towels?', [
   'Caprice gives its white interleaved towel dispenser the code DPILW. Under “Suitable For”, Caprice lists a Slimfold towel with the code 4000CU. The second code identifies the refill.',
   'Record both codes for each room, especially if the staff and visitor bathrooms have different dispensers.',
  ]),
  ('How to measure a folded towel', [
   'Keep the stack folded as it sits in the dispenser. Measure the width across the front and the depth from front to back. Write both measurements in millimetres under “Folded stack”.',
   'Unfold one sheet, lay it flat and measure both sides. Write those figures under “Open sheet”. If a listing gives only one size, check whether it describes the folded stack or the open sheet.',
  ]),
  ('How many sheets are in a carton?', [
   'Abco lists 16 packs of 150 sheets in the Enviroplus Ultraslim carton included in its Puregiene kit. That makes 16 × 150 = 2,400 sheets.',
   'Suppose you find one full carton and three unopened packs from a second carton. The extra packs add 450 sheets, bringing the total to 2,850. The [stocktake template](/tools/stocktake-template) shows how to compare a physical count with your records.',
  ]),
  ('What is in the proposed range?', [
   'Our proposed [interleaved hand towels](/shop/hygiene-cleaning/hand-towels) are one ply. The two fold options are Slimfold and Ultraslim. The proposed carton counts are 2,400 and 4,000 towels.',
   'These towels are outside our first range. We do not sell dispensers. The supplier examples illustrate label details only. We have yet to confirm the folded sizes of our proposed towels.',
   'For questions about the towels, include both codes when you [contact us](/contact).',
  ]),
 ],
 'table': ('Example cupboard record using the Caprice codes',
           ['Item', 'Details'],
           [['Room', 'Staff bathroom'],
            ['Dispenser', 'Caprice DPILW'],
            ['Refill', 'Caprice 4000CU'],
            ['Fold', 'Slimfold']]),
 'faq': [
  ('Can I use Slimfold and Ultraslim towels in the same dispenser?',
   'That depends on the dispenser model. Look up the refill codes for that model and compare the folded measurements of each towel.'),
  ('What if the last wrapper has gone?',
   'Look for the refill code on the outer carton or the last delivery docket. If several towels appear on the docket, check the room record.'),
  ('What does one ply mean?',
   'Each towel has one layer of paper. Look for the sheet count to see how many towels are in a pack.'),
 ],
 'related': ['storing-supplies', 'incontinence-products'],
},
]

PUBLISHED_GUIDES = [*EXISTING_GUIDES, *BUYING_GUIDES]
BY_SLUG = {g['slug']: g for g in PUBLISHED_GUIDES}
if len(BY_SLUG) != len(PUBLISHED_GUIDES):
    raise ValueError('Duplicate guide slug')

SYNONYMS = {
    'blood-glucose-meter-test-strips': 'blood sugar monitor glucometer compatible strip refill models',
    'incontinence-products': 'continence aids pull ups bed pads blueys chair pads',
    'paper-towel-dispenser-refills': 'folded paper hand towels slimfold ultraslim dispenser code',
}


def write_search_index(docs):
    """These records use the same fields as the catalogue search."""
    rows = []
    for g in BUYING_GUIDES:
        terms = ' '.join([g['title'], g['blurb'], g['slug'].replace('-', ' '),
                          SYNONYMS[g['slug']]]).lower()
        rows.append(dict(t=g['title'], s=g['blurb'], u='/learn/' + g['slug'], g='Guides', k=terms))
    rows.append(dict(t='Stocktake template', s='Compare counted and recorded stock by pack and size',
                     u='/tools/stocktake-template', g='Tools',
                     k='stocktake template stock take inventory count sheet difference variance download csv'))
    path = Path(docs) / 'search-buyers.json'
    path.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
