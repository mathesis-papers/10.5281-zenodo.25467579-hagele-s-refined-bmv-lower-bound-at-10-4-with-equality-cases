Hägele's refined BMV lower bound at (10,4) with equality cases
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build from this directory with Tectonic 0.17.0 using
    tectonic note.tex
Alternatively run pdflatex note.tex twice. All references are in note.tex.

Run the finite calculation with Python 3.9 or later using
    python3 verify.py

The three blocks of certificate.json are in I, A, B order. Each contains an
integer Gram matrix G, integer factor F and rational diagonal d. The checker
uses 1001 words in 73 cyclic classes and compares 702 entries across the
three factorizations. It subtracts 1440 vv^T from the first matrix as in
(3) and verifies the residual by exact symmetric elimination. The 14
positive pivots and 7 zero rows certify positive semidefiniteness.

The note derives the inequalities from these identities. Its verification
paragraph gives the precise scope of the declarations in TenFour.lean.
https://raw.githubusercontent.com/the-omega-institute/trureturing/643e5abafed3947b015a13b13d15bacde1572119/D5/S3/Quantum/Analysis/RefinedBMV/TenFour.lean
