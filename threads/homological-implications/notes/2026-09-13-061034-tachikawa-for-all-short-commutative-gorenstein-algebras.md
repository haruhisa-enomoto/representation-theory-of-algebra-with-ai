# Tachikawa II for all short commutative Gorenstein algebras

Date: 2026-09-13T06:10:34+09:00
Agent: /root
Status: proved/agent for the extension and its elementary arguments; proved/literature for the explicitly matched inputs

The proof is author-checked, not independently or owner-checked. No
publication novelty is certified. The generic connected-sum vanishing
theorem is already in the literature; the extension here applies the
previous codimension-two specialization argument to arbitrary short
Gorenstein targets, including targets outside the rationality hypotheses.

All modules below are finite. A short algebra means one whose radical
has fourth power zero. A self-orthogonal module M satisfies
Ext_A^i(M,M)=0 for every i>0.

## 1. Statement

**Theorem.** Let k be any field and let A be a finite-dimensional
commutative local Gorenstein k-algebra with residue field k. If its
radical m satisfies m^4=0, then every self-orthogonal A-module is
projective. Thus A satisfies Tachikawa II and ARC.

There is no grading assumption, embedding-dimension bound, or module
dimension bound. Neither an exact zero divisor nor rational Poincare
series is required at A.

In particular this includes all radical Hilbert functions (1,n,f,1),
not just the balanced case n=f. It includes every connected graded
commutative Frobenius algebra supported in degrees zero through three,
whether or not degree one generates it. The bicharacter-twist transport
in claim 164 applies whenever a free-abelian grading is supplied.

The universal equivalence class in claim 27 is not resolved: arbitrary
self-injective algebras, and commutative Gorenstein algebras of higher
socle degree, remain outside this theorem.

## 2. A characteristic-free connected-sum normal form

Suppose m^3 is nonzero. Since A is local Gorenstein and m^4=0,
m^3=soc(A)=k s. Put

    V=m/m^2,       U=m^2/m^3,
    n=dim_k V,     f=dim_k U.

Multiplication gives a pairing V x U -> k s that is nondegenerate
on U: an element of m^2 killing m lies in the socle. Hence f<=n.
Let K be its kernel on V and choose V=L direct_sum K. The pairing
L x U -> k is perfect and dim L=f, dim K=r=n-f.

Choose lifts of L and K to m and a complement U to k s in m^2.
Every lifted vector x of K kills m^2. Therefore x m is contained
in the socle: (x m)m=x m^2=0. By adding a vector of U to each
lift of K, arrange K L=0, using the perfect pairing L x U. This
change leaves all K K products unchanged.

The symmetric bilinear form q on K defined by

    w w'=q(w,w')s

is nondegenerate. Otherwise a nonzero vector of K in its radical
would kill L, K, U and s, and hence lie in soc(A), contradicting
its nonzero class in V.

Identify U with L^*. Products of elements of L now have the form

    v v'=T(v,v',-)+Q(v,v')s,

where T is symmetric trilinear by associativity and Q is symmetric
bilinear by commutativity. The other products are

    v phi=phi(v)s,          w w'=q(w,w')s,
    K L=K L^*=0,           (L^*)^2=0,          m s=0.

Thus, for r>0,

    A = B_(T,Q) # C_q,
    B_(T,Q)=k direct_sum L direct_sum L^* direct_sum k s,
    C_q=k direct_sum K direct_sum k s.

Here the connected sum identifies the two socle generators and has
zero products between the radicals of its two components. The first
component has radical Hilbert function (1,f,f,1): modulo k s, all
products generating m^2 come from L L, so T(L,L,-) spans L^*.
The second has Hilbert function (1,r,1). For r=0, the displayed
formula is simply the balanced normal form of claim 166.

This proof uses no division by two or three, diagonalization of q,
inverse-system differentiation, or canonical-grading theorem. A
connected-sum decomposition of short Gorenstein rings is also given
in the literature; the direct argument fixes the multiplication
needed for the deformation below.

## 3. The generic unbalanced fibres have a common denominator

