# The full character space and an invariant of a resolving class

Date: 2026-12-14T19:45:29+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use basic finite-dimensional complex algebras, finite left modules and
a complete hereditary pair (C,V) with basic core T. Let B=End_A(T)^op,
p=s(A), i=s(B), r=(p+i)/2. Use vector-space duality D.

For a right-projective endobimodule M write L(M) for the span, over all
finite modules X and maps f:M X→X, of

    e ↦ tr_X(x ↦ f(e ⊗ x)),

with tensor over A. Define

    m(C) = dim L(E) − tr₀(E),

where Id → E → H is an exact special preenvelope sequence, and tr₀ is
the trace of the action on G₀. The following properties hold.

* This is independent of the choice of sequence. It satisfies

      m(C) + m(DV) = (i−p)/2,        m(DZ) = −m(DV),             (1)

  where DV is over the opposite algebra and Z=DT ⊗_A C belongs to
  the counterpart pair over B. Thus either universal weak sign for
  m would suffice for PIC.
* Both of the integers on the left are unchanged on passing to the
  geometric generic pair in a deformation with a fixed simple quotient.
  They are also unchanged under the nilpotent lifts in either orientation,
  even without an algebra section.
* For general exact functors the excess of character dimension over
  trace can have either strict sign. This happens even on local
  positively graded algebras.

## The identities

Write a and j for the ranks of the dimension vectors of V and C in
G₀(A), and c for that of add T. In the notation of the
[Cartan kernel sequences](2026-10-21-013939-cartan-kernel-sequences.md)
these are the ranks of P, J and SᵗP, respectively. We have

    c = a+j−p.

Indeed ker Sᵗ=P(ker J), with P injective there by the counterpart
presentation. Using the [character comparison](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md)
and the [two Hochschild traces](2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md)
gives

    m(C) = δ(H) − (p−a),       δ(H)=dim HH₀(A,H)−tr₀(H).

The dual formula interchanges a and j. Since the two δ values add
to r−c this proves the first identity, including choice independence.

For the second identity use the exact preenvelope on right B-modules
given by U T with U=Hom_A(T,E A). Rotation gives dim L(U T)=dim L(E).
On right modules the G₀ trace of U T equals its left projective trace,
by the simple and projective pairing. The
[bimodule trace formula](2026-12-12-065537-trace-pairing-of-bimodules.md)
says this last trace exceeds tr₀(E) by r−p, giving (1). In particular
a universal weak sign would force m to vanish by also taking duals.

## Lifting the two dimensions in a marked deformation

Use a finite free algebra over ℂ[[t]] with quotient ℂ[[t]]^p by a
nilpotent ideal giving all the special simples. Take the
[lifted pair](2026-11-18-105144-deformation-invariance-of-the-counting-defect.md).
The simple counts and core counts are unchanged. Moreover the
decomposition map for B is unimodular in this case. The dimension
vectors of the lifted individual summands of T stay the same and
the lifted sum generates the generic core. Thus c is constant. Also
a is constant. It suffices to take the vectors of the core summands
and of the kernels of special precovers of the simples, since they
span by the approximation horseshoe and the Grothendieck presentation.
Use lifted special sequences at the rank-one simples to compute these
vectors on both fibers. Dually j is constant.

