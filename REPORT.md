# Measuring the Hubble constant with Type Ia supernovae as near-infrared standard candles

[1707.00715v2](https://arxiv.org/abs/1707.00715v2) · Review 0.1.0-rc1

**Reproduced in scope.** The baseline Hubble estimate agrees. Combining the three published cuts on the same parent sample leaves at least 17 supernovae, while the table lists 15.

**Limit:** An extra selection could explain the count. We cannot identify the actual 15 objects.

## Checked scope

- Which supernovae enter the combined selection? · Baseline estimate and the three individual Hubble-flow selections in Table 4
- Technical finding — not externally confirmed · review-2 · Table 4, rows 3 to 6

Not checked: Original chains, light curves and any unpublished selection

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Table 4, row 1 — Using finite scatter ranges, the reconstructed central Hubble constant is 72.787 versus 72.78 km/s/Mpc. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Table 4, rows 3 to 6 — The three separate cuts retain 24, 21 and 26 of 27. Their intersection cannot contain only 15 under those definitions. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Intersect the three masks on the printed sample and compute the count bound independently. The full analysis and documentary observations are outside this replay.