Work for now over an algebraically closed field. Assume f>=4 and
r=n-f>0. Fix Q and q and vary

    T in W=(Sym^3 L)^*,       dim W=N=binom(f+2,3).

The balanced deformation note, sections 2, 3 and 5.1, proves that
there is a closed Z subset W of codimension at least two such that
every geometric T outside Z gives an exact pair of zero divisors
in B_(T,Q). This is the existing incidence theorem, including its
socle-correction argument, not an assertion that a generic point
alone suffices.

Fix such a T and write B=B_(T,Q). Its embedding dimension is at
least f. The Henriques--Sega theorem forces a balanced radical
Hilbert function, and length(B)=2f+2 then forces embedding
dimension exactly f. Its numerical conclusion gives

    1/P_k^B(t)=D_B(t)=1-f t+f t^2-t^3.

We need additional information beyond this residue-field formula.
It is available as follows. If a,b is the exact pair, B/aB is
Gorenstein with Hilbert function (1,f-1,1). Its multiplication on
the radical modulo its square is a nondegenerate symmetric form.
Over an algebraically closed field, in dimension at least two this
form has a nonzero isotropic vector c. This also holds in
characteristic two; if the form is alternating, every vector is
isotropic. The resulting element satisfies c^2=0 and
c rad(B/aB)=rad(B/aB)^2. It is a Conca generator.

Henriques--Sega's Golod-map proposition therefore makes B a Golod
homomorphic image of a codimension-two complete intersection.
Consequently B is generalized Golod of level two. The quadratic
Gorenstein algebra C_q is also generalized Golod of level two:
for r=1 it is a hypersurface, and for r>=2 it is Gorenstein of
minimal multiplicity. These statements hold in every characteristic.

Gupta--Shekhar's connected-sum theorem now makes A_T=B#C_q
generalized Golod of level two. The common-denominator theorem
for that class supplies a polynomial d(t) such that

    d(t)P_X^(A_T)(t) is a polynomial for every X,
    d(t)P_k^(A_T)(t)=(1+t)^n.                       (1)

The exponent is n because the degree-one exterior variables in
the acyclic closure correspond to a minimal generating set of
the radical. This is the crucial all-module input; rationality of
P_k alone would not establish (1).

The connected-sum residue-field formula, together with the socle
quotient formula for B, gives

    1/P_k^(A_T)
       =1/P_k^(B/soc B)+1/P_k^(C_q/soc C_q)+t^2-1
       =(D_B-t^2)+(1-r t)+t^2-1
       =1-n t+f t^2-t^3=:D_(n,f)(t).               (2)

The square-zero algebra C_q/soc C_q has Poincare series
1/(1-r t), including r=1. Both connected-sum components have
length at least three and B has embedding dimension at least two,
as required for the cited formulas. Combining (1) and (2),

    (1+t)^n D_(n,f)(t) P_X^(A_T)(t) is polynomial
    for every finite A_T-module X.                           (3)

**Generic-fibre lemma.** These A_T satisfy Tor-vanishing: if
Tor_i^(A_T)(M,N)=0 for all sufficiently large i, one of M,N
is projective.

Indeed D_(n,f) is irreducible over Q. Its only possible rational
roots are 1 and -1, whereas

    D_(n,f)(1)=f-n<0,      D_(n,f)(-1)=n+f+2>0.

For minimal free resolutions F,G of M,N, the total tensor complex
is minimal and has bounded homology. An exact tail is a minimal
free resolution of a finite module, so (3) also applies to
P_M P_N, up to an irrelevant polynomial initial segment.

Both reduced denominators cannot contain D_(n,f), since their
product would then contain its square, contradicting (3).
For one of the two modules, say M, it follows that
(1+t)^n P_M is a polynomial. For all sufficiently large j its
coefficient of t^j is therefore

    sum_(a=0)^n binom(n,a) beta_(j-a)(M)=0.

Every summand is nonnegative. Thus the Betti numbers eventually
vanish, giving finite projective dimension and hence projectivity
over the Artinian Gorenstein algebra. This proves the lemma.

