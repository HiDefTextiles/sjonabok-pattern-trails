# Pattern collection

[`patterns.csv`](patterns.csv) records published patterns and leads. `source_url` identifies the publication or pattern. `chart_url` links to the chart or the page or PDF containing it. Chart copies belong under the Git-ignored `figures/source/` directory. Linked charts are publicly viewable where indicated. The catalog records bibliographic metadata and observations.

[`search-log.md`](search-log.md) records where we looked, the terms used, and access or coverage limits. During collection, include relevant patterns regardless of their attribution so the later comparisons can use the same search criteria across the catalog.

[`restricted-leads.csv`](restricted-leads.csv) records published attribution evidence for patterns whose charts were unavailable or restricted when checked. Use `make fetch-charts` for entries with a direct-download destination in `local_chart`. On-page charts can be viewed via their source links.

[`icelandic-reuse.csv`](icelandic-reuse.csv) records evidence about individual motifs, kits, finished objects, and published collections. `catalog_pattern_id` links to an existing pattern record when applicable. Count linked entries once in pattern totals. `verification` indicates whether we checked the public description or are preserving a supplied lead. `access_status` describes chart or photo access independently of attribution. A populated shelfmark, folio, or book page records the reported source or a provenance-based identification. Stitch-level comparison has a separate record.

- `seed_inventory` preserves the supplied Húsfreyjan leads. Check the scans and page locators before citing them as verified findings.
- `chart_inspected` identifies charts checked in the source image or PDF. `chart_link_verified` identifies an available embedded or linked chart whose grid remains to be transcribed.
- `publisher_lead`, `secondary_lead`, and `listing_lead` identify entries awaiting chart location or inspection.
- `no_mention_found` refers to the source text reviewed. `collection_level` records a source credited for the wider collection. `unknown` indicates that attribution is unresolved.

## Archive and publisher leads

- The Icelandic Handicraft Association says *Hugur og hönd* is available on Tímarit.is with a three-year publication delay. The association's open *Endurlit* PDF has a modern chart and a facsimile of Sólveig Búadóttir’s 1966 pattern on page 3. The publisher also identifies *Laufviðarvettlingar* in the 1973 issue. [Tímarit.is title record](https://timarit.is/publication/1414) · [Archive announcement](https://www.heimilisidnadur.is/is/moya/news/hugur-og-hond-a-timaritis) · [Endurlit PDF](https://www.heimilisidnadur.is/static/files/Pdf_skjol/uppskriftir/endurlit.pdf) · [1973 mitten lead](https://www.heimilisidnadur.is/is/moya/news/fortidar-fimmtudagur-6-januar-2022)
- Other *Hugur og hönd* leads include *Fína hyrna* (1968) and the Tímarit.is index entry *Ungbarnahúfa, hosur, vettlingar*. Both still need page-level review. [1968 pattern history](https://prjonakerling.is/vara/fina-kit/) · [Tímarit.is author index](https://timarit.is/articles?articleFilterOn=AUTHOR&page=4&publicationId=1414&q=Sigr%C3%AD%C3%B0ur+Halld%C3%B3rsd%C3%B3ttir&size=10)
- Ístex’s free Lopidesign collection is a source of later knitting charts. Védís Jónsdóttir’s *Afmæli* is the first charted Ístex entry in the collection. [Ístex books](https://istex.is/baekur/) · [Free patterns](https://www.lopidesign.is/is/collections/free-patterns) · [Afmæli listing](https://www.lopidesign.is/is/products/afmaeli-anniversary)

## Pilot motif search

[`motif-matches.csv`](motif-matches.csv) records matches for the 2026 *Ullarvikuhúfa*. The designer credits a sjónabók from around 1860 without giving its shelfmark. The pilot sampled the chart's black and white cells at their centers from page 2 rendered at 120 DPI. It screened the 41-round hat body and smaller crops against the 600 binary grids in `patterns/min/` at the pinned Sjónabók revision, scoring cell disagreement over translated windows, quarter-turns, reflections and color inversion.

Rounds 12–24 across the marked 18-stitch repeat match a 13 × 18 window in each of two manuscript grids with zero cell disagreements. Read the published crop from round 12 upward and chart label 21 toward label 4 to reproduce the listed reference positions. Reference offsets are one-based from the upper left of the text matrix. The two matches are instances of the same band. The full 41 × 18 body repeat had no exact match in this binary-grid pilot. The designer’s specific source page remains unresolved. Multi-mark charts were outside this first search. [Published hat PDF](https://www.ullarvikan.is/wp-content/uploads/2025/11/Ullarvikuhufa_fin_isl-4-1.pdf) · [Pinned comparison corpus](https://github.com/HiDefTextiles/Sjonabok/tree/6b4f3183406563617712e04dfdfea71b070d9821/patterns/min)

[`motif-searches.csv`](motif-searches.csv) records the outcome for each unit actually searched, including searches that returned no exact match. Patterns or chart units with no search entry are awaiting comparison. Record the crop, corpus revision, scope, and transforms for each search. A result of `no_exact_match` leaves independent design, adaptation, and sources outside the searched corpus as possible explanations. Record evidence for a designer’s originality separately from the search outcome.
