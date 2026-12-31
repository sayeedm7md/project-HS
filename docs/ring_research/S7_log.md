# S7 search log (classic shrouded/ducted-propeller reports, ring-wing and ducted-fan aircraft, books)

Status: PARTIAL. 9 sources recorded in `found\S7.jsonl`. The target was 30-45 sources and 6-10 books. Four books are recorded. Not done: most of the NASA list, most of the paper list, five of the ten named aircraft, and the book list beyond four.

## Tools and routes used

- NASA NTRS PDFs via `read.py --find` and `read.py --page 1`. Text extraction from these PDFs is poor (raw PDF drawing operators). Quotes that did not match the extracted text were removed (see the S7 records' `limits`).
- NTRS was intermittently unreachable (network timeouts, many retries) for N019 (19980227999), N020 (19620001045) and the Doak VZ-4 fan report (19630004807).
- `lit.py doi` for: 10.4050/sm-2010-iplc-4988 (Colman & Suzuki, 2010), 10.1017/aer.2019.164 (Zhang & Barakos, 2020), 10.4050/vfs-f60-000007 (Martin & Tung, 2004). Metadata confirmed.
- `read.py` on https://doi.org/10.1017/aer.2019.164 (Zhang & Barakos): reference list read; the review body was not read.
- Web search for: Sacks & Burnell 1962; Hiller VZ-1; Gessow & Myers book; Leishman book; Hoerner fluid-dynamic drag; Stepniewski & Keys; Johnson Helicopter Theory; Prouty; Hoerner & Borst fluid-dynamic lift; Doak VZ-4; Bell X-22; Honeywell T-Hawk.

## Opened and recorded (in found\S7.jsonl)

| ID | Work | Note |
|---|---|---|
| S7-001 | Platt 1948, NACA-RM-L7H25 (N002) | opened; findings withdrawn (quote unmatched) |
| S7-002 | Kruger 1949, NACA-TM-1202 (N003) | opened; findings withdrawn (quote unmatched) |
| S7-003 | Taylor 1958, NACA-TN-4126 (N017) | opened; findings withdrawn (quote unmatched) |
| S7-004 | Martin & Tung 2004, 10-inch ducted rotor UAV (S7-C006; NTRS copy 20050009943) | opened; 1 finding kept (hover efficiency vs tip gap, matched quote); 2 others withdrawn (quotes unmatched) |
| S7-005 | Gessow & Myers, Aerodynamics of the Helicopter (Google Books page) | contents only |
| S7-006 | GlobalSecurity.org, Hiller VZ-1 / YHO-1E (secondary web summary) | 2 findings matched |
| S7-007 | Leishman, Principles of Helicopter Aerodynamics, 2nd ed. (Cambridge front matter PDF) | front matter only |
| S7-008 | Hoerner, Fluid-dynamic Drag, 1965 reprint (Google Books page) | preview only |
| S7-009 | Prouty, Helicopter Performance, Stability, and Control, Krieger 2005 reissue (Google Books page) | blurb only |

## Opened but not recorded

- N013 Parlett 1955 NACA-TN-3547: title and author confirmed on page 1; no data extracted.
- N001 Parisen 1948 NACA-TN-1745: opened; keyword search for shroud/thrust gave no matches (possibly scanned or wrong file).
- N021 Goodson & Grunwald 1962 NASA-TN-D-995: only figure captions extracted ("shroud chord, exit diameter ... forces").
- N027 Gamse & Mort 1967 NASA-TN-D-4142: keyword search returned nothing.
- S7-C005 Zhang & Barakos 2020 review: only the reference list was read. The abstract is in the candidate list, not confirmed by opening. Not recorded as a source.
- Ohanian 2011, Virginia Tech dissertation "Ducted Fan Aerodynamics and Modeling..." (vtechworks 10919/27687): opened, 203 pages. Found "larger bell-mouth shaped lips" but no measured hover/static numbers confirmed. Not recorded; strong candidate for a second pass (search "figure of merit" and "hover" failed).

## Blocked routes

- Akturk & Camci tip-clearance papers, doi 10.1115/1.4023468 (S7-C007) and 10.1115/gt2011-46356 (S7-C009): HTTP 403.
- ScienceDirect Sacks & Burnell 1962 (pii 0376042162900179): HTTP 403.
- hiller.org flying-platform page: HTTP 403.
- SAE SM-2010-IPLC-3393 (Honeywell T-Hawk wind tunnel): HTTP 403.
- Open Library (book records): human-verification page, not used.
- Dover store pages (Johnson, Helicopter Theory, 9780486682303): HTTP 429. Johnson is not confirmed as a read source.
- Princeton catalogue record for Hoerner & Borst 2nd ed.: no readable text.
- RMIT catalogue record for Stepniewski & Keys (1984): scanned stub, no text. Stepniewski & Keys is not confirmed as a read source.
- NTRS (see above) for N019, N020, Doak VZ-4 fan 19630004807.

## Leads found but not opened (for the next round)

- Sacks, A.H. & Burnell, J.A. (1962) "Ducted propellers: a critical review of the state of the art", Progress in Aerospace Sciences 3, pp. 85-135 (DOI 10.1016/0376-0421(62)90017-9 per ADS listing). The most important missing review. Access blocked (ScienceDirect 403); try ADS record or a library copy.
- Doak VZ-4DA ducted fan static/aerodynamic test, NTRS 19630004807 (fan 48 in, shroud 33 in long, thickness ratio about 16 %). Also NTRS 19740076584 (same fan, later report). Retry when NTRS is reachable.
- Goodson & Grunwald 1962, "Aerodynamic characteristics of a powered semispan tilting-shrouded-propeller VTOL model in hovering and transition flight", NASA TN D-981 (cited by Zhang & Barakos 2020). Not in the candidate list; not opened.
- Pereira, J.L. (2008), "Hover and Wind-Tunnel Testing of Shrouded Rotors for Improved Micro Air Vehicle Design", PhD thesis (cited by Zhang & Barakos 2020). Not opened.
- Akturk & Camci (2010), "Double Ducted Fan (DDF) as a novel ducted fan inlet lip separation control device", IPLC 2010 (cited by Zhang & Barakos 2020). Not opened.
- Bell X-22 (four tilting ducted fans, first flight 17 March 1966): Wikipedia and aerospaceweb pages found in search; not opened as a source; no primary test report reached.
- Honeywell T-Hawk: Yu 2013 (core.ac.uk 74409306) and AIAA 2010-1052 (Compact method for ducted fan aerodynamics, RQ-16 flight-test comparison) found in search; not opened.
- Virginia Tech: Ohanian dissertation (above).
- Remaining N-list: N004-N012, N014-N016, N018, N022-N026, N028-N107 not opened this session.
- Remaining paper list (S7-C014, C017, C033, C040, C050, C062, C069, C075, C084, C136): not opened.

## Question coverage

- S7-Q1 (definitions): partly; Kruger (S7-002) and Hoerner/Leishman/Gessow (S7-005,007,008) are pointers, not confirmed definitions. Still open: exact shroud-thrust factor definition in Platt/Kruger, Sacks & Burnell.
- S7-Q2 (static tests with geometry and clearance): Martin & Tung (S7-004) gives tip-gap sensitivity; Platt, Kruger and Taylor were opened but their numbers were withdrawn. Open: Doak fan report (NTRS 19630004807) and Parlett N013 data.
- S7-Q3 (powered shrouds at high incidence, drag/normal force/pitch): not answered. Parlett N013 and Goodson N021 need data extraction.
- S7-Q4 (annular-wing and ring-tail moments): not answered. Colman & Suzuki S7-C004 (600 mm annular wing) is on the list but not opened (DOI metadata only).
- S7-Q5 (similar aircraft with verified test history): partly. Hiller VZ-1 (S7-006, secondary only). Doak VZ-4, X-22, T-Hawk: search leads only. Coleoptere, Cypher, iSTAR, GoldenEye, FanTail, SNECMA: not searched.
- S7-Q6 (hover and transition data for similar aircraft): not answered.
- S7-Q7 (original report behind repeated results): Platt/Kruger/Taylor are the originals found; their numbers were not verified. Martin & Tung record is the NTRS copy of the VFS paper: same work.
- S7-Q8 (archive lists, missing appendices): the NASA list itself and Zhang & Barakos references were used as pointers. Nothing else yet.

## Stop status

Stopped early because the session ran out of practical routes: NTRS intermittently unreachable, many publisher pages blocked (403/429), and text extraction from NASA PDFs unreliable. Not the handbook stop rule (which needs a full round with fewer than 2 new works and a second try on every question). Next steps: retry NTRS for N019, N020, N021, N027 and the Doak report; open the Sacks & Burnell review through a library route; search for the ten named aircraft; get the Johnson and Stepniewski book records through a library or publisher page that is not blocked.

## Round 2 status (archive.org mirror, djvu text)

Records added: S7-010 (N013), S7-011 (N014), S7-012 (N027), S7-013 (N021), S7-014 (N022), S7-015 (N019), S7-016 (N020), S7-017 (N018). S7-001, S7-002 and S7-003 were completed from their NASA texts. 17 sources in found\S7.jsonl; check.py --quotes gives 0 problems.

Not done this round:
- Item 2: N007, N008, N009, N010, N012, N016 and N025 were downloaded and read at SUMMARY level only (no record written; topics are vertically rising airplane stability, Convair XFY-1 and tail-sitter transition, duct vane trim). N023, N024, N026 and N030 returned HTTP 503 from archive.org and need a retry. The Doak compilation (19630004807, NASA V/STOL conference 1960) is a general paper with no Doak-specific numbers, so it is not recorded. TN D-981 (Goodson & Grunwald) is not fetched.
- Item 3: Coleoptere, Cypher, T-Hawk, iSTAR, GoldenEye, FanTail, X-22 and VZ-4 have no record. Only the Hiller VZ-1 secondary summary (S7-006) exists.
- Item 4: books stopped at Leishman, Hoerner and Prouty. Johnson and Stepniewski & Keys are unconfirmed (429 and no text).
- Item 5: ring thrust and drag theory is not written. Nothing was copied from a source for it.
- N002 (S7-001) notes the open propeller was stalled; the NASA text gives the 48 in shrouded and 49 in open diameters.

## Simulator checking table

Unknown cells empty. Plot readings are not taken; ratios come from text only.

| report | diameter | lip/D | length/D | gap/D | exit area ratio | speed | thrust | power | ringed/open ratio at equal power | page |
|---|---|---|---|---|---|---|---|---|---|---|
| N002 Platt 1948 RM L7H25 | shrouded 48 in; open 49 in | | | | up to ~1.3 (OCR, unconfirmed) | static | | | ~2x (open propeller stalled) | p. 1 |
| N003 Kruger 1949 TM 1202 | | | | | | static | | | | text |
| N013 Parlett 1955 TN 3547 | shroud 18 in ID | ~2/3 D (stated) | shroud 12.25 in | | | 0 to 56 ft/s | | | | p. 1-2, fig. 7 (trend only) |
| N014 Lovell 1955 RM L55B17 | fans ~14 in | | duct 4 ft | | | hover | | 2 x 5 hp | | p. 5 |
| N017 Taylor 1958 TN 4126 | | lip R/D below 0.06 severe loss | shroud behind 1.03D to 0.03D small loss | 1/16 in = 0.0039D | 1.5 (50% area: -7% efficiency) | static | | | +15-20% vs momentum theory (T/Tu) | p. 5-7 |
| N021 Goodson & Grunwald 1962 TN D-995 | duct chord 0.859 ft | | | | | J 0 to 0.595 | | | | p. 1 |
| N022 Mort 1965 TN D-3122 | | | | | | 0-140 kn | | | | p. 1 |
| N019 Parlett 1961 TN D-920 | fans 28 in (about 1/3 scale) | | | | | 30 kn ref | | | | p. 2-3 |
| N020 Mort & Yaggy 1962 TN D-1301 | 4 ft (1219 mm) | | | | | 0-100 kn | | | | p. 1-2 |
| N027 Gamse & Mort 1967 TN D-4142 | 7 ft (2134 mm) | | | | | 0-? | | 0-1250 hp | FM 81%, propulsive 74% (no open baseline) | p. 1, 5 |
| N018 Yaggy & Mort 1961 TN D-776 | | | | | | 0-140 kn | | | +11% thrust from guide vanes at 0 speed | p. 1 |

Notes on the table: N017 exit-area ratio is the report's A_E/A_D; "1.5" here is from the text's "50-percent increase in exit area", not a measured ratio. The N002 1.3 is OCR-read. N027 speed and thrust per-speed values are not transcribed.


## Round 3 status (current; supersedes the header counts above)

Records in found\S7.jsonl: 22 (S7-001 to S7-022). check.py --quotes: 22 sources, 0 with problems, 64 quotes found, 0 missing. The checker's "look by hand" lines compare values with quotes and are not failures.

### Item 1: page-image checks
- S7-001 (N002 Platt): checked. Exit-area ratio S3/S2 = 1.1 (cruise) and 1.3 (take-off). Momentum-theory formulas, eqs 1-3 (printed p. 10-11) and symbols (p. 2) recorded in S7-001.
- S7-002 (N003 Kruger): checked this round, PDF pages 2 and 42 (printed abstract p. 1 and summary p. 41). Maximum measured efficiency 0.71. Thrust factor of merit "over 1.1" (summary) and "about 1.1" (abstract). Nose split ring: more than twice the static thrust of the thin shroud without it.
- S7-003 (N017 Taylor): left unchanged per user.
- S7-010 (N013 Parlett), S7-011 (N014 Lovell): checked earlier. N013 propeller diameter not printed (~18 in derived). N014 duct 14.50 in ID, 48.00 in long (Table I, printed p. 12).
- S7-012 to S7-017: summary pages checked. S7-012 "78% / >80%" comparison claim removed (not verified).

### Item 2: similar aircraft (two tries each unless stated)
- SNECMA Coleoptere: RECORDED S7-018 (Virtual Aircraft Museum page, aviastar mirror). Annular wing is the body; steering by jet deflection, four rear fins, two nose fins; destroyed 25 July on transition. Ring diameter, length, wind limit NOT on page. Try 1: Wikipedia 403. Try 2: aviastar read.
- Doak VZ-4: RECORDED S7-019 (MiGFlug magazine). Two 48 in fans in 60 in ducts; ~230 mph max, ~175 mph cruise; Army dropped it after ~5 years; now at US Army Aviation Museum. Duct length, wind limit not on page. Try 1: Wikipedia 403. Try 2: migflug read.
- Bell X-22: RECORDED S7-020 (MiGFlug magazine). Four 2.13 m (7 ft) ducts; first flight 17 March 1966; 410 km/h max. Steering, wind limit, crash cause not on the page read. Try 1: Wikipedia 403. Try 2: migflug read.
- Honeywell T-Hawk: RECORDED S7-021 (Army Technology project page). 14 in vehicle, 17 lb, 46 mph cruise, kickstand landing. Flap steering appears in search snippets only and is NOT on the page; not recorded. Try 1: military.com and SAE 403. Try 2: army-technology read.
- Sikorsky Cypher: NOT FOUND. Try 1: Wikipedia 403. Try 2: sikorskyarchives 406.
- Allied Aerospace iSTAR: NOT FOUND. Try 1: Stingray's List Google Sites page returned a Google sign-in page. Try 2: FlightGlobal "Small wonder" (17 Aug 2004) opened, but it has no iSTAR-specific data. Context only: Nord 500 Cadet, tethered hover July 1968, cancelled.
- Aurora GoldenEye: NOT FOUND. Try 1: Wikipedia 403. Try 2: defense-update 403 (twice).
- ST FanTail: NOT FOUND. Try 1: Wikipedia 403. Try 2: Wikiwand 403.

### Item 3: TN D-981 and archive retries
- TN D-981 (Goodson & Grunwald): RECORDED S7-022 from the Google Books abstract (read=part; NTRS report not opened). Abstract: 15 in shrouded propeller on the tip; large nose-up pitching moments at about 40 kn and duct angle about 70 deg; ground proximity reduces them. Try 1: search (identity only). Try 2: Google Books record (abstract read).
- N024 (archive 19660027014): HTTP 503 again. Not read.
- N030 (archive 19700006092): HTTP 503 again. Not read.

### Item 4: ring thrust theory from N002
- Written into S7-001 (findings "Theory", "Derived arithmetic"), printed p. 9-11, page images checked. N002 gives no ring drag formula.

### Simulator table updates
- N002: values from page images (shrouded 48 in, open 49 in; S3/S2 1.1 cruise and 1.3 take-off; ~2x equal power, open propeller stalled).
- N003: efficiency 0.71 max; thrust factor of merit over 1.1; nose split ring more than 2x static thrust.
- N013: propeller diameter not printed (~18 in derived).
- N014: duct 14.50 in ID, 48.00 in long; propeller 14.25 in (p. 5).

### Still open
- Sacks & Burnell 1962 review: publisher 403 (no new route this round).
- Ohanian 2011 dissertation (vtechworks 10919/27687): opened earlier, not recorded.
- NTRS (ntrs.nasa.gov) unreachable; archive.org 503 for N024 and N030.
- Ring drag theory: not found in any opened source yet.
- Wind limits for the aircraft records: none found on the pages opened.