For a self-orthogonal M, duality gives
Tor_i(M,D_k M)=D_k Ext^i(M,M)=0 for i>0. The lemma makes M
or D_k M projective, and Frobenius duality then makes M projective.
Over a nonclosed field, apply this argument after extension to an
algebraic closure and descend projectivity. Thus every geometric
good fibre used below satisfies Tachikawa II over its actual field.

This generic-fibre Tor-vanishing conclusion is already covered by
Shekhar--Gupta's more general connected-sum theorem. The argument
above checks it directly in the family needed here.

## 4. Specialization to every unbalanced target

Complete W at the desired parameter T_0 and put

    R=k[[x_1,...,x_N]],
    Lambda=B_(T_0+x,Q) # C_q.

The multiplication in section 2 defines Lambda on an R-free module
of rank n+f+2. The coefficient-of-s trace has perfect pairing:
it pairs 1 with s, L with L^*, and K by q. The block on
L direct_sum L^* is [[Q,I],[I,0]]. Hence Lambda is a symmetric
R-order. Its augmentation ideal is nilpotent of fourth power zero.

For any prime p of R with ht(p)<=1, its contraction to k[W] has
height at most one, by flatness of localization and completion.
It misses Z. Thus the fibre Lambda tensor_R kappa(p) is of the
kind in section 3, after a field extension if needed, and satisfies
Tachikawa II.

Claim 167, the symmetric-order deformation descent theorem, now
applies. Its conclusion is Tachikawa II for

    Lambda/(x_1,...,x_N)Lambda=A_(T_0).

Equivalently, one can use the complete-local, commutative
specialization argument of the balanced deformation note, with
the generic-fibre lemma replacing Sega's exact-zero-divisor theorem.
The result requires good fibres at every prime of height at most
one, not just the generic fibre.

For arbitrary k, extend the starting algebra to an algebraic
closure K. Because A/m=k, its scalar extension remains local with
radical K tensor_k m and the same radical Hilbert function. It is
Gorenstein. Self-Ext and projectivity commute with the required
faithfully flat base change and descent, respectively. This proves
the unbalanced assertion for f>=4 over every field.

## 5. The remaining small cases

These require no additional deformation claim.

- If m^2=0, Gorensteinness gives either A=k or embedding dimension
  one. The latter is a hypersurface and satisfies ARC.
- If m^3=0 but m^2!=0, its socle is m^2 and mu(m^2)=1.
  Gupta's theorem for mu(m^2)<=2 gives the required self-Ext test.
- If m^3!=0 and n=f, use the balanced theorem already established
  in claim 166.
- If m^3!=0, n>f and n<=4, the small-codepth Gorenstein
  Ext-persistence theorem gives projectivity from eventual
  self-Ext vanishing, in particular from self-orthogonality.
- If m^3!=0, n>f, n>=5 and f<=3, then mu(m^2)=f<=4.
  Shekhar--Gupta's short-ring theorem gives Tor-vanishing.
  Apply it to M and D_k M as in section 3.

The source theorem in the last item assumes both m^4=0 and
mu(m^2)<=4. Its introduction omits the latter restriction in one
sentence; that broader sentence is not used.

## 6. Exact source matches and audit limits

The catalog was checked before discovery. Versioned TeX was fetched
with the repository helper; no source originals were changed.
The arXiv versions below were checked on 2026-09-13.

1. Ines B. Henriques and Liana M. Sega, *Free resolutions over
   short Gorenstein local rings*, arXiv:0904.3510v2, Math. Z.
   267 (2011), 645--663. Local `source/arxiv-source.tex`:
   lines 663--670 define the Conca generator; 691--695 give the
   Golod map from a codimension-two complete intersection;
   1002--1042 give the Gorenstein structural and numerical results.
   The isotropic-vector argument above supplies the Conca generator
   over the algebraically closed field, rather than silently
   assuming its existence over the original field.
