# Two infinitary axiomatization questions in Abelian logic

[![Exact diagnostic](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/archimedean-rules-abelian-logic/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24722099-blue)](https://doi.org/10.5281/zenodo.24722099)

Real Abelian consequence is $\mathrm{Ab}+(\mathrm{Arch})$. Integer Abelian consequence strictly contains $\mathrm{Ab}+(\mathrm{Arch})^\vee+(\mathrm{IDC})^\vee$.

[Full manuscript](paper/main.pdf) · [Q4651 proof](proof/Q4651.md) · [Q4652 proof](proof/Q4652.md) · [Original source](https://doi.org/10.1017/S1755020326101129) · [Literature for Q4651](audits/LITERATURE-145.md) · [Literature for Q4652](audits/LITERATURE-146.md)

The two results answer distinct questions in the same source. The signs and integer multipliers in the function-model proof are kept separate from the plain rule derivation.

## Explore the worked example

![Discrete limits at a rational pole](figures/guide.gif)

The lower-bound cutoff lets one use the plain rule for real consequence. In the integer countermodel, the local limit of each bounded term lies in a discrete subgroup, where a positive sequence cannot keep decreasing.

[Open the offline interactive guide](figures/guide.html)

## Verification

The Lean scope is the ordered-integer premise transfer and obstruction to an infinite positive descending integer chain. [Replay instructions](REPRODUCIBILITY.md) · [Internal mathematical review](audits/REFEREE.md) · [AI assistance](AI_DISCLOSURE.md)
