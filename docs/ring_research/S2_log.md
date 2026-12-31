# S2 log: Martin UAV / Shield AI V-BAT airframe (shape, flight, landing)

Scope: airframe shape, flight, landing only. No payload or military-use content recorded.

## Searches and reads
- Patent family (Google Patents): US9567071B1 read in full text; US9828090B2 read for claims and "ninety degrees" text; US10486808B2, US9365290B1 and US20170057632A1 read by --find only. US9902494B2 and US20170057633A1 listed, not opened. Claims differ per member; the description text is shared.
- Patent searches for fins, tail fin, vertical fin, and stabiliz* found no fins or tail-fin wording in the text read.
- UST 015 (Aug/Sep 2017), 84-page PDF, pp. 26-28 read: spec box, springs, carbon-Kevlar struts, 8 vanes with per-vane servo, spring feet, tip-over behaviour.
- Siemens/Martin case study (femto.eu copy, 5 pp.): read; CFD thrust figures.
- JSW Defence V-BAT brochure (PDF): read; 80%+ duct thrust claim, legs, winds, spec table conflicts.
- Shield AI V-BAT spec sheet (2026 PDF, page 1 only): read; height, span, landing zone, weather footnote.
- Shield AI product page search snippet: "four-leg landing gear" and "landing gear struts" wording. Page itself returned no usable text in --find (not recorded as read).
- DroneFront article on the Japanese loss: read; date, time, distance.
- ASME 2019 article: read; duct "about half of thrust" claim, trim and hover-recovery statements.
- SBIR award record 131943: read abstract text.
- Photo search (DVIDS, MEUEX III): search snippets only; the images were not opened. Not recorded as photo evidence.
- Video search: YouTube titles only (Martin "Making of the V-Bat" and "Confined Space" landing). Not opened. Not recorded.

## Blocked or not reached
- USCG page: HTTP 403. Not recorded as read.
- UASVision page (whistleblower / crash reports): HTTP 406. Not recorded as read.
- Investing.com copy of the Reuters report on >50 destroyed V-BATs: fetch failed earlier. Not recorded as read; the Reuters figures are only in search snippets and are not in found\S2.jsonl.
- S2-Q5 (truss-leg configuration with dated images): no dated source found in this session. Open.
- S2-Q3 (vane servo location relative to the duct wall): UST says each vane has its own servo; location not stated. Open.
- S2-Q2 ring OD and ring length: no source gives a duct diameter. Open.
- S2-Q6 thrust proof behind the 80% claim: no test source found. Open.

## Notes on the checker
- check.py flagged the family members as duplicate titles. Titles were changed to include the patent number. Family rows still share the same description text, and the log says so.
- Several "value not in quote" warnings are paraphrases. Each was read against its quote by hand; the quotes support the value. Left as paraphrase where the wording is clearer.
- One unsupported detail was removed: a place name for the Japanese loss that did not appear in the text read.

## Open questions for the lead
- S2-Q5 and the duct-diameter question need a different source (e.g., a detailed photo set or a technical paper).
- Dimension conflicts between company sources (span 2.9 m vs 3.8 m; height 3.8 m vs 2.9 m in the JSW brochure) are recorded as conflicts, not resolved.
