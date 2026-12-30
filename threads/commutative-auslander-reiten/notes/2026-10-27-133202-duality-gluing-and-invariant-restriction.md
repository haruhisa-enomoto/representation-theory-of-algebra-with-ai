# Duality gluing by tensor exchange and invariant restriction

Date: 2026-10-27 13:32:02 JST
Agent: /root/dg_realization; additional Hilbert divisibility and stabilization consequences by /root; promoted by /root

Status: new arguments are `proved/agent`, without independent audit or
owner checking. The Jørgensen–Şega input retains its recorded
`proved/literature` status. No numerical algebra/module calculation was
performed. No ARC witness is obtained.

## 1. An actual commutative Frobenius gluing construction

Let A be a finite-dimensional commutative local Frobenius k-algebra with
residue field k, and suppose char k≠2. Put n=dim A. Suppose finite
A-modules U,V satisfy

    TateTor_i^A(U,V)=0 for every integer i.

Write D=Hom_k(−,k). Form

    T=A tensor_k A,
    sigma(a tensor b)=b tensor a,
    M=U tensor_k DV,
    B=T^sigma.

This is a tensor-product stage followed by a fixed-subring stage. Both T
and B are commutative Artinian local Frobenius rings. Moreover

    Tor_i^T(M, sigma(DM))=0 for all i>0,                 (1)

while after restriction to B there is an actual identification

    Res_B(sigma(DM))=D(Res_B M).                         (2)

Thus this construction does identify the twisted dual with the ordinary
dual over a new commutative Frobenius ring. The missing issue is whether
the all-degree Tor vanishing survives that restriction.

### Proof of the Tor formula

Complete-resolution duality over a symmetric Artinian algebra gives

    D TateTor_i^A(DU,DV) ≅ TateTor_(−i−1)^A(U,V).

One may obtain this directly from a complete free resolution P of U:
the complex with terms D(P_(−i−1)) is a complete resolution of DU.
Dualizing its tensor product with DV identifies its homology with the
homology of P tensor V with indices reversed and shifted by one. Hence
the Tate-Tor hypothesis also gives Tor_i^A(DU,DV)=0 for i>0.

As a T-module, sigma(DM) is V tensor DU. Tensor products of free
resolutions over the field k give the ordinary Künneth formula

    Tor_i^T(U tensor DV, V tensor DU)
      ≅ direct_sum_(p+q=i)
           Tor_p^A(U,V) tensor_k Tor_q^A(DV,DU).

For i>0, at least one positive-index factor is zero. This proves (1).
Since sigma fixes every element of B, twisting does nothing to a
restricted B action. Vector-space duality commutes with restriction,
proving (2).

### Why the fixed ring is Frobenius

Choose a Frobenius functional tau:A→k. The tensor-product functional
tau tensor tau on T is sigma-invariant. Its restriction to B is
nondegenerate: for 0≠b∈B, choose t∈T with
(tau tensor tau)(bt)≠0, and replace t by (t+sigma(t))/2. This replacement
lies in B and has the same nonzero pairing with b. Thus B is Frobenius.

The ring T is local with residue k, and B is local with radical
B intersect rad T. Therefore every finite B-module has vanishing positive
Ext into B. In particular any positive self-Ext vanishing achieved after
the restriction would meet the regular-target ARC condition automatically.

The underlying fixed space is the symmetric tensor square, so

    dim T=n²,    dim B=n(n+1)/2.

If n>1, T is not flat over B. A finite flat module over the local ring B
would be free, but its required rank would be 2n/(n+1), strictly between
one and two. This is an exact obstruction to using a flat change-of-rings
argument for (1), not merely an absence of a chosen proof.

## 2. What ordinary duality and descent cannot supply for free

Several precise compatibility issues are visible before calculating Tor
over B.

First, changing the Frobenius functional on a commutative Frobenius ring
does not convert D into the twisted functor sigma D. Its dual bimodule
is the ordinary regular bimodule; every other Frobenius identification
differs by multiplication by a unit. A nontrivial ring automorphism cannot
be absorbed by that operation. More formally, a natural isomorphism
sigma D≅D would give sigma≅Id on modules; evaluating at the regular
module and imposing naturality with respect to multiplication maps forces
sigma(a)=a for every a.

Second, if the particular T-module M already had sigma M≅M, then
sigma(DM)≅DM, and (1) would already give a self-orthogonal module over T.
The same conclusion holds if those modules are only stably isomorphic,
because positive Tor ignores projective summands. Thus imposing the
equivariance datum needed for ordinary descent is already the missing
self-dual-Tor condition over the original tensor ring. It is not an
independent automatic repair.

