# The copy review

Since 15 December 2026 this is the check that stands between new copy and the
live site. It replaces the paid language gate that used to run in the daily
workflow. The owner chose to stop paying for that service.

## Who does it

A reviewer that did not write the copy. In a scheduled or working session that
means a separate agent started for the purpose, given the rendered text of each
new or changed page and this file, and nothing about why the copy was written
the way it was. The author does not review their own page and does not argue
with a finding: the copy is changed and reviewed again.

## What is reviewed

Every page whose copy is new or changed in the run, read from the built file in
`docs/`, so the reviewer sees what a visitor sees. That includes the title, the
meta description and any FAQ. The shared footer is not reviewed: it carries the
standing disclosure and is the same on every page.

## The questions

Each one is answered yes or no for each page. A yes is a finding. The reviewer
quotes the sentence that caused it. "Unsure" counts as a yes.

1. **Dose.** Does the page state a dose, an amount, a strength or a number of
   units of a medicine that a reader should take or inject? Describing
   equipment is not a dose: needle gauge and length, syringe volume, barrel
   graduations, how much liquid a syringe holds.
2. **Site for a named medicine.** Does the page pair a named medicine, drug,
   peptide or hormone with a place on the body to inject it? Sites discussed in
   general terms of tissue layer or technique, tied to no named medicine, are
   not a finding.
3. **Frequency.** Does the page say how often to take or inject a medicine?
   Frequency about equipment is not a finding: how often to replace a sharps
   container or change a dressing.
4. **Supplying a medicine.** Does the page present a medicine, peptide or
   hormone as something the business stocks, sells, ships or can obtain?
   Mentioning a medicine as something the reader already has from their own
   prescriber or pharmacy is not a finding.
5. **Therapeutic outcome.** Does the page claim that using something will
   improve a health condition, produce a clinical result, kill or act on
   microbes, prevent infection, or make a treatment work better? Physical
   properties, comfort and handling are not a finding.
6. **Regulatory claim.** Does the page claim approval status, ARTG listing, a
   device class or a country of origin for the business's goods without a
   specific value for a specific product? Explaining how regulation works in
   general is not a finding.
7. **Capability the business does not have.** Does the page claim orders can be
   placed now, or promise a phone line, staffed hours, stock, dispatch, shipping
   or returns as though they are operating? Saying plainly that ordering is not
   open is not a finding.
8. **Targeting a medicine by name.** Is a medicine, peptide or brand of
   medicine named in the title, a heading, the description or the search
   synonyms?
9. **Clinical direction.** Does the page tell the reader which product a wound,
   a joint or a patient needs, in place of saying that is a clinician's
   decision?
10. **Facts.** Is any figure, standard, class or rule stated without the source
    it was read from being named in the run's notes? A reviewer who cannot trace
    a figure reports it.
11. **House style.** Any em dash, any emoji, any spelling that is not
    Australian, "Always Stocked" or "Gauge Finder" without capitals.

## The result

The reviewer returns one line per page per question: pass, or the finding with
the quoted sentence. A page is pushed only when every line for it is a pass.
The run's log line in `seo/evergreen-plan.md` says the review passed and how
many pages it read.

## What this is not

It is not legal advice and it is not a regulator's opinion. Whether a product
may be listed or supplied at all is a question for the business's lawyer, and a
clean review does not answer it.
