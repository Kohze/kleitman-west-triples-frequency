# How often signed orders fail for triples

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.1.0](https://github.com/Kohze/kleitman-west-triples-frequency/releases/tag/v1.1.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-triples-frequency/releases/download/v1.1.0/How-Often-Signed-Orders-Fail-for-Triples.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-triples-frequency/blob/v1.1.0/How-Often-Signed-Orders-Fail-for-Triples.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-triples-frequency/blob/v1.1.0/How-Often-Signed-Orders-Fail-for-Triples.bib) · [Download all files](https://github.com/Kohze/kleitman-west-triples-frequency/releases/download/v1.1.0/How-Often-Signed-Orders-Fail-for-Triples-source.zip)

At rank three we give an asymptotic formula with an explicit positive constant for the number of sizes where every signed lexicographic segment loses. The order is n to the power 8/3. For each fixed rank r above three the lower bound is of order n to the power r−1/3. We also replace the triples recurrence by a single split and reduce subquadratic additions at higher ranks to triples.

The results use the companion papers on dense recursion, signed failures and triples. The higher rank result is a lower bound. No uniformity for increasing rank is claimed.

## Changes in v1.1.0

Pins the companion results used in the local and frequency arguments to their revised editions. [Previous edition](https://github.com/Kohze/kleitman-west-triples-frequency/releases/tag/v1.0.0).

## Formal checks

The checks cover the extra slot, the row comparison and algebra in the expansions. Analytic estimates, compression and the main theorems use written proofs.

[TripleFrequency.lean](https://github.com/Kohze/kleitman-west-triples-frequency/blob/v1.1.0/lean/TripleFrequency.lean) (13)

The [Lean log](https://github.com/Kohze/kleitman-west-triples-frequency/blob/v1.1.0/evidence/lean.txt) records 13 axiom reports, module source hashes and the kernel replay. The formalized declarations cover selected steps.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The numerical checks use only the standard library.

```text
python -B checks/frequency.py
```

The program compares the single split with the recursive implementation, checks the signed scores and tests the absorption inequality on integer parameters. The comparisons are independent of any asymptotic dimension threshold.

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Build the paper

Run the following command three times with a TeX installation including newtx and microtype.

```text
pdflatex -interaction=nonstopmode -halt-on-error How-Often-Signed-Orders-Fail-for-Triples.tex
```

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, checking, literature search, writing, formalization and numerical tests. This preprint awaits independent mathematical and author review.
