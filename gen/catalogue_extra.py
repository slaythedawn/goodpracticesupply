# The launch range, from the priority sourcing shortlist.
#
# Tab 1 of that shortlist is the Target 10, the complete self-injection kit, and
# every one of those ten already had a page. What was missing was most of tab 2.
# This module adds the twenty SKUs that had nowhere to land and the two
# categories they needed, and it is merged into CATEGORIES at the end of
# catalogue.py so none of the existing product copy is disturbed.
#
# Specs here are transcribed from the shortlist. Prices, codes and batch data are
# still invented: no factory has quoted yet.

from catalogue import P

# slug of the category to extend -> products to append
EXTRA_PRODUCTS = {

'syringes-needles': [
 P('Luer-slip syringes','luer-slip-syringes','luer','Slip tip, three part',
   'Compare 1mL, 3mL, 5mL and 10mL barrels with an unthreaded luer-slip tip. Boxes and cartons are listed separately.',
   'luer',
   [('1mL', ''), ('3mL', ''), ('5mL', ''), ('10mL', '')],
   [('Box of 100',1570),('Carton of 500',7010),('Carton of 1000',13280)],
   extra=[('Tip','Luer slip'),('Construction','Three part, siliconised'),('Sterilisation','Ethylene oxide'),('Single use','Yes')]),
],

'diluents-swabs': [
 P('Cotton wool balls','cotton-wool-balls','cotton','100% cotton, non-sterile',
   'Compare medium and large cotton wool balls with tipped applicators. The proposed packs range from bags of 500 to cartons of 5,000.',
   'cottonballs',
   [('Balls, medium', ''), ('Balls, large', ''), ('Tipped applicators', '')],
   [('Bag of 500',890),('Bag of 1000',1540),('Carton of 5000',6900)],
   extra=[('Material', '100% bleached cotton'), ('Sterility', 'Non-sterile')]),
],

'wound-care': [
 P('Adhesive plasters','adhesive-plasters','plasters','Plastic, fabric and blue options',
   'Compare assorted plastic and fabric plasters and a blue option. Boxes of 100 or 250 and cartons of 1,000 are planned.',
   'plasters',
   [('Plastic, assorted', ''), ('Fabric, assorted', ''), ('Blue detectable', '')],
   [('Box of 100',1290),('Box of 250',2840),('Carton of 1000',9900)],
   extra=[('Adhesive','Latex free acrylic'),('Pad','Low adherent'),('Sterility','Individually wrapped, sterile')]),

 P('Crepe bandages','crepe-bandages','bandages','Cotton crepe, 5 to 15cm',
   'Four widths of cotton crepe bandage are proposed, from 5cm to 15cm. Compare individual rolls, boxes of 12 and cartons of 72.',
   'bandage',
   [('5cm', ''), ('7.5cm', ''), ('10cm', ''), ('15cm', '')],
   [('Each',580),('Box of 12',1760),('Carton of 72',9520)],
   extra=[('Material','Cotton crepe'),('Stretch','Single direction'),('Sterility','Non-sterile')]),

 P('Cohesive bandage','cohesive-bandage','bandages','Self adherent, 4.5m stretched',
   'Compare three widths of self adherent bandage. The proposed length of 4.5m is measured with the roll stretched.',
   'cohesive',
   [('2.5cm', ''), ('5cm', ''), ('7.5cm', '')],
   [('Box of 12',2280),('Box of 24',4180),('Carton of 96',15600)],
   extra=[('Material','Latex free cohesive'),('Length','4.5m stretched'),('Fixation','Self adherent, no tape')]),

 P('Hydrocolloid and foam dressings','hydrocolloid-foam-dressings','dressings','10 x 10cm and adhesive border options',
   'Compare the proposed 10 x 10cm hydrocolloid and foam dressings. A third option is a foam dressing with an adhesive border.',
   'dressing',
   [('Hydrocolloid, 10 x 10cm',''),('Foam, 10 x 10cm',''),('Foam adhesive border','')],
   [('Box of 5',2450),('Box of 10',4590),('Carton of 50',20900)],
   extra=[('Packaging','Individual pouches'),('Hydrocolloid','10 x 10cm'),('Foam','10 x 10cm'),('Foam with adhesive border','Size to be confirmed')]),

 P('Silicone scar gel','silicone-scar-gel','dressings','Medical silicone, 15g tube',
   'Medical grade silicone in a tube, for closed and fully healed skin. It is not a dressing and it is not for open wounds. Follow the directions from whoever is managing the scar.',
   'scar',
   [('15g tube','The standard'),('30g tube','Larger areas')],
   [('Each',2990),('Box of 6',16400),('Box of 12',30800)],
   extra=[('Active','Medical grade silicone'),('Format','Self drying gel'),('Use','Closed, healed skin only')]),

 P('Sutures','sutures','procedure','3-0 and 4-0 on a cutting needle',
   'The proposed range pairs a reverse cutting needle with either nylon or absorbable thread in two sizes.',
   'suture',
   [('Nylon 3-0', ''), ('Nylon 4-0', ''), ('Absorbable 3-0', ''), ('Absorbable 4-0', '')],
   [('Box of 12',4290),('Box of 24',7980),('Carton of 72',22400)],
   extra=[('Needle','Reverse cutting, swaged'),('Sterility','Sterile, single use'),('Thread length','75cm')]),
],

'diagnostics': [
 P('Urinalysis strips','urinalysis-strips','strips','4 or 10 parameters, tube of 100',
   'The two proposed strip formats are labelled 4 parameter and 10 parameter. The 10 parameter option has ten pads. Both formats are listed in tubes of 100.',
   'urine',
   [('10 parameter', ''), ('4 parameter', '')],
   [('Tube of 100',2190),('Box of 5 tubes',9900),('Carton of 20 tubes',36800)],
   extra=[('Parameters', '4 or 10'), ('Read', 'Visual, against the tube chart'), ('Storage', 'Sealed, with desiccant')]),

 P('Otoscope ear specula','otoscope-ear-specula','covers','Disposable tips, 2.5mm and 4mm',
   'The proposed ear tips measure 2.5mm or 4mm. A mixed bag is also listed. Compatibility with individual otoscope models is still to be confirmed.',
   'specula',
   [('2.5mm', ''), ('4mm', ''), ('Mixed bag', '')],
   [('Bag of 100',1690),('Box of 500',7400),('Carton of 1000',13800)],
   extra=[('Sizes','2.5mm and 4mm'),('Sterility','Non-sterile, single use'),('Fitting','Check against your otoscope head')]),

 P('Blood glucose meter','blood-glucose-meter','meters','Meter only or starter kit',
   'Compare the meter on its own with a proposed starter kit including a lancing device and 10 test strips. Meter and strip compatibility is still to be confirmed.',
   'glucose',
   [('Meter only','You have strips'),('Starter kit','Meter, device, 10 strips')],
   [('Each',3490),('Box of 5',15900),('Carton of 20',58000)],
   extra=[('Sample','Capillary blood'),('Strips','Matched strips only'),('Memory','Last 500 readings')]),

 P('Tongue depressors','tongue-depressors','practice','Wooden, adult and paediatric',
   'Compare two proposed lengths of birch tongue depressor. Adult is listed at 150mm and paediatric at 140mm.',
   'depressor',
   [('Adult','150mm'),('Paediatric','140mm')],
   [('Box of 100',300),('Carton of 1000',2350),('Carton of 5000',10650)],
   extra=[('Material', 'Birch, smooth edged'), ('Sterility', 'Non-sterile'), ('Length', '150mm adult or 140mm paediatric')]),
],

'clinic-disposal': [
 P('Incontinence pads and pants','incontinence-pads','continence','Shaped pads and pull-up pants',
   'The pad options list absorbency, while the pull-up pants list size. Compare individual packs and cartons.',
   'continence',
   [('Pad, moderate', ''), ('Pad, maximum', ''), ('Pull-up, medium', ''), ('Pull-up, large', '')],
   [('Pack of 14',1890),('Carton of 4 packs',6900),('Carton of 8 packs',12900)],
   extra=[('Absorbency','Rated per line'),('Format','Shaped pad or pull-up'),('Sizing','By hip measurement')]),
],

}

