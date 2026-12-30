# Equality of the two traces by twisting Hochschild chains

Date: 2026-12-27T08:57:57+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let R be a finite-dimensional split basic algebra over a field k and
M an R-bimodule projective on both sides. Write A,B for the matrices
of M⊗_R− on projective and ordinary classes, respectively, so

    A_ij = dim e_i(M/JM)e_j,      B_ij = dim e_i(M/MJ)e_j,

where J=rad R and e_i are primitive vertex idempotents. For the
criterion one can work over an algebraic closure, since these matrices
are unchanged under that extension. Products of bimodules are over R
unless a different base is indicated.

**Theorem.** Suppose that in the variety of unital algebra endomorphisms
of R over the algebraic closure, the closure of the identity component
of the automorphism group contains an endomorphism factoring through a
finite-dimensional algebra of finite global dimension. Then A and B
have the same nonzero eigenvalues over ℂ with multiplicities.

In particular the result applies whenever R has a nonnegative grading
with R₀ of finite global dimension over the algebraic closure. There is
no grading requirement on M. For a split basic algebra with such a
grading already over k and R₀ of finite global dimension there, the
condition after extension follows too. Indeed the positive ideal is
nilpotent and the degree-zero algebra is split, so projective resolutions
of its simples extend and bound the new global dimension.

## Cyclic comparison at a singular endomorphism

Pass to an algebraically closed k. For an endomorphism f write M_f
and ₍f₎M for the bimodules with right or left action twisted by f.
Assume first that f factors as

    R → D → R,       f=β α,

where D is finite-dimensional of finite global dimension, with maps
α then β. Suppose also that f takes each e_i to an idempotent conjugate
to e_i. Then

    χ HH(R,M_f) = tr A,                χ HH(R,₍f₎M) = tr B.    (1)

Here χ denotes the alternating sum of homology dimensions. In particular
these homologies vanish in sufficiently high degrees.

For the first formula put X=M with left R-action and right D-action
along β, and put Y=D with left D-action and right R-action along α.
Each is projective on the left. The cyclic isomorphism gives

    HH_*(R,X⊗_D Y) ≅ HH_*(D,Y⊗_R X).

Indeed in the double bar complex with cyclic strings X,D,…,D,Y,R,…,R
the ordinary two-sided bar differentials in the two sets of letters
commute by the bimodule identities. With the total complex sign, taking
homology in either bar direction first leaves only its degree zero by
the left projectivities. Its remaining differential is the indicated
Hochschild differential, using the two outer actions at the ends.

For a left projective D-bimodule L, the Euler characteristic of
HH(D,L) is the trace on projectives of L⊗_D−. To see this, D has a
finite projective bimodule resolution of every finite bimodule.
Indeed the simple bimodules are external products of left and right
simples over the algebraically closed field, with finite resolutions
given by tensor products. Use also equality of the left and right
finite global dimensions, or the projective dimension bound on right
modules obtained by testing Tor against left modules. Both sides of
the trace formula are additive along this resolution, which splits
on the left. For an exterior projective De⊗ₖdD with primitive
idempotents e,d the dimension of degree-zero homology and the
projective trace both equal dim dDe. This proves the formula.

Apply it to Y⊗_R X. On projectives the two functors with bimodules
X,Y induce maps of finite-rank split groups. The traces of the two
compositions agree, so the result is the trace of X⊗_D Y=M_f on
R-projectives. Its value at R e_i is M f(e_i)≅M e_i. This proves
the first formula. Pass to opposite algebras for the second, since
the projective matrix on the right is Bᵗ.

## Moving from the two sides to the same generic point

Write Z for the closure in the hypothesis. It is irreducible,
being the closure of a connected algebraic group over an algebraically
closed field. Every element of Z induces the identity on the semisimple
quotient. Indeed the automorphisms in the component fix it since its
automorphisms are finite, and the condition is closed. In particular
the idempotent condition in (1) holds, by conjugacy modulo a nilpotent
ideal.

The Hochschild chain groups at f∈Z have fixed dimensions and
differentials polynomial in f. If homology at one point vanishes
above degree b then the Euler characteristic there equals the Euler
characteristic at the generic point. In fact generic ranks can only
increase from those at this point. Exactness in degree b+1 already
forces the two adjacent ranks to be unchanged, and likewise in
every higher degree. In degrees zero through b the Euler sum thus
has the same chain dimensions and the same last boundary rank.
No intersection of infinitely many open sets of closed points is
needed.

The generic element of Z is an automorphism and inversion preserves
the generic point up to an automorphism of its function field.
Twisting both actions and relabeling all the bar letters identifies
the homology for the right twist by an automorphism g with that for
the left twist by g⁻¹. Hence the two generic Euler characteristics
agree. Equation (1) gives tr A=tr B. For the grading case take the
projection to degree zero, the specialization at zero of the
automorphisms scaling degree j by tʲ.

The same proof applies to every positive tensor power of M, which
remains projective on both sides. The integer traces of all powers
of A and B agree, giving the asserted spectral equality.

## Applications to the count

* For the [restriction construction](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md)
  with a split basic subalgebra R satisfying the hypothesis,
  apply the theorem directly to the coinduction bimodule. The
  discrepancy vanishes. This also works after a split basic Morita
  reduction of R since the exact projective-preserving functor and
  its two matrices transport under the equivalence.
* In the [finite-image index](2026-12-27-082224-the-index-of-syzygy-and-its-adjoint.md)
  suppose the stable category L′ generated by the images of Ωᵐ and
  Γᵐ up to summands has split basic endomorphism algebra satisfying
  this hypothesis, using a basic additive generator. Precomposition
  by Γᵐ on the finite functor category acts on projectives by Ωᵐ
  and on ordinary classes by the transpose of Γᵐ. The theorem gives
  equal total nonzero multiplicities, so Ω and Γ have equal
  multiplicities at −1 by the index formula. This gives PIC without
  any bound on the growth of the multiplicities.

We have no proof of the specialization hypothesis for an arbitrary
algebra arising in either application.