We can lift the whole right-projective bimodule sequence Id → E → H
over the diagonal of the family. Here are details of the obstruction
argument. Lift the right projective of H by idempotents and take the
direct sum with the diagonal on the right to get the prescribed
inclusion. Lift the left action successively modulo tⁿ as in the
[bar construction](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
with right-linear entries and with the action on the diagonal fixed.
The multiplication error at the next step is a normalized 2-cocycle
with coefficients Hom_(A^op)(H,E). The bimodule action on this space
uses the two left actions. The cohomology in degree two vanishes.
Indeed filter the space by maps into E times successive radical powers
of A. Right projectivity identifies the quotients with sums of
Hom_ℂ(H S_b,E S_d) by the right tops and radical layers. The
Hochschild cohomology in positive degrees of each such term is
Ext_A in the same degree, zero by the pair. This permits all corrections.
The limit is a right-split sequence. Tensoring with the simple lifts
gives lattices specializing to the required classes, hence the
geometric generic sequence is special on the simples and therefore
on all finite modules.

Now tr₀(H) stays constant from these simple tests. The dimension
of H/[A,H] can only decrease generically by matrix rank. The same
argument on the opposite algebra applies to the other δ. Since their
sum is constant, each is constant. These arguments also work over
the algebraically closed characteristic-zero generic field, where
the ingredients of (1) use only split linear algebra and the pair.

## An acyclic coefficient in a split lift

For one square-zero layer N assume N ⊗_A − takes C to V with zero
first Tor on C. This also gives zero higher Tor there. First take
S=A⋉N. Denote induction by L and restriction by R₀. The
[lifted pair](2026-12-12-075846-lifting-over-nilpotent-ideals.md)
has left class L C up to isomorphism and right class the modules
restricting into V, by derived induction adjunction. Its preenvelope
has cokernel

    H_S = L H R₀.

In fact induce the original sequence on R₀ X, then push out on the
left along the action L R₀ X → X. The Tor condition gives exactness
and the new middle term restricts to E R₀ X ⊕ N H R₀ X, in V. The
cokernel is exact by the same Tor condition, so the middle functor
is exact too.

We use the following observation, where juxtaposition denotes
balanced tensor. The functor N H is exact and

    HH_n(A,N H)=0   (n>0),      dim HH₀(A,N H)=tr₀(N H).          (2)

Indeed there is an exact sequence

    0 → N H → N H E → N H² → 0.

The middle term is external, that is, a sum of modules X ⊗_ℂ e_a A,
since H E is exact valued in add T and hence external by rigidity.
For the last term rotate the two right-projective bimodules N H and
H. This preserves Hochschild homology in all degrees. For example,
use projective bimodule resolutions of both factors, tensor them
in each order, then apply the commutator quotient. They resolve the
products by right flatness and the two traced complexes agree by
signed rotation. The rotated product H N H is again exact valued
in add T, so is external. For an external term Hochschild homology
is concentrated in degree zero with dimension dim e_a X, as follows
by resolving X. This is its G₀ trace. Rotation preserves the G₀
trace by matrix cyclicity. The long exact sequence now proves (2).

Rotating the induction bimodule gives

    HH₀(S,H_S) ≅ HH₀(A,H) ⊕ HH₀(A,H N).

For degree zero this is just balancing and taking commutators.
The last summand has the dimension in (2) by ordinary rotation.
The G₀ trace on S is tr₀(H)+tr₀(N H) by inflation of the simples
and restriction. Thus δ(H_S)=δ(H). The rank a is unchanged since
the new right class restricts to V and includes the inflations of V.
Hence m(C) is unchanged, and (1) gives the same conclusion for m(DV).

## Removing the section

A general square-zero extension has multiplication in a vector-space
splitting given by the bimodule actions and a normalized 2-cocycle.
Multiply the cocycle by t to obtain a marked family with split special
fiber and constant generic algebra after the isomorphism scaling the
ideal coordinate by 1/t. Its simple quotient is marked since the
preimage of the radical is nilpotent.

For each X in C choose a lift over the original extension as in the
nilpotent lifting theorem. In coordinates X ⊕ N X the ideal acts
by the canonical multiplication to the second summand, and the
actions of elements of the chosen section are lower triangular.
Scale their off-diagonal blocks by t. This gives a lattice since
the multiplication identities for those blocks are linear with the
cocycle on the other side. The special fiber is the induced module
and the generic fiber is the original lift after the same scaling
identification. In particular take X to be the domains of special
precovers of simples. The resulting maps to the inflated simples
are special precovers on the split fiber and give precisely the
chosen lifted precovers on the generic fiber. Their domains generate
the left classes by extensions and summands, so the comparison uses
the intended pair. Scalar extension here preserves the pair given by
the finite simple certificates and preserves the trace calculations
by rank, using the formula with δ.

This proves invariance for one layer. The successive layers satisfy
the same hypotheses by the nilpotent lifting theorem. Duality and
(1) allow each step in either orientation.

## Both signs for general exact functors

For the negative sign, take A=ℂ[x]/(x³) and M the kernel of
multiplication A ⊗_ℂ A → A. As a right module it is free on
v=x⊗1−1⊗x and x v, by expansion in the left basis. We have

    x² v + x v x + v x² = 0.

On a module with x acting by X the operator Y assigned to v
by a map M X₀→X₀ (with X₀ denoting the module) satisfies

    X² Y + X Y X + Y X² = 0.

A character is determined by the traces of Y, X Y and X² Y by
cyclicity. The last two vanish. For X² Y take the trace of the
equation. For X Y restrict to the diagonal blocks of Y in a Jordan
decomposition of X. At size two the equation gives Y₂₁=0 and at
size three it gives Y₂₁+Y₃₂=0, using upper Jordan blocks. The
one-dimensional simple permits nonzero trace of Y, so dim L(M)=1
and tr₀(M)=2.

For the positive sign put A=ℂ[x,y,z]/(x²,y²,z²), with variables x_i,
and let P=A ⊗_ℂ A. Use the cokernel M of

    P → P³,       1⊗1 ↦ (x_i⊗1−1⊗x_i)_i.

This is free on the right of rank 17. In fact the product of the
three sums x_i⊗1+1⊗x_i is killed by the map and spans a free right
summand by the coefficient of xyz in the first slot. On right tops
the kernel is just the socle of A, generated by xyz. The map on
a complement of this rank-one summand is therefore split injective
on the right, by lifting the left inverse on tops. Thus tr₀(M)=17.

The commutator quotient of P³ is A³ by multiplication. A character
on M pulls back to a functional on A³. On every module with
operators X_i we can take any triple of matrices Y_i satisfying

    Σ [X_i,Y_i] = 0.

These are exactly the conditions for the map determined by Y_i on
the three free bimodule generators to descend. It follows that
every triple (a_i) in the annihilator of all the characters satisfies

    (a_i(X))_i = ([Z,X_i])_i

for some matrix Z on each given module, by transposing the equation
on Y_i with the nondegenerate matrix trace pairing. In particular,
on the regular module this says x_i ↦ a_i defines a derivation of A,
since commutation with Z satisfies the product rule. Taking the
cyclic modules A/I shows the derivation preserves every ideal I.

Such derivations form a space of dimension at most six. Preservation
of (x_i) gives

    a_i=x_i (b_i+Σ_{j≠i} c_ij x_j) + d_i xyz.

Preservation of (x_i−x_j) gives b_i=b_j and c_ik=c_jk for the
remaining index k. Preservation of (x−yz) makes the common b satisfy
b=2b, so b=0. This leaves at most three c and three d parameters.
Consequently dim L(M)≥24−6=18>17.

## Canonical implications

This separates the discrepancy into two quantities stable under the
available changes of the Cartan matrices. Exactness of the functor
alone does not supply a sign. Neither example is a counterexample
to resolving PIC.
