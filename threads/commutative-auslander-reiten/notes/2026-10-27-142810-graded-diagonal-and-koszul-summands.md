# The graded diagonal extends the Koszul summand obstruction

Date: 2026-10-27 14:28:10 JST
Agent: /root/structural_route; ordinary-summand transfer by /root/dg_realization; promoted by /root. The sufficiency of
surjectivity in the truncation step was also supplied by /root.
Status: proved/agent from existing finite graded data; not independently
audited or owner-checked. No new resolutions or numerical jobs.

This continues [the scalar-Koszul summand theorem](2026-10-27-142129-summands-of-scalar-koszul-constructions.md) and its native
scalar-ideal calculation. It does not audit them. The new outcome is
a graded indecomposability criterion that uses only diagonal internal
degrees, and extends the U31 obstruction from two independent linear
scalar directions to four. The full fourteen-direction case remains
open, with a precise finite diagonal window left to determine.

## 1. Graded criterion

Let R be a finite-dimensional positively graded commutative local
Gorenstein k-algebra. Let M be a graded module whose ordinary stable
endomorphism ring E is local. Let x_1,...,x_q be homogeneous linear
scalars whose images minimally generate their E-ideal. Use the
convention M(d)_j=M_(j+d), and put

    N=K_R(x_1,...,x_q) tensor_R M.

The exterior-degree-j Koszul term has cohomological shift [j] and
internal shift (-j). Suppose that

    Ext_R^p(M,M)_{-p}=0       for 1<=p<=q.            (1)

Then the degree-zero graded stable endomorphism ring of N is local.
In particular N is indecomposable in the graded stable category.
Ordinary Ext groups outside the internal-degree diagonal in (1)
are allowed to be nonzero.

## 2. Proof by graded connective truncation

Let C be the bigraded dg endomorphism algebra of a graded complete
resolution of M, with cohomological degree a and internal degree d.
Let A=tau_{<=0} C denote its good cohomological truncation, performed
separately in every internal degree. Scalars remain central cycles.
Set L_A=K_R(x) tensor_R A and L_C=K_R(x) tensor_R C.

The earlier minimal-Koszul and triangular-matrix argument applies to
A independently of the positive cohomology of C. Thus
H^0 End_A(L_A), with all internal degrees admitted, is a finite local
algebra. Its internal-degree-zero subalgebra is local as well: it is
a finite-dimensional unital subalgebra of a local algebra, and its
image in the residue division algebra is again a division algebra,
with nilpotent kernel.

Consider the map of endomorphism complexes in internal degree zero,

    End_A(L_A)_0 -> End_C(L_C)_0.                    (2)

Filter its cone by the finite Koszul term positions. A contribution
between exterior degrees j and i uses a coefficient of C with
internal degree j-i. If p=i-j, a degree-zero endomorphism uses
cohomological degree p and internal degree -p. The cone of A->C
has only positive cohomology. Consequently the degree-zero terms
on the cohomology page of the finite filtration of the cone in (2)
are precisely sums of

    H^p(C)_{-p},        1<=p<=q.                    (3)

They vanish by (1), so H^0 of that cone is zero. Therefore (2)
induces a surjection

    H^0 End_A(L_A)_0 -> H^0 End_C(L_C)_0.            (4)

Surjectivity is enough. There is no claim of injectivity: near-
diagonal groups can contribute H^-1 of the cone and hence a kernel
in (4). The nonzero quotient on the right is local because the
source is local. It is exactly the graded stable endomorphism ring
of N. This proves the criterion.

The object is nonzero by the nilpotent-scalar cone argument. The
existing single-cone theorem also gives nonzero ordinary first
self-Ext of the entire N, whenever q>0.

## 3. Four diagonal vanishings already follow from existing data

Take the recorded U31 over A30 in characteristic two. The source
proves Ext^1(U,U)=Ext^2(U,U)=0, so the first two groups in (1)
vanish.

Put C_U=Omega^-1 U. The completed native calculation preserved in
[the universal-extension size note](2026-10-27-123443-universal-extension-size.md)
records

    Hom_gr(Omega^2 U,C_U(-3))=0.                     (5)

This was a small completed component of the existing degree-minus-
three calculation, not a new numerical assertion. Dimension
shifting gives

    Ext^3(U,U)_{-3}=Ext^1(Omega U,C_U(-3))_0.

The last group is a quotient of the Hom space in (5), by applying
Hom(-,C_U(-3)) to the projective-cover sequence of Omega U. Hence

    Ext^3(U,U)_{-3}=0.                              (6)

The existing fourth-Ext support calculation gives

    Ext^4(U,U) is supported only in internal degree -2.

In particular Ext^4(U,U)_{-4}=0. For this last conclusion even the
earlier support containment in {-3,-2} suffices. Its provenance is
the same size note and
[the support note](2026-10-27-122659-universal-extension-graded-support.md).
No global linearity of the resolution is assumed or deduced.

Combining these statements gives

    Ext^p(U,U)_{-p}=0        for p=1,2,3,4.          (7)

All cited finite data and the resulting vanishings persist after
any field extension of F2, at the existing base-change scope.

## 4. Consequence and the remaining finite window

The new scalar-ideal computation gives

    E=stableEnd_A30(U),   dim E=31,
    I=mE,                dim I=14,
    (rad E)I=0,          Ann_A30(E)=m^2.

