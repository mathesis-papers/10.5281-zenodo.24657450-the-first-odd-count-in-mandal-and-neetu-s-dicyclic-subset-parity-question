# Dicyclic subset parity

**The first odd count in Mandal and Neetu's dicyclic subset parity question: extending Neetu, Shetty and Shankar**  
Haobo Ma and Wenlin Zhang, 29 November 2026. CC BY 4.0.

## Contents

- `note.tex`: complete mathematical note with its bibliography.
- `metadata.json`: authors, licence, covered problem and mathematical scope.
- `verify.py`: exact finite group and subset calculations, using Python's standard library.
- `verification.json`: reference output for the finite calculations.
- `manifest.json`: member sizes and SHA-256 values in the source archive.

## Build the PDF

Use Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, use a LaTeX installation with Latin Modern, AMS packages,
geometry, hyperref and xurl:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

The bibliography is included in `note.tex`; no external bibliography file is needed.

## Check the finite calculations

```sh
python3 verify.py > verification.json
```

Compare the resulting JSON with the copy supplied in the source archive. Its
SHA-256 is listed in `manifest.json`.

The principal numerical result is `(S,D,B)=(126,228,141)` for the 495
four-element subsets of the order-twelve dicyclic group. The script also checks:

- every subset of the dicyclic groups of orders 8, 12 and 16;
- sizes 0–4 in the order-20 group and 0–8 in the order-24 group;
- the one-step and iterated central-quotient congruences on these size ranges;
- the dihedral size-two formula for odd rotation orders 1–19;
- the product/quotient cardinality gap of one explicit subset for each
  rotation/coset split at each size 2–10;
- group identities and agreement with generator permutations;
- divisibility for every proper nonempty subset size in the cyclic groups of orders 8 and 9;
- the binomial obstruction for the 502 non-power-of-two parameters between 3 and 512.

These finite calculations complement the all-parameter written proofs in the note.
The exact numerical counts at order twelve are credited to Neetu, Shetty and
Shankar, *A Note on Sumsets and Difference Sets in Groups of Order 12* (2025),
DOI `10.5269/bspm.78446`, Lemma 3.1 and the following paragraph.

## Lean statement

The declaration `D5.S3.FiniteGroups.SubsetProducts.DicyclicSubsetParityRefutation.result`
proves the negation of the universal parity assertion through the odd total 495
at `n=3,m=4`. Its exact source is:

https://github.com/the-omega-institute/trureturing/blob/3edfd529a05b4ce8bd3ac066904fe2c56ad0035c/D5/S3/FiniteGroups/SubsetProducts/DicyclicSubsetParityRefutation.lean

The parity cutoff and the fixed-size asymptotic formulas have written proofs
in `note.tex`, as do the reductions used to obtain them. The eventual
inequalities answer Conjectures 6.1 and 6.2 separately from the parity question.
