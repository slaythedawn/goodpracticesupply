# Protocol landing pages. The architecture doc calls these the wedge: "protocol-based
# shopping as a first-class navigation axis... should be built first."
#
# Compliance is the binding constraint. Good Practice Supply sells consumables. It does
# not supply peptides, hormones or any prescription medicine, so every page states what
# we supply and what comes from the pharmacy. No brand names for medicines. No dosing
# advice. No em dashes, per the house rule.

IMG = "https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/"
# Shots whose generated lettering was painted out; they live on the repaired
# media host rather than the generation host. See brand/PHOTOGRAPHY.md.
FIXED = "https://d2ol7oe51mr4n9.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/"

PAGES = [
{'slug': 'glp-1-injections',
 'answer': 'Start with the equipment name and specifications on your existing pack or the list from your '
           'clinician. Compare the connector, needle dimensions and pack count before registering interest.',
 'scene': 'https://d2ol7oe51mr4n9.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/318e9be0-e636-449e-83c1-22856a30335c.png',
 'scene_alt': 'Laying out a swab and a capped syringe on a tray at a kitchen bench',
 'title': 'Pen needles and syringes: equipment checklist',
 'eyebrow': 'Equipment guide',
 'h1': 'Injection consumables at home',
 'lead': ['A pen needle, a fixed needle syringe and a separate needle are different equipment formats. Their '
          'packaging describes the connector, gauge and length.',
          'The [needle gauge chart](/learn/needle-gauge-chart) compares dimensions, and the [Gauge '
          'Finder](/gauge-finder) helps you match a label to the proposed catalogue. Your clinician determines '
          'the equipment you need.'],
 'img': 'https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/hf_20260912_023904_ac99bf9d-40bb-4cb3-b197-e10d78b28291.png',
 'alt': 'Three insulin syringes laid out beside their box',
 'supplies': 'Compare pen needles, fixed needle syringes, alcohol swabs and sharps containers.',
 'pharmacy': 'Ordering is not open yet. Our range is medical consumables only. We do not supply peptides, '
             'hormones or prescription medicine. Follow your prescriber’s directions for equipment and treatment.',
 'compare_title': 'Compare the proposed equipment',
 'compare': [('/shop/syringes-needles/pen-needles',
              'Pen needles',
              'Check the connector and the gauge and length on the label. Confirm compatibility with the device '
              'manufacturer.'),
             ('/shop/syringes-needles/u-100-insulin-syringes',
              'U-100 syringes',
              'Compare barrel markings, fixed needle dimensions and the number per box.'),
             ('/shop/diluents-swabs/alcohol-swabs',
              'Alcohol swabs',
              'Compare pad dimensions and sachets per box.'),
             ('/shop/clinic-disposal/sharps-container-bench',
              'Bench sharps containers',
              'Compare the stated capacity and dimensions.')],
 'why_title': 'Details to copy from the pack',
 'why': [('Connector',
          'Copy the type of fitting or the full device model from the packaging. Do not assume that similar names '
          'mean parts are compatible.'),
         ('Dimensions', 'Record gauge and length as separate details. A gauge does not tell you the length.'),
         ('Pack count', 'Keep the number of items per box separate from the number of boxes you want.'),
         ('Existing equipment',
          'Ask your prescriber or pharmacist to clarify a specification that is missing from their equipment '
          'list.')],
 'faq': [('Can I choose a size from this page?',
          'This page compares specifications, not clinical suitability. Your prescriber determines the equipment '
          'you need.'),
         ('How can I ask about a pack?',
          'Open the proposed product, select the option and pack size, and register interest. Ordering is not '
          'open yet.'),
         ('What about used sharps?',
          'See the directory for local council information. Disposal rules vary by location.')]},
{'slug': 'trt-injections',
 'answer': 'A syringe barrel and a separate needle have their own specifications. Match the fitting, barrel '
           'capacity, gauge and length to the equipment list your clinician has given you.',
 'scene': 'https://d2ol7oe51mr4n9.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/7f9a2187-56bf-4b60-81ea-59230329df49.png',
 'scene_alt': 'Two capped needles, two swabs and a vial laid out in a row on a bathroom counter',
 'title': 'Luer syringes and separate needles: equipment guide',
 'eyebrow': 'Equipment guide',
 'h1': 'Compare needles and syringe fittings',
 'lead': ['The proposed range lists luer-lock and luer-slip syringes, separate needles and swabs. Start with the '
          'names and dimensions on the existing equipment list.',
          'Use the [needle gauge chart](/learn/needle-gauge-chart) to compare dimensions. Confirm the equipment '
          'and its compatibility with your clinician.'],
 'img': 'https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/hf_20260912_014655_90258385-316a-41e3-ad9d-cb1d75f7eda4.png',
 'alt': 'A glass vial beside a carton and foil swab sachets',
 'supplies': 'Compare syringes, separate needles, swabs and sharps containers.',
 'pharmacy': 'Ordering is not open yet. Our range is medical consumables only. We do not supply peptides, '
             'hormones or prescription medicine. Follow your prescriber’s directions for equipment and treatment.',
 'compare_title': 'Compare the proposed equipment',
 'compare': [('/shop/syringes-needles/luer-lock-syringes',
              'Luer-lock syringes',
              'Compare the threaded fitting, barrel capacity and pack count.'),
             ('/shop/syringes-needles/luer-slip-syringes',
              'Luer-slip syringes',
              'Compare the slip fitting, barrel capacity and pack count.'),
             ('/shop/syringes-needles/hypodermic-needles',
              'Hypodermic needles',
              'Check the two dimensions on the label: gauge and length.'),
             ('/shop/syringes-needles/drawing-up-needles',
              'Drawing-up needles',
              'Compare the proposed blunt fill and sharp fill labels.'),
             ('/shop/diluents-swabs/alcohol-swabs',
              'Alcohol swabs',
              'Compare pad dimensions and sachets per box.'),
             ('/shop/clinic-disposal/sharps-container-bench',
              'Bench sharps containers',
              'Check the labelled container capacity.')],
 'why_title': 'Details to copy from the pack',
 'why': [('Barrel', 'Copy the barrel capacity in millilitres. Read the graduations separately.'),
         ('Fitting', 'Keep luer-lock and luer-slip in separate rows on your supply list.'),
         ('Needle label',
          'The gauge and the length are separate specifications. Check both against the original pack.'),
         ('Pack', 'Record individual items per pack so that two different box counts can be compared.')],
 'faq': [('Does a gauge number tell me the needle length?',
          'No. Check the length separately on the product label. Your clinician tells you which dimensions they '
          'require.'),
         ('Can I order these supplies now?',
          'Ordering is not open. Product pages list proposed options and an interest form.'),
         ('Can I substitute a fitting?',
          'Ask your clinician or the manufacturer to confirm compatibility before substituting any part.')]},
{'slug': 'peptide-reconstitution',
 'answer': 'Vial adapters and syringes have different specifications. Compare the label, fitting and capacity to '
           'the list supplied by your clinician. Do not choose a diluent or change a preparation method based on '
           'a catalogue.',
 'scene': 'https://d2ol7oe51mr4n9.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/605f50a3-8fe6-479d-b0b0-7fda0ab96fd4.png',
 'scene_alt': 'Hands holding a vial and a syringe above a clean bench',
 'title': 'Vial adapters and measuring syringes guide',
 'eyebrow': 'Equipment guide',
 'h1': 'Reconstitution equipment and label checks',
 'lead': ['The planned equipment range lists vial access devices, drawing-up needles and syringes. Their product '
          'pages describe proposed options rather than a treatment or preparation kit.',
          'Use the [guide to reading a syringe](/learn/reading-a-syringe) to understand the equipment labels, and '
          'ask your prescriber or pharmacist about any instructions for preparation.'],
 'img': 'https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/hf_20260912_014655_c87ec5d7-96f6-4729-b6ef-fc062184ab3f.png',
 'alt': 'A box of insulin syringes with three laid in front',
 'supplies': 'Compare vial access devices, drawing-up needles, syringes and swabs.',
 'pharmacy': 'Ordering is not open yet. Our range is medical consumables only. We do not supply peptides, '
             'hormones or prescription medicine. Follow your prescriber’s directions for equipment and treatment.',
 'compare_title': 'Compare the proposed equipment',
 'compare': [('/shop/syringes-needles/vial-access-devices',
              'Vial access devices',
              'Check the stated fitting, dimensions and pack count. Confirm compatibility with the manufacturer.'),
             ('/shop/syringes-needles/drawing-up-needles',
              'Drawing-up needles',
              'Compare the blunt fill and sharp fill entries on the proposed list.'),
             ('/shop/syringes-needles/u-100-insulin-syringes',
              'U-100 syringes',
              'Compare the barrel scale, needle label and pack quantities.'),
             ('/shop/syringes-needles/luer-lock-syringes',
              'Luer-lock syringes',
              'Compare the fitting and barrel capacity.'),
             ('/shop/diluents-swabs/alcohol-swabs',
              'Alcohol swabs',
              'Compare the size of the pad inside the sachet.')],
 'why_title': 'Details to copy from the pack',
 'why': [('Vial access device', 'Copy the connector and any compatible sizes listed by the manufacturer.'),
         ('Barrel markings',
          'Write down the unit shown on the scale, rather than assuming that all barrels have the same markings.'),
         ('Product codes', 'Record the full code from the original equipment packaging.'),
         ('Instructions',
          'Your prescriber or pharmacist is responsible for preparation instructions. Do not change them based on '
          'a product comparison.')],
 'faq': [('Does the range include preparation liquids?',
          'Good Practice Supply supplies consumables only. Water for injection and prescription medicines are not '
          'in the proposed range. Ask your prescriber or pharmacist about them.'),
         ('Where do I find the proposed sizes?',
          'Each equipment listing has its own options and pack counts. They are proposed and may change.'),
         ('Who confirms compatibility?',
          'Ask the device manufacturer or your clinician to confirm whether the component matches your '
          'equipment.')]},
{'slug': 'diabetes-at-home',
 'answer': 'Copy equipment model names, connector details, gauge and length from the original packs or your '
           'clinician’s list. Match those details before comparing box counts.',
 'scene': 'https://d2ol7oe51mr4n9.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/8d04232a-9f64-47a0-a0ce-0ca76aa388b1.png',
 'scene_alt': 'A monitor, test strips and lancets on a kitchen table beside a mug of tea',
 'title': 'Diabetes supplies and pack label guide',
 'eyebrow': 'Equipment guide',
 'h1': 'Diabetes equipment and pack sizes',
 'lead': ['The planned range includes meters, strips, lancets, syringes, pen needles, swabs and sharps '
          'containers. The product pages show proposed specifications.',
          'The [meter and test strip guide](/learn/blood-glucose-meter-test-strips) explains how to compare exact '
          'model names. Your clinician decides which equipment is suitable.'],
 'img': 'https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/hf_20261215_062507_db4dbbb3-06c8-48c0-95af-9cd73df09ae0.png',
 'alt': 'A blood glucose meter, a pot of test strips and loose strips',
 'supplies': 'Compare meters, strips, lancets, syringes, pen needles, swabs and sharps containers.',
 'pharmacy': 'Ordering is not open yet. Our range is medical consumables only. We do not supply peptides, '
             'hormones or prescription medicine. Follow your prescriber’s directions for equipment and treatment.',
 'compare_title': 'Compare the proposed equipment',
 'compare': [('/shop/diagnostics/blood-glucose-meter',
              'Blood glucose meters',
              'Copy the full model name before checking compatible strip products.'),
             ('/shop/diagnostics/blood-glucose-test-strips',
              'Blood glucose test strips',
              'Check the exact model with the manufacturer and compare the vial count.'),
             ('/shop/diagnostics/safety-lancets',
              'Safety lancets',
              'Compare the stated label specifications and number in each box.'),
             ('/shop/syringes-needles/pen-needles',
              'Pen needles',
              'Check the device compatibility and the gauge and length stated on your pack.'),
             ('/shop/syringes-needles/u-100-insulin-syringes',
              'U-100 syringes',
              'Check barrel capacity, markings and fixed needle dimensions.'),
             ('/shop/clinic-disposal/sharps-container-bench',
              'Bench sharps containers',
              'Compare capacity and check the local disposal directory.')],
 'why_title': 'Details to copy from the pack',
 'why': [('Model names',
          'Record the complete model name and any identifying letters or numbers from the original pack.'),
         ('Compatibility',
          'Confirm the match with your device manufacturer or pharmacist. Brand name alone is not a compatibility '
          'check.'),
         ('Units', 'Keep a separate count of strips per vial, vials per box and boxes per carton.'),
         ('Existing supply arrangements',
          'If you use the National Diabetes Services Scheme, check your own arrangements with the scheme before '
          'comparing commercial packs.')],
 'faq': [('Are the proposed test strips compatible with my meter?',
          'Compatibility has not been confirmed for our proposed strips. Ask the meter manufacturer or pharmacist '
          'to check the exact strip and meter models.'),
         ('Can I order now?',
          'Ordering is not open. Open a proposed product to compare pack options and register interest.'),
         ('Where do used sharps go?',
          'Check the local council information in our directory. Rules and collection points vary.')]},
{
 "slug": "wound-care-at-home",
 "answer": "Match the name, dimensions and pack size to the list your clinician gave you. Prescription ointments and an infected wound are a conversation with a doctor.",
 "scene": IMG + "hf_20260914_230049_24792f15-cbd9-433a-b99e-3f7820efefbc.png",
 "scene_alt": 'Hands opening a sterile gauze pouch beside tape and scissors',
 "title": "Dressings and wound care supplies for home use",
 "eyebrow": "For wound care",
 "h1": "Wound care supplies for home",
 "lead": [
   "A dressing box can show the size of the whole dressing, the pad inside it and the number in the box. When you compare packs, check which measurement appears on your care plan.",
   "Use the guides to [wound dressing types](/learn/wound-dressing-types) and [bandage types](/learn/bandage-types) to look up a name on the list. Your clinician decides which dressing to use and when to change it."
 ],
 "img": IMG + "hf_20260912_014655_fc63b5f4-f8cb-41c5-9e1d-bb51f3eb6a8a.png",
 "alt": "Surgical tape, gauze squares and sterile pouches",
 "supplies": "Compare dressings, gauze, tape, saline, gloves and bandages. Each product page lists the proposed options.",
 "pharmacy": "Any antibiotic or prescription ointment. If a wound is infected, that is a conversation with a doctor rather than a shopping list.",
 "compare_title": "What to check on a pack",
 "compare": [
   ('/shop/wound-care/non-adherent-dressings', 'Non-adherent dressings', 'Look for the contact layer and the dimensions of each dressing.'),
   ('/shop/wound-care/island-dressings', 'Island dressings', 'Check whether the measurement includes the adhesive border.'),
   ('/shop/wound-care/sterile-gauze-swabs', 'Gauze swabs', 'Compare the side length of each square and the number in the box.'),
   ('/shop/wound-care/fixation-tape', 'Fixation tape', 'Check the width of the tape separately from the length of the roll.'),
   ('/shop/diluents-swabs/sodium-chloride-sachets', 'Saline sachets', 'Look for the volume per sachet and the number of sachets per box.'),
   ('/shop/gloves-ppe/nitrile-examination-gloves', 'Nitrile gloves', 'Compare glove sizes and check whether the box count refers to individual gloves or pairs.'),
 ],
 "why_title": "Make a list from the labels",
 "why": [
   ("Start with the full name", "Copy the wording from the care plan or the original pack. Include details such as the material and whether the dressing has a border."),
   ("Keep the units", "Write the unit beside each measurement. A length in centimetres and a count of dressings can appear next to each other on the label."),
   ("Separate size from quantity", "Keep a column for the size of each item and another for the pack count. That makes it easier to compare boxes with similar names."),
   ("Check what you have", "Compare the labels on the packs at home with the list. Ask your clinician to clarify any differences before substituting a product."),
 ],
 "faq": [
   ("What if the size on my list is unclear?",
    "Ask your clinician whether the size refers to the pad or the whole dressing. Keep the original label handy so you can read out the full name."),
   ("Is this suitable after surgery?",
    "Follow the instructions you were discharged with. They are specific to your wound and they override any general list, including this one."),
   ("Do you sell antiseptics?",
    "No. Our planned range is medical consumables. Ask your pharmacist about products outside this range."),
   ("Where can I find storage information?",
    "Look for storage instructions on the box and the individual wrapper. Keep those details with the product if you put it away separately."),
   ("Can I buy just one box?",
    "Yes. No minimum order and no account. Buy a single box or a pallet, the price per unit is on the page either way."),
 ],
},
{
 "slug": "clinic-fit-out",
 "answer": "List the consumables kept in each treatment room separately from shared supplies. Record the item, size, pack count and storage location. Scheduled medicines are not something we supply.",
 "scene": FIXED + "4e3a9500-63d7-4842-9236-ba6b0f6152aa.png",
 "scene_alt": 'Restocking a wall-mounted glove dispenser in a treatment room',
 "title": "Treatment room supplies checklist for clinics",
 "eyebrow": "For clinics",
 "h1": "A treatment room supplies checklist",
 "lead": [
   "Start with the room layout. Walk from the couch to the drawers and the supply cupboard. Mark which items belong in this room and which the team will collect from a shared storeroom.",
   "Compare [gloves and PPE](/shop/gloves-ppe) by product and size. For needles already on your practice list, the [needle gauge chart](/learn/needle-gauge-chart) lets you check the gauge and diameter."
 ],
 "img": IMG + "hf_20260914_230049_f71776a5-56a5-45a2-9705-b71f8aae8c72.png",
 "alt": "A practice manager at a clinic reception counter",
 "supplies": "Browse couch roll, underpads, gloves, gauze, swabs and sharps containers. Product pages show proposed sizes and pack options.",
 "pharmacy": "Scheduled medicines and anything requiring a wholesaler licence. We supply the consumables around them.",
 "compare_title": "Compare treatment room supplies",
 "compare": [
   ('/shop/clinic-disposal/couch-roll', 'Couch roll', 'Compare the roll width with the space in the dispenser.'),
   ('/shop/clinic-disposal/blueys-underpads', 'Underpads', 'Record both dimensions so you can distinguish the square and rectangular options.'),
   ('/shop/gloves-ppe/nitrile-examination-gloves', 'Nitrile gloves', 'Give each glove size its own line in the room inventory.'),
   ('/shop/diluents-swabs/alcohol-swabs', 'Alcohol swabs', 'Check the number of sachets in a box and the number of boxes in a carton.'),
   ('/shop/wound-care/sterile-gauze-swabs', 'Gauze swabs', 'Compare the dimensions of each swab and the pack count.'),
   ('/shop/clinic-disposal/sharps-container-wall-mount', 'Wall mounted sharps containers', 'Check the capacity and the bracket listed for each model.'),
 ],
 "why_title": "Build a room inventory",
 "why": [
   ("Label each location", "Use the same names on the inventory and on the shelves. A room number and a drawer label can distinguish similar sets of supplies."),
   ("Choose a counting unit", "Record couch roll by the roll or by the carton. Keep the unit beside the quantity so the next person can count it the same way."),
   ("Mark shared supplies", "Give the shared cupboard its own section. This keeps the same unopened carton from appearing on every room list."),
   ("Review actual use", "Keep a dated record of what the team takes from the storeroom. Compare those counts with the opening list when you review quantities."),
 ],
 "faq": [
   ("Can I buy without a trade account?",
    "Yes. Prices are visible to everyone and there is no minimum order. A Clinic Portal account adds tiered pricing, account-only offers and standing orders, but it is not a gate."),
   ("Do you deliver to multiple sites?",
    "Not currently. Trade accounts and orders for separate sites are planned; ordering is not open yet."),
   ("How do I compare a box with a carton?",
    "Find the item count on the box and the box count on the carton. Multiply them to get the number of individual items in a full carton."),
   ("How do I keep it stocked?",
    "Always Stocked is a planned service, not an operating ordering or delivery service. See the Always Stocked page for current details."),
 ],
},
]

# The sentences in here that say a price is on the page are reworded while none
# is, from the one table in seo.py. Done here, at the source, because build.py,
# pagemeta.py and llms.py all read PAGES and must not disagree.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import seo as _SEO
PAGES = _SEO.unprice(PAGES)