# Two categories the shortlist needed that the site did not have.
EXTRA_CATEGORIES = [
{
 'slug':'hygiene-cleaning', 'name':'Hygiene & cleaning', 'count':14,
 'imgkey':'hand_wash',
 'alt':'A pump bottle of hand wash beside its refill',
 'intro':'Compare [liquid hand wash](/shop/hygiene-cleaning/hand-soap), interleaved towels, facial tissues and cotton wool rolls. Check the proposed refill volumes, folds and carton counts.',
 'filters':[('all','Everything'),('hands','At the basin'),('paper','Paper'),('cotton','Cotton')],
 'products':[
  P('Liquid hand wash','hand-soap','hands','500mL pump and 5L refill',
    'Compare pump bottles with 5L refills and cartons of two refills. The proposed range includes a pH neutral wash. Final formulations are still to be confirmed.',
    'handwash',
    [('pH neutral', ''), ('Other formulation', 'To be confirmed')],
    [('500mL pump',790),('5L refill',3290),('Carton of 2 x 5L',6200)],
    extra=[('Format', 'Pump bottle and bulk refill'), ('Formulation', 'To be confirmed')]),

  P('Interleaved hand towels','hand-towels','paper','Slimfold and ultraslim',
    'Compare two proposed folds of interleaved hand towel. Check the dispenser dimensions against the final towel measurements.',
    'towels',
    [('Slimfold', ''), ('Ultraslim', '')],
    [('Carton of 2400',4290),('Carton of 4000',6890)],
    extra=[('Fold', 'Slimfold or ultraslim'), ('Ply', '1 ply')]),

  P('Facial tissues','facial-tissues','paper','2 ply, flat or cube box',
    'Compare flat and cube boxes of two ply facial tissues. The planned carton sizes are 24 and 48 boxes.',
    'tissues',
    [('Standard box','100 sheets'),('Cube box','Fits a trolley')],
    [('Box of 100',190),('Carton of 24 boxes',3890),('Carton of 48 boxes',7200)],
    extra=[('Ply','2 ply'),('Sheets','100 per box'),('Format','Flat or cube box')]),

  P('Cotton wool rolls','cotton-wool-rolls','cotton','100% cotton, zig-zag roll',
    'A zig-zag roll you tear from rather than pre-formed balls, for when the piece you want is a different size every time.',
    'cottonroll',
    [('375g roll','The standard'),('500g roll','Larger')],
    [('Each',1090),('Box of 6',5900),('Carton of 12',10900)],
    extra=[('Material','100% bleached cotton'),('Format','Zig-zag roll'),('Sterility','Non-sterile')]),
 ],
},
{
 'slug':'taping-supports', 'name':'Taping & supports', 'count':11,
 'imgkey':'rigid_tape',
 'alt':'Three rolls of rigid zinc oxide strapping tape',
 'intro':'Compare rigid strapping, elastic adhesive bandages, kinesiology tape and knee high stockings. The [medical tape guide](/learn/medical-tape-types) explains the names on the roll.',
 'filters':[('all','Everything'),('rigid','Rigid'),('elastic','Elastic'),('compression','Compression')],
 'products':[
  P('Rigid strapping tape','rigid-strapping-tape','rigid','Zinc oxide, 13.7m roll',
    'Compare rigid strapping tape in 25mm, 38mm and 50mm widths. Each proposed roll is 13.7m long.',
    'rigid',
    [('25mm', ''), ('38mm', ''), ('50mm', '')],
    [('Each',700),('Box of 8',5060),('Carton of 48',28300)],
    extra=[('Adhesive','Zinc oxide'),('Stretch','Rigid, none'),('Length','13.7m')]),

  P('Elastic adhesive bandage','elastic-adhesive-bandage','elastic','EAB, 4.5m stretched',
    'Compare elastic adhesive bandage rolls in 50mm and 75mm widths. The proposed length of 4.5m is measured when stretched.',
    'eab',
    [('50mm', ''), ('75mm', '')],
    [('Each',1090),('Box of 6',5900),('Carton of 36',32400)],
    extra=[('Adhesive','Zinc oxide'),('Stretch','Elastic, lengthwise'),('Length','4.5m stretched')]),

  P('Kinesiology tape','kinesiology-tape','elastic','Cotton elastic, 5cm x 5m',
    'The proposed tapes have a cotton elastic backing and acrylic adhesive. Compare beige, black and blue rolls with pre-cut strips.',
    'kinesio',
    [('Beige', ''), ('Black', ''), ('Blue', ''), ('Pre-cut strips', '')],
    [('Roll',1580),('Box of 6 rolls',8380),('Bulk roll, 31.5m',7320)],
    extra=[('Material', 'Cotton elastic'), ('Adhesive', 'Acrylic, wave pattern')]),

  P('Compression stockings','compression-stockings','compression','Knee high, four sizes',
    'The proposed sizing chart uses ankle and calf measurements. The compression rating and measurements for each size still need confirmation.',
    'stockings',
    [('Small','By measurement'),('Medium','By measurement'),('Large','By measurement'),('Extra large','By measurement')],
    [('Pair',2490),('Box of 5 pairs',10900),('Carton of 20 pairs',39900)],
    extra=[('Compression', 'To be confirmed'), ('Length', 'Knee high'), ('Sizing', 'Ankle and calf measurement')]),
 ],
},
]

# Filter chips the new products need on categories that already existed.
EXTRA_FILTERS = {
 'diluents-swabs': [('cotton','Cotton wool')],
 'wound-care':     [('bandages','Bandages'),('plasters','Plasters'),('procedure','Procedure')],
 'diagnostics':    [('meters','Meters'),('practice','Practice items')],
 'clinic-disposal':[('continence','Continence')],
}
