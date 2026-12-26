# The first odd count in Mandal and Neetu's dicyclic Question 6.3 (An extension of the counts of Neetu, Shetty and Shankar)

Haobo Ma and Wenlin Zhang · Revision 5 · 25 December 2026 · CC BY 4.0

For [Mandal and Neetu, Question 6.3, p. 18](https://arxiv.org/abs/2602.09073v1),
the central quotient argument of [Ma and Zhang, version 2](https://doi.org/10.5281/zenodo.24657451)
identifies the first odd count and the subset size at which it occurs.
Sections 4 and 5 retain the divisibility consequences and fixed-size comparisons
of that version.

## Build and reproduce

The source archive contains the self-contained article and bibliography in
`note.tex`, its `metadata.json`, this guide, `verify.py`, the expected
`verification.json` and a `manifest.json` of file sizes and SHA-256 digests.

Run Tectonic 0.17.0 in the unpacked directory.

```sh
tectonic note.tex
```

Alternatively, with Latin Modern, AMS packages, booktabs, array, geometry,
hyperref and xurl installed, use these two passes to resolve citations.

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

Run the exact integer checks with Python 3.9 or later, standard library only,
with assertions enabled.

```sh
python3 verify.py > reproduced.json
diff -u verification.json reproduced.json
```

The output SHA-256 is `151db95ab002bfe89057f5505ef7ed3c75b30fd2eb43b21cc1bb13cdb072e522`.

## What the computation covers

The multiplication and right quotient tables use the normal forms on pp. 2–3
of Mandal and Neetu. The program checks the group laws and the generator
permutation model. It enumerates each subset once, forms the two sets of
distinct products and right quotients, and compares their cardinalities.

* At order 12 and size four, the three counts are 126, 228 and 141 out of 495.
  [Neetu, Shetty and Shankar](https://doi.org/10.5269/bspm.78446) prove the
  first number in Lemma 3.1 on p. 6 and report the second after the proof on
  p. 7. Subtraction gives the third.
* The dicyclic enumeration covers every size at orders 8, 12 and 16, sizes
  0–4 at order 20 and sizes 0–8 at order 24. It checks the one-step and
  iterated quotient congruences on these ranges.
* The dihedral pair counts cover odd rotation orders 1 through 19. See
  [Ascoli et al., Appendix A, p. 17](https://arxiv.org/abs/2210.00669v1)
  for the three cases at rotation orders at least three.
* The split test uses one example per rotation count at each size 2–10.
  Further checks cover proper nonempty sizes in cyclic groups of orders
  8 and 9 and the odd binomial total at the predicted size for all 502
  non-powers of two between 3 and 512.

## Proofs

Sections 1–3 give the parity criterion, including minimality, and its proof.
Section 5 proves the fixed-size estimates with constants depending on the
subset size. The verification paragraph links the precise Lean declarations.
[DicyclicSubsetParityRefutation.result](https://github.com/the-omega-institute/trureturing/blob/3edfd529a05b4ce8bd3ac066904fe2c56ad0035c/D5/S3/FiniteGroups/SubsetProducts/DicyclicSubsetParityRefutation.lean)
proves the negation of the universal conjunction by the odd total 495.
The exact triple comes from the enumeration above.
