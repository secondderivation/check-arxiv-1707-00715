# Which supernovae enter the combined selection? | Evidence and limits

[Reviewed preprint 1707.00715v2](https://arxiv.org/abs/1707.00715v2) · [Journal record](https://doi.org/10.1051/0004-6361/201731501) · [Source versions, input URLs and checksums](SOURCES.json)

The baseline estimate uses finite lower and upper limits for the intrinsic scatter. In Table 4 the three cuts can remove at most 3 + 6 + 1 objects from 27, leaving at least 17. On the displayed sample the exclusions are disjoint. The result assumes identical cut definitions and the same parent population. An additional decline-rate cut found after inspection would leave 15, but the original membership is unknown. The discrepancy does not show a change in the baseline Hubble estimate.

## Technical finding — not externally confirmed

The three separate cuts retain 24, 21 and 26 of 27. Their intersection cannot contain only 15 under those definitions.

With 2,000 equally spaced nodes in log intrinsic scatter and a density proportional to its inverse, the median Hubble constant was 72.7874 versus 72.78 km/s/Mpc. This falls within the 0.10 tolerance for both lower bounds, 0.001 and 0.00001 mag, with the upper bound fixed at 1 mag. The prior needs a finite lower bound. Agreement on these grids does not establish convergence. The executable checks sample masks only.

## What the code checks

Intersect the three masks on the printed sample and compute the count bound independently. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. Other comparisons are reported from the saved evidence.

[Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Original chains, light curves and any unpublished selection remain outside the checked scope.