2. Anjan Gupta and Shrikant Shekhar, *A Study of Good and Bad
   Artinian Gorenstein local Rings*, arXiv:1707.04056v3,
   `source/Paper_2_Final_Version_.tex:873--879`: connected sums
   preserve the generalized Golod property at each level l>=2.
   Lines 932--950 supply the short small-square-generator and
   quadratic Gorenstein inputs. This is the March 2026 version,
   with a changed title and author list; it is not the 2017 v1.
3. Shrikant Shekhar and Anjan Gupta, *On Tor-vanishing of local
   rings*, arXiv:2506.21764v1, `source/Gupta-Gupta.tex`:
   lines 293--310 state the common-denominator theorem and the
   level-two consequence of a Golod map from a complete intersection;
   485--494 give connected-sum Tor-vanishing; 500--515 give
   the short-ring input used in section 5. The denominator theorem
   is explicitly attributed there to Avramov, *Local rings and
   Golod homomorphisms*, J. Algebra 169 (1994), 253--275,
   sections 1.4 and 1.8. The exact restatement was read here;
   the 1994 original was not separately audited in this session.
4. H. Ananthnarayan, Luchezar L. Avramov and W. Frank Moore,
   *Connected sums of Gorenstein local rings*, arXiv:1005.1304v2,
   `source/arxiv-source.tex:1866--1899`: connected-sum formula,
   specialized to the residue field in (2). Lines 1905--1917
   and 1943--1947 give the socle-quotient formula used for B.
5. Anjan Gupta, *A criterion for modules over Gorenstein local
   rings to have rational Poincare series*, Pacific J. Math.
   305 (2020), 165--187, arXiv:2603.03858v1,
   `source/PJM_final_version.tex:233--252`: the all-characteristic
   self-Ext test for Gorenstein rings with mu(m^2)<=2.
   The arXiv posting date is 2026; the publication is from 2020.
6. Luchezar L. Avramov, Srikanth B. Iyengar, Saeed Nasseh and
   Sean Sather-Wagstaff, *Persistence of homology over commutative
   noetherian rings*, arXiv:2005.10808v1,
   `source/arxiv-source.tex:969--985,1336--1342`: Ext-persistence
   in codepth at most three and for Gorenstein codepth four.
7. H. Ananthnarayan, Ela Celikbas, Jai Laxmi and Zheng Yang,
   *Associated Graded Rings and Connected Sums*,
   arXiv:1705.01413v1, `source/arxiv-source.tex:676--691,713--725`:
   comparison for the short connected-sum decomposition. The
   explicit normal-form proof in section 2 is used here.

In the proof of the connected-sum theorem at item 3, two limits
are printed as t->0 where the argument requires t->1, and the
last inequality is printed d(1)!=1 where d(1)!=0 is required.
The corrected calculation is

    (1/P_k^(S#T))(1)
      =(1/P_k^(S/soc S))(1)+(1/P_k^(T/soc T))(1)<=-1,

when edim S>=2 and both components have length at least three.
For generalized Golod rings the common-denominator numerator at
the residue field is a product of 1+t^(odd), nonzero at 1.
Thus this proves d_(S#T)(1)!=0, the stated input to their
Tor-vanishing corollary. The preceding source lemma's assertion
that its auxiliary series necessarily has radius exactly one is
unnecessary: positivity on (0,1) suffices for the limiting sign.
Section 3 avoids these typographical issues entirely by its explicit
irreducible cubic and positive-coefficient cancellation proof.

No all-module denominator, generalized Golod property, or
Tor-vanishing is asserted for an arbitrary target T_0. The module
lifting used in specialization requires self-orthogonality; it does
not automatically lift an arbitrary Tor-independent pair. Thus
generic Tor-vanishing has not been specialized as a stronger theorem.

## Canonical implications

Strengthen claim 166 from balanced radical Hilbert function to all
commutative local Gorenstein k-algebras with residue field k and
m^4=0. Its separately stated connected-graded cubic case is now
subsumed. Keep the bicharacter-twist conclusion with its established
grading hypotheses. Add claim 167 as a dependency for this extension.

This is a family theorem, not a resolution of claim 27. No new
conjecture allocation, manuscript, computation, or data/ output is
produced, and the campaign resolution counts are unchanged.