Third, a Frobenius square-zero or nonsplit cover R→A cannot make two
unchanged inflated modules into a new dual pair. If U is inflated from A,
then Hom_R(U,R)≅DU as an R-module, and the latter is inflated from the
usual A-dual. Thus an inflated V can be its dual only if V≅DU already
over A. Any useful cover must change the modules or give the new kernel
a genuinely nonzero action. This observation does not assume that the
cover splits.

The invariant restriction avoids demanding equivariance of M, which is
why it is a real new construction. Its nonflat change of rings is also
exactly where new Tor can enter. The next two sections show that it does
enter for the available inputs.

## 3. The Jørgensen–Şega pair yields a 78-dimensional test ring

Use the source pair from the earlier Tor-realization note:

    H_A=1+5t+5t²+t³,
    H_U=2t+8t²+2t³,
    H_V=2+2t.

Here dim A=12, dim U=12 and dim V=4, and all Tate Tor groups of U,V
vanish. Work over Q with any nonzero source parameter, for example 2,
so the characteristic-two issue does not arise.

The invariant grading satisfies

    H_B(t)=(H_A(t)²+H_A(t²))/2
          =1+5t+20t²+26t³+20t⁴+5t⁵+t⁶.

Thus B has dimension 78 and socle degree 6. After shifting M to start
in degree zero, the tensor construction gives

    H_M=(2+8t+2t²)(2+2t)=4+20t+20t²+4t³.

The restricted module has dimension 48 and width 3. It is nonfree over
B by dimension. The existing graded Euler theorem says that a nonzero
graded module with all positive self-Ext zero must have width at least
the algebra's socle degree. Hence this M does not have all positive
self-Ext zero over B. The existing finite-window form places a failure
in a degree at most 6+2·3=12.

By B's Frobenius duality, some Tor_i^B(M,DM) with 1≤i≤12 is therefore
nonzero, even though every corresponding positive Tor over T with the
twisted dual is zero. This supplies an explicit family-level failure of
the desired Tor comparison.

The Euler input is retained from

    threads/commutative-auslander-reiten/notes/
      2026-10-27-111719-graded-euler-bounds.md.

This application is a new construction-level consequence, not a new audit
of that theorem.

## 4. A general graded boundary and the available syzygy changes

Suppose A is connected graded Frobenius of socle degree s. Every
projective-free finite A-module is annihilated by soc A. Indeed, a
nonzero socle action on an element gives an injective map A→U: any
nonzero kernel would meet the simple essential socle. Since A is
injective, this map splits off a free summand.

Consequently, if U is projective-free and generated in one degree, its
width is at most s−1. The same holds for V. Their tensor M=U tensor DV
then has width at most 2s−2, whereas the invariant Frobenius ring B has
socle degree 2s. Thus invariant restriction of any such pair fails the
all-degree self-Ext condition. This covers all choices of their action
matrices, not just a sampled pair.

For the Jørgensen–Şega input, the source gives a doubly infinite linear
rank-two complete resolution of U. Every stable shift U_i=Omega^i U,
for every integer i, is therefore generated in one degree and has width
two. The source also explicitly proves that V has a linear resolution.
Thus each positive syzygy V_j=Omega^j V, j≥0, is generated in one
degree and has width at most two. Dimension shifting preserves the
all-degree Tate-Tor condition.

It follows that all pairs (U_i,V_j), with i arbitrary and j≥0, still
fail after invariant restriction: their output width is at most four,
less than six. The finite Euler window gives a failure by degree at most
14. The first cosyzygy of V is covered too. Its socle is concentrated in
degree one, so its minimal graded injective hull is A(-2)^2; its
cosyzygy is generated in degree -2 and supported in degrees -2 through
zero. The [dual-linearity argument](2026-10-27-133524-dual-linearity-and-all-shifts-of-the-tor-pair.md) supplies the remaining information: the normalized dual DV is Koszul by an explicit parameter-inverting ring isomorphism and field descent. Consequently all integer shifts of V have width at most two, and the degree-14 obstruction extends to every pair (U_i,V_j) with i,j in Z.

Two further easy changes do not remove the obstruction, as pointed out
by `/root`. Replacing U,V by U⊕A^r,V⊕A^s leaves the original restricted
M as a direct summand of the new output, so its nonzero self-Ext remains
a direct summand. Taking syzygies or cosyzygies after restriction also
preserves positive stable self-Ext because B is Frobenius. Thus neither
projective stabilization nor a later stable shift repairs this output.

The width assertion is deliberately limited to singly generated degrees.
A general projective-free graded module can occupy a much wider range;
socle annihilation alone does not bound its total graded width by s−1.

## 5. Tensor-factor pairs become cyclic after gluing

There is a stronger, ungraded obstruction for the elementary tensor-factor
pairs. Let C,D be nontrivial commutative local Frobenius k-algebras with
residue field k, and set

    A=C tensor D,
    U=C tensor k,
    V=k tensor D.

