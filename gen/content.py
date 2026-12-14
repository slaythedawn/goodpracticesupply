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
{
 "slug": "glp-1-injections",
  'answer': 'Pen needles if your medicine comes in an injector pen, or insulin syringes if it comes in a vial, plus alcohol swabs and a sharps container. The medicine itself comes from your pharmacy on a script.',
 "scene": FIXED + "318e9be0-e636-449e-83c1-22856a30335c.png",
 "scene_alt": 'Laying out a swab and a capped syringe on a tray at a kitchen bench',
 "title": "What you need to inject a GLP-1 at home",
 "eyebrow": "For GLP-1",
 "h1": "Everything you need to inject a GLP-1 at home.",
 "lead": [
   "Your prescriber has started you on an injection and handed you a script. What nobody tells you is what else you need to actually do it.",
   "This is the list. Three things, about the price of a coffee a week, listed at a price you can see without an account. If the packaging numbers are new to you, [what the numbers on a needle mean](/learn/needle-numbers-explained) covers gauge and length, and [injecting under the skin](/learn/subcutaneous-technique) explains the angle and the skin pinch."
 ],
 "img": IMG + "hf_20260912_023904_ac99bf9d-40bb-4cb3-b197-e10d78b28291.png",
 "alt": "Three insulin syringes laid out beside their box",
 "supplies": "Syringes or pen needles, alcohol swabs and a sharps container.",
 "pharmacy": "The medicine itself. That comes from your pharmacy on a script, and we have nothing to do with it.",
 "sel_title": "How often do you inject?",
 "sel": [('weekly', 'Once a week'), ('twice', 'Twice a week'), ('daily', 'Every day')],
 "kit": [
   ('Pen needles, 32G 4mm', 'Fits every standard injector pen. If yours is a vial rather than a pen, swap these for 30G 8mm insulin syringes', 'Box of 100', 1890, 100, [4, 9, 30]),
   ('Alcohol swabs, 70% isopropyl', 'Two per injection, one for the pen tip and one for your skin', 'Box of 200', 890, 200, [8, 18, 60]),
   ('Sharps container, 1.4L', 'Required. Used needles cannot go in the kerbside bin anywhere in Australia', 'Each', 1250, 100, [4, 9, 30]),
 ],
 "why_title": "Why these, and not the others",
 "why": [
   ("A pen takes a pen needle", "If your medicine comes in a pre-filled injector, you need pen needles, not syringes. 32G 4mm is the shortest and finest on the Australian market, and it is the one most people get on with."),
   ("A vial takes a syringe", "If yours is a vial, you draw it up yourself with an insulin syringe. 30G 8mm is the usual choice. The Gauge Finder will confirm it in three questions."),
   ("Two swabs, not one", "One for the top of the vial or pen, one for your skin. Buying the 200 box rather than the 100 works out cheaper per swab and you will not run out mid-month."),
   ("The sharps container is not optional", "Used needles cannot go in household waste anywhere in Australia. Our guide to sharps disposal covers what each state does with a full container."),
 ],
 "faq": [
   ("Do I need a prescription to buy these?",
    "No. Syringes, needles, swabs and sharps containers are consumables and listed here at a price you can see without an account or a script. The medicine you are injecting is a different matter and comes from your pharmacy."),
   ("Is 4mm really long enough?",
    "For a pen injection into the fat layer, yes. Australian and international diabetes guidance has moved to the shortest needle available for exactly this reason: a short needle is very unlikely to reach muscle, whatever your body size."),
   ("What if I miss a dose?",
    "That is a question for your prescriber, not for us. We can only tell you what to inject with."),
   ("Will the box say what is inside?",
    "No. Everything ships in a plain unmarked box. Nothing on the outside indicates what it contains or who sent it."),
 ],
 "learn": [
   ("Guide · 6 min", "What the numbers on a needle mean", "Gauge, length and why the scale runs backwards."),
   ("Guide · 5 min", "Your first injection, step by step", "Before, drawing up, injecting, and what to do with the needle after."),
   ("Guide · 4 min", "Sharps disposal by state", "Where a full container goes, wherever you live."),
 ],
},
{
 "slug": "trt-injections",
  'answer': 'A drawing-up needle, a separate injecting needle, a luer-lock syringe, alcohol swabs, gauze and a sharps container. The testosterone is a prescription medicine and comes from your pharmacy.',
 "scene": FIXED + "7f9a2187-56bf-4b60-81ea-59230329df49.png",
 "scene_alt": 'Two capped needles, two swabs and a vial laid out in a row on a bathroom counter',
 "title": "TRT injection kit: needles, syringes and swabs",
 "eyebrow": "For TRT",
 "h1": "Supplies for injecting testosterone at home.",
 "lead": [
   "Whether you inject into muscle or under the skin, the consumables are the part your prescriber does not hand you.",
   "Two needles per injection, one to draw and one to inject, plus the syringe and the swabs. Here is the whole list. [What the numbers on a needle mean](/learn/needle-numbers-explained) explains why the two are different gauges, and [reading a syringe](/learn/reading-a-syringe) covers the scale on the barrel."
 ],
 "img": IMG + "hf_20260912_014655_90258385-316a-41e3-ad9d-cb1d75f7eda4.png",
 "alt": "A glass vial beside a carton and foil swab sachets",
 "supplies": "Syringes, drawing-up and injecting needles, swabs, gauze and a sharps container.",
 "pharmacy": "The testosterone itself. It is a prescription medicine, it comes from your pharmacy, and we do not supply it in any form.",
 "sel_title": "How often do you inject?",
 "sel": [('ten', 'Every ten days'), ('weekly', 'Once a week'), ('twice', 'Twice a week')],
 "kit": [
   ('Luer-lock syringes, 3mL', 'Lock fitting, so the needle cannot pop off under pressure', 'Box of 100', 3250, 100, [3, 4, 9]),
   ('Drawing-up needles, 21G 38mm', 'Wide bore, to get a thick oil out of the vial quickly', 'Box of 100', 1950, 100, [3, 4, 9]),
   ('Injecting needles, 25G 25mm', 'For intramuscular. Swap to 30G 8mm if you inject subcutaneously', 'Box of 100', 1950, 100, [3, 4, 9]),
   ('Alcohol swabs, 70% isopropyl', 'Vial top and injection site, every time', 'Box of 200', 890, 200, [6, 8, 18]),
   ('Sharps container, 1.4L', 'Two needles per injection fills it faster than you expect', 'Each', 1250, 100, [6, 8, 18]),
 ],
 "why_title": "Why two needles per injection",
 "why": [
   ("Draw with a wide one", "A 21G pulls a viscous oil out of the vial in seconds rather than a minute, and it saves your patience. It is far too wide to inject with."),
   ("Inject with a fine one", "Swap to a fresh 25G before you inject. Drawing through a rubber stopper blunts a tip, and a blunt needle is what makes an injection hurt."),
   ("Lock the fitting", "A luer-lock screws on. A slip fitting can separate under the pressure it takes to push an oil, which is a mess you only need once."),
   ("Length follows the route", "Into muscle needs to reach muscle, so 25mm or 38mm depending on where you inject and your build. Under the skin needs the opposite. Your prescriber will have told you which route."),
 ],
 "faq": [
   ("What goes in a TRT injection kit?",
    "A luer-lock syringe, a wide drawing-up needle, a finer injecting needle, alcohol swabs, gauze and a sharps container. That is the list on this page, sized by how often you inject. The testosterone is not part of it. It is a prescription medicine and it comes from your pharmacy."),
   ("Do you sell testosterone?",
    "No. We supply consumables only. We do not stock peptides, hormones or any prescription medicine, and we never will. Your script is filled at a pharmacy."),
   ("Intramuscular or subcutaneous?",
    "That is your prescriber's call and it changes which needle you want. If you have been told subcutaneous, swap the 25G 25mm in this list for a 30G 8mm."),
   ("How many injections will a vial give me?",
    "That depends on your dose, which we do not know and should not guess at. Work it out with your prescriber, then use the frequency selector above to size the consumables."),
   ("Can I reuse a needle?",
    "No. A needle is single use, it blunts on first pass, and reuse is how injection sites get damaged. This is one of the reasons we sell them in hundreds rather than tens."),
 ],
 "learn": [
   ("Guide · 7 min", "How to inject intramuscularly", "Sites, angle, and how to avoid the ones that bruise."),
   ("Guide · 5 min", "Rotating injection sites", "Why it matters more than technique over a year."),
   ("Guide · 6 min", "Reading a syringe", "Units, millilitres, and the mistake almost everyone makes once."),
 ],
},
{
 "slug": "peptide-reconstitution",
  'answer': 'Bacteriostatic water, a vial adapter or drawing-up needle, U-100 insulin syringes and alcohol swabs. Our range is the diluent and the equipment, never the compound, which comes from your pharmacy.',
 "scene": FIXED + "605f50a3-8fe6-479d-b0b0-7fda0ab96fd4.png",
 "scene_alt": 'Hands holding a vial and a syringe above a clean bench',
 "title": "Bacteriostatic water and reconstitution supplies",
 "eyebrow": "For reconstitution",
 "h1": "What you need to reconstitute a powder.",
 "lead": [
   "A lyophilised powder is useless until it is mixed, and mixing it badly wastes the vial.",
   "Bacteriostatic water, something to move it with, and something fine enough to draw the result. That is the whole kit, and [reading a syringe](/learn/reading-a-syringe) is worth five minutes before you measure anything. The [syringes and needles](/shop/syringes-needles) range has both the blunt fill and the fine one."
 ],
 "img": IMG + "hf_20260912_014655_c87ec5d7-96f6-4729-b6ef-fc062184ab3f.png",
 "alt": "A box of insulin syringes with three laid in front",
 "supplies": "Bacteriostatic water, vial adapters, drawing-up needles, insulin syringes and swabs.",
 "pharmacy": "Whatever is in the vial you are reconstituting, and sterile water for injection if that is what you were told to use. Our range is the diluent and the equipment, never the compound, and we do not stock peptides in any form.",
 "sel_title": "How many vials a month?",
 "sel": [('one', 'One vial'), ('two', 'Two vials'), ('four', 'Four vials')],
 "kit": [
   ('Bacteriostatic water, 10mL', 'Benzyl alcohol preserved, in a multi-dose vial', 'Each', 1450, 1, [1, 2, 4]),
   ('Vial adapters', 'Transfers without coring the stopper or bending a needle', 'Pack of 10', 1690, 10, [1, 2, 4]),
   ('Drawing-up needles, 21G 38mm', 'If you would rather transfer with a needle than an adapter', 'Box of 100', 1950, 100, [1, 2, 4]),
   ('Insulin syringes, 31G 8mm', 'Fine graduations, for measuring a small volume accurately', 'Box of 100', 2450, 100, [10, 20, 40]),
   ('Alcohol swabs, 70% isopropyl', 'Both stoppers, every single time', 'Box of 200', 890, 200, [20, 40, 80]),
 ],
 "why_title": "The part that goes wrong",
 "why": [
   ("Down the wall, not onto the powder", "Aim the stream at the inside of the glass and let it run down. A jet straight into the cake shears it, and what you get back is cloudy."),
   ("Swirl, never shake", "Roll the vial between your palms until it clears. Shaking foams it, and foam is protein that is no longer doing anything useful."),
   ("Use the water you were given", "Bacteriostatic water and sterile water are different products with different rules once opened. Which one, and how long it keeps, is on the label and in what your pharmacy told you."),
   ("Measure in the right syringe", "A 1mL insulin syringe has graduations fine enough to read a small volume. A 3mL syringe does not, and guessing between marks is how a dose goes wrong."),
 ],
 "faq": [
   ("Do you sell peptides?",
    "No, and we will not. Our range is medical consumables: bacteriostatic water, syringes, needles, vial adapters and swabs. What you put in the vial is between you and your prescriber."),
   ("How much water do I add?",
    "We cannot tell you that. It depends entirely on the compound and the dose you have been prescribed, and getting it wrong changes every subsequent measurement. Ask the person who prescribed it."),
   ("How long does a reconstituted vial last?",
    "That depends on what is in it, not on the water. Follow the storage direction you were given with the vial."),
   ("Why an adapter instead of a needle?",
    "Repeatedly pushing a needle through the same stopper can core out a plug of rubber into the vial. An adapter seats once and gives you a clean luer port to work through."),
 ],
 "learn": [
   ("Guide · 8 min", "Reconstituting a powder", "The full method, start to finish, with the common errors."),
   ("Guide · 5 min", "Storing supplies correctly", "What needs a fridge, what does not, and what light ruins."),
   ("Guide · 4 min", "Batch and expiry explained", "Reading a carton, and what the dates actually govern."),
 ],
},
{
 "slug": "diabetes-at-home",
  'answer': 'Test strips and lancets that match your meter, U-100 syringes or pen needles, alcohol swabs and a sharps container. Insulin comes from your pharmacy, and some consumables are subsidised through the NDSS.',
 "scene": FIXED + "8d04232a-9f64-47a0-a0ce-0ca76aa388b1.png",
 "scene_alt": 'A monitor, test strips and lancets on a kitchen table beside a mug of tea',
 "title": "Insulin syringes, pen needles and diabetes supplies",
 "eyebrow": "For diabetes",
 "h1": "The consumables side of managing diabetes.",
 "lead": [
   "Syringes, pen needles, lancets and strips are the parts you get through fastest and think about least, right up until the box is empty on a Sunday.",
   "Order what you need in whatever quantity you need, see the price before you buy, and set it to arrive before you run out. [29G, 30G or 31G](/learn/gauge-comparison) covers which pen needle to pick, and [what ARTG listing actually means](/learn/artg-explained) explains the approval wording you will see on a carton."
 ],
 "img": IMG + "hf_20260912_014655_b20c505c-894a-4948-a4ec-b6811facc908.png",
 "alt": "Test strips, safety lancets and a monitoring device",
 "supplies": "Syringes, pen needles, lancets, swabs and sharps containers.",
 "pharmacy": "Insulin itself, which is a prescription medicine from your pharmacy. Some consumables are also subsidised through the National Diabetes Services Scheme, and it is worth checking what you are entitled to there first.",
 "sel_title": "How many injections a day?",
 "sel": [('one', 'One a day'), ('two', 'Two to three'), ('four', 'Four or more')],
 "kit": [
   ('Pen needles, 32G 4mm', 'Or 30G 8mm insulin syringes if you draw from a vial', 'Box of 100', 1890, 100, [30, 75, 120]),
   ('Safety lancets, 28G', 'Single use, retracting, so they cannot be used twice by accident', 'Box of 100', 2290, 100, [30, 60, 120]),
   ('Alcohol swabs, 70% isopropyl', 'For the site and the pen tip', 'Box of 200', 890, 200, [60, 150, 240]),
   ('Sharps container, 1.4L', 'Fills faster at four injections a day than at one', 'Each', 1250, 100, [30, 75, 120]),
 ],
 "why_title": "Small decisions that add up",
 "why": [
   ("A new needle every time", "Reusing a pen needle bends the tip into a hook, and a hooked tip tears rather than pierces. It is the single biggest cause of lumpy injection sites over years."),
   ("Rotate, and keep rotating", "Same spot every day builds lipohypertrophy, and insulin absorbs unpredictably from scarred tissue. A rotation you actually follow beats a perfect one you do not."),
   ("Buy the bigger box", "A box of 100 is not much more than a box of 30 and it removes the Sunday night problem entirely. Always Stocked will ship it before you run low if you would rather not think about it."),
   ("Check the NDSS first", "If you are registered, some of this is subsidised and you should use that. We are for what falls outside it, or for when you need something today."),
 ],
 "faq": [
   ("Do I need an account to buy?",
    "No. No account, no minimum order, and the price is on the page before you commit to anything."),
   ("Are these the same as the pharmacy ones?",
    "They come from the same manufacturers that supply Australian hospital tenders and the major pharmacy groups. Where a product is ARTG listed, the listing is shown on its own page as a data field rather than as a claim about the site."),
   ("Can I get these faster?",
    "Picking and dispatch is from Sydney, and delivery is free over $99 Australia wide."),
   ("What do I do with a full sharps container?",
    "It depends which state you are in. Our sharps disposal guide covers all eight, because the rules genuinely differ."),
 ],
 "learn": [
   ("Guide · 6 min", "What the numbers on a needle mean", "Gauge and length, in plain words."),
   ("Guide · 5 min", "Rotating injection sites", "A rotation that survives contact with real life."),
   ("Guide · 4 min", "Sharps disposal by state", "Eight states, eight sets of rules."),
 ],
},
{
 "slug": "wound-care-at-home",
  'answer': 'Sterile saline, gauze, a dressing suited to the wound, fixation tape, gloves and a bandage if it needs holding. Prescription ointments and an infected wound are a conversation with a doctor.',
 "scene": IMG + "hf_20260914_230049_24792f15-cbd9-433a-b99e-3f7820efefbc.png",
 "scene_alt": 'Hands opening a sterile gauze pouch beside tape and scissors',
 "title": "Dressings and wound care supplies for home use",
 "eyebrow": "For wound care",
 "h1": "Dressing a wound at home, properly.",
 "lead": [
   "After a procedure, a burn or a slow healing graze, the chemist aisle gives you plasters and not much else.",
   "This is what a treatment room would actually use, in quantities that make sense for one person. [Storing supplies correctly](/learn/storing-supplies) matters more here than most people expect, because a dressing that has been opened or kept badly is no longer sterile. [Wound dressing types](/learn/wound-dressing-types) is the guide to what each kind of dressing is, and [bandage types](/learn/bandage-types) covers what holds one on."
 ],
 "img": IMG + "hf_20260912_014655_fc63b5f4-f8cb-41c5-9e1d-bb51f3eb6a8a.png",
 "alt": "Surgical tape, gauze squares and sterile pouches",
 "supplies": "Dressings, gauze, tape, saline, gloves and bandages.",
 "pharmacy": "Any antibiotic or prescription ointment. If a wound is infected, that is a conversation with a doctor rather than a shopping list.",
 "sel_title": "How often are you changing it?",
 "sel": [('twice', 'Twice a week'), ('second', 'Every second day'), ('daily', 'Every day')],
 "kit": [
   ('Non-adherent dressings, 7.5 x 10cm', 'Lifts off without taking the new tissue with it', 'Box of 50', 2650, 50, [9, 15, 30]),
   ('Gauze swabs, sterile, 7.5cm', 'For cleaning, and for padding under a dressing', 'Box of 100', 1450, 100, [18, 30, 60]),
   ('Saline sachets, 30mL', 'Single use, so what you clean with is never the problem', 'Box of 50', 1890, 50, [9, 15, 30]),
   ('Fixation tape, 2.5cm', 'Holds without pulling skin off when it comes away', 'Roll', 690, 8, [2, 2, 4]),
   ('Nitrile gloves, powder free', 'Clean hands are not the same as clean hands in gloves', 'Box of 100', 1990, 100, [18, 30, 60]),
 ],
 "why_title": "What a treatment room does differently",
 "why": [
   ("Non-adherent, always", "A plain gauze pad dries into the wound bed and takes the new tissue off when you pull it. A non-adherent contact layer is the single biggest upgrade over a chemist plaster."),
   ("Saline, not antiseptic", "Routine cleaning is saline. Antiseptics are cytotoxic to the cells doing the healing, which is why clinics reach for them far less than people expect."),
   ("Single use sachets", "A big bottle of saline is contaminated the moment it is opened and then used over a fortnight. Sachets cost slightly more and remove that entirely."),
   ("Change it less than you think", "Clinics change a dressing less often than most people expect, and the pack or the practitioner will say how often. Follow that rather than instinct."),
 ],
 "faq": [
   ("How do I know if it is infected?",
    "Spreading redness, heat, increasing pain, or discharge with an odour. None of that is something to manage from a supply list. See a doctor."),
   ("Is this suitable after surgery?",
    "Follow the instructions you were discharged with. They are specific to your wound and they override any general list, including this one."),
   ("Do you sell antiseptics?",
    "No. Skin antiseptics such as chlorhexidine and povidone iodine are on the Australian register as medicines, so they come from a pharmacy. Our range is consumables."),
   ("Can I buy just one box?",
    "Yes. No minimum order and no account. Buy a single box or a pallet, the price per unit is on the page either way."),
 ],
 "learn": [
   ("Guide · 6 min", "Choosing a dressing", "Contact layers, absorbency, and when to change."),
   ("Guide · 5 min", "Storing supplies correctly", "Sterility has an expiry, and so does the pouch."),
   ("Guide · 4 min", "Batch and expiry explained", "What the dates on a sterile pouch govern."),
 ],
},
{
 "slug": "clinic-fit-out",
  'answer': 'Every consumable in the room: gloves and PPE, syringes and needles, swabs and prep, dressings, diagnostics, couch roll and sharps disposal. Scheduled medicines are not something we supply.',
 "scene": FIXED + "4e3a9500-63d7-4842-9236-ba6b0f6152aa.png",
 "scene_alt": 'Restocking a wall-mounted glove dispenser in a treatment room',
 "title": "Setting up a treatment room, consumables list",
 "eyebrow": "For clinics",
 "h1": "Fitting out a treatment room from scratch.",
 "lead": [
   "Equipment gets the attention and the budget. The consumables are what you notice missing on your first morning of patients.",
   "This is the list per room, priced, with no account needed to see it. [The needle gauge chart](/learn/needle-gauge-chart) is the quick reference for stocking the drawer, and [gloves and PPE](/shop/gloves-ppe) covers the barrier side of the same room."
 ],
 "img": IMG + "hf_20260914_230049_f71776a5-56a5-45a2-9705-b71f8aae8c72.png",
 "alt": "A practice manager at a clinic reception counter",
 "supplies": "Every consumable in the room, from couch roll to sharps disposal.",
 "pharmacy": "Scheduled medicines and anything requiring a wholesaler licence. We supply the consumables around them.",
 "sel_title": "How many treatment rooms?",
 "sel": [('one', 'One room'), ('two', 'Two rooms'), ('four', 'Four rooms')],
 "kit": [
   ('Couch roll, 50cm', 'Perforated, six to a carton. The thing you run out of first', 'Carton of 6', 4250, 6, [6, 12, 24]),
   ('Nitrile gloves, powder free', 'Three sizes, because your staff are not one size', 'Box of 100', 1990, 100, [300, 600, 1200]),
   ('Alcohol swabs, 70% isopropyl', 'Every room, every drawer', 'Box of 200', 890, 200, [400, 800, 1600]),
   ('Gauze swabs, sterile, 7.5cm', 'Procedures, spills and everything unplanned', 'Box of 100', 1450, 100, [100, 200, 400]),
   ('Sharps containers, 5L', 'Wall bracketed, one per room, no exceptions', 'Each', 2450, 250, [250, 500, 1000]),
   ('Blueys, 60 x 90cm', 'Protects the couch and the floor under it', 'Box of 50', 3890, 50, [50, 100, 200]),
 ],
 "why_title": "What practice managers tell us",
 "why": [
   ("Order the boring things in bulk", "Couch roll, gloves and swabs are the three lines that run out mid clinic. They are also the cheapest to over order, so they are the wrong place to be lean."),
   ("One sharps container per room", "Carrying a sharp between rooms is the single most common way staff get injured. A bracketed container at the point of use removes the walk entirely."),
   ("Three glove sizes, not one", "A box of mediums is a false economy the first time someone with large hands tears through four pairs in a morning."),
   ("Trade pricing without the wait", "Open a Clinic Portal account for tiered pricing and account-only offers. Approval takes one business day, and you can keep buying at retail in the meantime."),
 ],
 "faq": [
   ("Can I buy without a trade account?",
    "Yes. Prices are visible to everyone and there is no minimum order. A Clinic Portal account adds tiered pricing, account-only offers and standing orders, but it is not a gate."),
   ("Do you deliver to multiple sites?",
    "Yes, on a trade account. Set the sites once and order against each of them separately."),
   ("Can you help with the list itself?",
    "Practice setup is one of the enquiry types on our contact form. Tell us the rooms and the disciplines and we will send back a list you can edit."),
   ("How do I keep it stocked?",
    "Always Stocked connects to your practice software or to a rhythm you set, watches consumption, and ships before a line runs low. It is software, not a subscription, and there is no lock in."),
 ],
 "learn": [
   ("Guide · 5 min", "What ARTG listing means", "Which classes need it and which do not."),
   ("Guide · 6 min", "Sharps disposal for clinics", "Contracted collection, and what it costs."),
   ("Guide · 4 min", "Storing supplies correctly", "Stock rotation that survives a busy week."),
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
