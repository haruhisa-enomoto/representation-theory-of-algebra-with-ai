# Removing the ambient summand from the orbit-idealizer bundle

Date: 2026-12-08T14:16:59+09:00
Agent: Codex subagent geometric_idealizer
Status: proved/agent for the stated arguments, pending owner check.

Let `P=k[x_1,...,x_d]`, `d>=3`. Let `T` be its graded automorphism twist. Choose finitely many distinct rational points `p_1,...,p_m` with no periodic point for the inducing projective automorphism `sigma`. Let `I_i` be their homogeneous right ideals and let `C` be the graded endomorphism algebra of the sum of the `I_i`, with its original polynomial grading. Even allowing several marks on the same orbit, the direct sum of the augmentation simples does not have a finite resolution by finite graded projectives on either side.

Indeed, since the point ideals have codimension at least two, every graded homomorphism is multiplication by a polynomial. Untwist the source in degree `n`. The space of multipliers from a source point ideal into `I_i` is the whole `P_n` when the translated source point equals `p_i`, and otherwise is `(I_i)_n`. In particular there are no negative multipliers, and the degree-zero category is split semisimple. Replacing `sigma` by its inverse as needed, let `W_ij=t^a` if `sigma^a(p_j)=p_i` for some `a>=0`, and `W_ij=0` otherwise. Let `u` be the all-ones column. Then the matrix of Hilbert series is

    H=W+Auu^t,    A=(1-t)^(-d)-(1-t)^(-1).

Order each finite orbit segment by increasing height. The orbit block of `W` is triangular unipotent. Its inverse has just the diagonal 1's and the negatives `-t^g` on the first adjacent diagonal, where `g` are the successive gaps in the selected heights. The determinant lemma gives `det H=1+As`, where

    s=u^t W^(-1)u=m-sum_{successive gaps g}t^g.

In particular `s(0)=m` and `s(1)` counts the distinct orbits. A finite projective resolution of all simples on either side supplies a polynomial matrix inverse to `H`, by the alternating graded projective-class identity. Hence

    N=(1-t)^d+[1-(1-t)^(d-1)]s

must divide `(1-t)^d` in `Z[t]`. But `N(1)=s(1)>0` and `N(0)=1`, so `N=1`. Its linear coefficient equals `-d+(d-1)m`, which cannot vanish for `d>=3` and integral `m`. This proves the assertion over any field for which the chosen points and nonperiodic orbit exist.

The calculation uses only the Hilbert series, so an integral regrading of the summands preserves the obstruction whenever it still gives a positive graded augmentation. The result concerns point ideals and the absence of an ambient summand. Higher-rank marked modifications require separate investigation.
