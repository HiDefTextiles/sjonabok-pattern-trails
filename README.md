# Sjónabók Pattern Trails

A research catalog tracking Sjónabók citations and motif similarities in published textile patterns.

## Research purpose and source access

This project studies how public-domain Sjónabók motifs have evolved in published textile patterns. We first collect and verify chart sources, publication dates, and credits. In the analysis phase, we trace changes across time, publications, and techniques, including changes in scale, repeat structure, color, and placement on objects. We record whether publications credit Sjónabók, a manuscript, or another source. **We do not use these materials to train AI models.**

Public access lets a reader view a source. Reuse and redistribution depend on the rights of that particular chart, scan, photograph, translation, or adaptation. A modern pattern can carry its own rights even when its underlying motif is in the public domain.

Git stores catalog metadata, links, and research notes. **We commit source material only when its license or the rights holder explicitly allows redistribution.** Get each source from its publisher or archive using the catalog links. Keep personal research copies in the Git-ignored `figures/` directory.

## Local figures

Run `make figures` from the project root to create the local `figures/` directory. Save chart scans, crops, and comparison images there. Git ignores the entire directory. Keep source URLs, page numbers, and comparison notes in the catalog.

With Python 3 and curl installed, run `make fetch-charts` to retrieve the catalog's direct-download files from their sources into `figures/source/`. To fetch one pattern, run `make fetch-charts PATTERN_ID=RAG-2010-FRE`. For on-page charts and archive entries, follow the source link and chart locator in the catalog.

## Pattern collection

See [the research catalog](data/README.md) for published charts, archive leads, and the first motif comparison.