The separated-factor free-resolution formula gives all positive cross-Tor
zero. It also gives all Tate Tor zero: a complete resolution in one
factor becomes exact after tensoring with the free leg of the other
module. The modules U,V are each isomorphic to their vector-space duals.

In T=A tensor A, the module M=U tensor DV is the quotient ring
C_first tensor D_second, which is isomorphic to A. Let pi:T→M be
the quotient map killing rad D in the first A factor and rad C in the
second. Its restriction to B=T^sigma is surjective. For c∈rad C,
the invariant element c_first+c_second maps to c; for d∈rad D,
the invariant element d_first+d_second maps to d. These elements and
the unit generate C tensor D as a k-algebra.

Therefore the restricted module is cyclic:

    M≅B/I,

where I is nonzero because dim B=n(n+1)/2>n=dim M. Applying Hom_B(−,M)
to 0→I→B→M→0 gives

    Ext_B^1(M,M)≅Hom_B(I,M)≠0.

The restriction map Hom_B(B,M)→Hom_B(I,M) is zero because I annihilates
M. Nonzero Hom follows by composing a quotient I→k with an inclusion
k→soc M. This obstruction requires no grading and no finite computation.

Thus the tensor-factor inputs fail already in degree one under this
duality-gluing operation, even though their all-degree cross-Tor pattern
is exact and their dual identification after restriction is genuine.

## 6. The remaining engineering datum

The construction furnishes an explicit commutative Frobenius ring and a
dual pair after restriction. It does not furnish the required Tor
comparison, and the available inputs prove that no unconditional such
comparison is possible.

A continuation using the JS invariant ring must change the restricted
module beyond projective stabilization and stable shift. If it remains
graded, a potential self-orthogonal projective-free summand must have
width at least six; the tensor-factor construction must additionally
cease producing a cyclic quotient. Genuinely nongraded coupled changes
are a separate possibility, not ruled out by the width argument alone.

Equivalently, a more elaborate duality gluing would need to preserve
all-degree Tor through the ramified invariant step while changing the
module enough to avoid these obstructions. Merely replacing the
Frobenius functional, adding a nonsplit cover with both legs inflated,
or imposing an already sufficient equivariance condition does not supply
that missing datum. No universal obstruction to arbitrary changed
modules over B is asserted.

## A stronger Hilbert constraint on the 78-dimensional invariant ring

Constructing provenance: /root supplied this additional consequence.
Write f(t)=1+5t+20t²+26t³+20t⁴+5t⁵+t⁶. This polynomial is irreducible
over Q. Indeed, modulo 5 it is t⁶+t³+1, whose roots are precisely the
primitive ninth roots of unity. The multiplicative order of 5 modulo 9
is 6, so each such root has degree 6 over F5. Thus the monic reduction
is irreducible, and Gauss's lemma gives the assertion over Q.

For any nonzero finite graded self-orthogonal B-module N, the recorded
graded Euler identity gives

    H_End(N)(t) f(t^-1)=H_N(t^-1) H_N(t).

The reciprocal irreducible f therefore divides H_N in Q[t,t^-1].
After shifting N to begin in degree zero, monic polynomial division
shows that H_N=f g with g in Z[t]. Consequently

    dim_k N is a positive multiple of 78.

If N has width exactly six, then H_N=c f for a positive integer c.
This is necessary, not sufficient: neither this Hilbert profile nor the
dimension divisibility constructs a self-orthogonal module. The argument
applies to the invariant ring in Section 3 and all graded modules over
it, beyond the particular tensor outputs.

## Sources and scope

The local catalog was checked before using the already available source:
David A. Jørgensen and Liana M. Şega, *Nonvanishing Cohomology and Classes
of Gorenstein Rings*, arXiv:math/0306001v2,
https://arxiv.org/abs/math/0306001v2.

Local TeX:
`references/items/arxiv/math-0306001v2/source/arxiv-source.tex`.
Locators: lines 477–509 for the ring; 542–578 for U and its complete
resolution; 630–636 for its Hilbert series; 963–1078 for V and the
Tor/Ext computation; 1063–1069 for the explicit all-integer Tate-Tor
remark; 1073–1080 for V's linear resolution and Hilbert series.

The predecessor construction and the distinct failed quotient-idealization
step are in `2026-10-27-100904-tor-independent-quotient-realization.md`.
That failure is not reused as a substitute for the new arguments here.
The derived-corner target and the A4/A5 calibration are retained from
`2026-10-27-130220-stable-dg-realization-constraints.md` and
`2026-10-27-131447-two-term-dg-input-and-corner-calibration.md`.

No new data/ artifacts or computational certificates were produced; the displayed numerical conclusions follow from the proofs and existing source inputs.