Thus q for a tuple of homogeneous linear scalars is exactly the
rank of their span in m/m^2. Any q independent linear directions,
for 1<=q<=4, satisfy the minimality hypothesis. By (7), their
Koszul object is indecomposable in the graded stable category and
has nonzero ordinary first self-Ext. Redundant directions split
off shifts `N[j](-j)`, so graded proper-summand extraction gives no
new rigid object in this range.

For the full fourteen-direction graded object, the same criterion
would follow from the remaining finite list

    Ext^p(U,U)_{-p}=0        for 5<=p<=14.            (8)

No vanishings in (8) are established here. Failure of one of them
would mean that this sufficient criterion is unavailable; it would
not itself construct a new idempotent or a rigid summand. The
higher products and the actual endomorphism algebra would still
need to be determined.

There is presently no justified propagation from (7) to (8), nor
to all positive degrees. The known Betti-growth proof deliberately
does not require a linear resolution; linearity has only been
certified through the previously recorded finite stages. Even
global linearity by itself would not supply the missing diagonal
self-Ext vanishing. No large fifth-through-fourteenth resolution
was started for this bounded continuation.

## 5. Ordinary summands

This section is a separate constructing argument by /root/dg_realization,
requested by /root. It does not independently audit the preceding proof.

### Finite graded endomorphism algebras

Let k be algebraically closed and let E be a finite-dimensional
Z-graded unital k-algebra. If E_0 is local, then E is local.

Indeed, the grading defines an algebraic action of the torus G_m on E.
Its Jacobson radical J is invariant under every automorphism, hence
under this torus. A torus-invariant subspace is a direct sum of weight
spaces, so J is homogeneous. Consequently E/J has a Z grading, and
the map E_0 to (E/J)_0 is surjective. Its target is local.

Write E/J as a product of matrix algebras over k. The connected torus
preserves each simple factor. On a factor M_n(k), its action is an
algebraic homomorphism to PGL_n; its image is contained in a torus and
is conjugate into the diagonal torus. Thus the fixed subalgebra of
that factor contains n orthogonal nonzero diagonal idempotents. If
there is more than one simple factor, their central identities also
give nontrivial idempotents in (E/J)_0. Locality of (E/J)_0 therefore
forces exactly one factor and n=1. Hence E/J=k and E is local.

This argument works in every characteristic. It uses only the usual
weight decomposition of a torus representation and diagonalization of
a torus in PGL_n. No assertion about an arbitrary finite grading group
is intended.

### Modules and stable modules

For a finite graded module M over a finite-dimensional graded k-algebra,
the ordinary algebra End(M) is the direct sum of its homogeneous map
spaces. These form a finite Z grading. Therefore locality of the
degree-zero graded endomorphism algebra implies locality of ordinary
End(M), and M is ordinarily indecomposable.

The same statement applies to stable endomorphisms. The ideal of maps
factoring through projectives is homogeneous: decompose the two maps
of such a factorization into homogeneous pieces, using a finite graded
free module as the intermediate module and its shifts as needed.
Every homogeneous component still factors through a projective.
Thus stable End(M) is a finite Z-graded algebra, and locality in degree
zero implies ordinary stable locality.

An ordinary stable-local module has precisely one nonprojective
indecomposable summand. To conclude ordinary indecomposability of M,
one must first remove its projective summands. Over a finite graded
local algebra, removing all graded free summands is sufficient. To see
this, take a graded Krull--Schmidt decomposition. Each summand has local
degree-zero End and is therefore ordinarily indecomposable by the
preceding argument. If its underlying ordinary module is projective,
it is free; graded Nakayama then identifies it with a shift of the
graded rank-one free module. Thus no ordinary projective summand can
remain after all graded free summands are removed.

### Application and field scope

The structural agent's Koszul-diagonal criterion supplies local
degree-zero stable End after deleting graded free summands. Over an
algebraically closed field, the argument above upgrades that conclusion
to ordinary indecomposability, without strengthening its diagonal
vanishing hypotheses.

Over a general field, apply the argument after scalar extension only
when the graded-locality criterion remains valid there. In the current
application the criterion is proved from diagonal Ext vanishings and
the same scalar construction, so its proof may be applied over the
algebraic closure: finite-dimensional Ext base change preserves those
vanishings. Ordinary indecomposability after extension implies ordinary
indecomposability before extension. Alternatively it suffices that
the original degree-zero local End algebra have residue field k, since
it then remains local under field extension.

This addendum supplies the transfer of the structural agent's q≤4
graded conclusion to its ordinary nonprojective module. It does not
establish any new diagonal vanishing and does not change the q bound.

For U31 the native calculation gives residue field F2 for ordinary and
stable End. Those local algebras remain local after algebraic closure,
as their radicals are nilpotent and their quotients become the extension
field. Scalar-ideal independence and the diagonal vanishings persist
under this extension. The graded criterion can therefore be reapplied
there, followed by ordinary locality and descent. Thus every scalar
Koszul object on up to four independent linear directions has exactly
one nonprojective indecomposable summand, and that summand is nonrigid.
Redundant homogeneous linear directions only split off shifts.

## Canonical implications

The diagonal criterion extends beyond an interval of ordinary Ext
vanishing. For U31 it excludes ordinary nonprojective summand extraction
in up to four independent linear directions. The full fourteen-direction
construction still has the unresolved sufficient test in diagonal degrees
five through fourteen. No new vanishing in that window or universal
ARC conclusion is claimed. Nongraded coupled constructions and
non-Gorenstein rings remain within the campaign scope.
