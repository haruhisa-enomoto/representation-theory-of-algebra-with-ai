# Ordinary dual complexes and a nonformal nine-dimensional corner

Date: 2026-10-13T16:26:28+09:00
Agent: assistant (pi; openai/gpt-6-astra)
Status: proved/agent; not independently audited or owner-checked

## Scope and outcome

The target remains an ordinary finite-dimensional GSC counterexample.
This note supplies an exact ordinary-complex test for either side of a
finite two-term dg corner, with no symmetry or side-projectivity assumption
on its degree-zero algebra. It also constructs a genuinely nonformal
nine-dimensional dg algebra over F_2 whose dual is perfect on BOTH sides.
The latter has explicit finite dual models, not merely a bounded numerical
resolution. Its associated ordinary 21-dimensional context instead has
BOTH regular injective dimensions infinite.

Thus nonformality can coexist with a successful finite dual construction,
but this particular correction repairs both dg sides and does not repair
the ordinary auxiliary modules. Neither example is a GSC counterexample.
The [preceding descent note](2026-10-13-143423-two-term-dg-descent-and-the-failure-of-self-dual-bridge-repairs.md)
explains why an asymmetric corner is necessary in the original source bridge.
The general criterion below does not require that source bridge.

Modules are right modules unless otherwise specified. D is field duality,
complexes are cohomologically graded, and paths multiply in traversal order.

## 1. Replace dg dual perfection by a specified ordinary two-term complex

Let S be any finite-dimensional algebra and M a finite S-bimodule. Let
h:M→S be an S-bimodule map satisfying

    m h(n) = h(m) n,       m,n in M.

Define the dg algebra E by E^0=S, E^(-1)=M, d=h, and M²=0. The crossed
identity is precisely the remaining differential Leibniz condition.
There is an ordinary Morita context

    R = [[S,S],[M,S]],

whose pairings are x·m=xh(m) and m·x=h(m)x. Let e and f denote its upper
and lower diagonal idempotents. In particular

    dim R = 3 dim S + dim M.

For a right S-module Y put

    j(Y) = Hom_S(Rf,Y).

This is the actual coinduction functor, with its right R-action. It is exact
because Rf is free of rank two as a right S-module. Set I_e=D(Re), and let

    eta: I_e → j(I_e f) = j(DM)

be the actual restriction–coinduction unit. Define the ordinary complex

    P = [ I_e --eta--> j(DM) ]

with terms in degrees 0 and 1.

**Dual-complex criterion.**

    DE is perfect as a right E-module
        iff P is perfect as a right R-complex.

Apply the same construction to S^op, M^op and h^op to test the left side.
No projectivity of either side of M, symmetry of S, or formality of E is
assumed. In particular this is not a forget-the-differential assertion.

In components, j(Y)=(Y,Y). The upper-to-lower copy of S acts by the natural
identification, while the reverse M-action factors through h. The map eta
has upper component Dh:DS→DM and lower component id_DM. These component
formulas retain the full module actions; the complex is not specified just
by its two cohomology modules.

### Proof

Let u:fR→eR be represented by 1 in eRf=S and put K=Cone(u). Directly,
End_R(K) has terms

    M → S⊕S → S

in degrees -1,0,1, with maps m↦(h(m),h(m)) and (a,b)↦a-b, up to cone
sign conventions. The diagonal copy of S together with M is the dg
subalgebra E, and its inclusion is a quasi-isomorphism. The quotient is
a contractible copy of S→S. This calculation uses no symmetry of S.
Also Kf is acyclic and RHom_R(K,eR)=0.

For an arbitrary derived right R-module X define

    pi(X) = Cone(X → j(Xf))[-1].

Restriction to f followed by j has the displayed actual unit. It follows
that pi(X)f is acyclic, pi(eR)=0, and pi(fR)=K[-1]. Consequently pi sends
perfect R-complexes to thick(K). Conversely, a perfect complex whose
f-restriction is acyclic belongs to thick(K), since it is its own pi-image.

K detects the entire kernel of restriction: if Xf=0 and RHom_R(K,X)=0,
the triangle fR→eR→K gives Xe=0 as well, hence X=0. Thus the usual
compact-generator equivalence identifies this kernel with D(E), and
identifies its perfect objects with thick(K). One can equivalently use
the evaluation counit from K⊗_E^L RHom_R(K,X); its cone is in the same
kernel and is invisible to K, hence zero.

Put

    Q = D RHom_R(K,R).

The finite-projective duality identity gives

    RHom_R(K,Q) = D RHom_R(K,K).

Since maps from K to j(-) vanish, pi(Q) has the same image under
RHom_R(K,-). Under End_R(K)≃E it therefore represents DE with its
actual right E-action.

Write I_f=D(Rf). The complex Q has terms I_f in degree -1 and I_e in
degree 0. Moreover I_f=j(DS), and its coinduction unit is an isomorphism.
In the cone defining pi(Q), cancel this isomorphism. The remaining
complex is precisely

    [ I_e → j(DM) ],

in degrees 0 and 1, with the degree-zero unit eta above. Thus pi(Q)=P
in D(R). Its perfection in D(R) is equivalent to its membership in
thick(K), hence to right perfection of DE. This proves the criterion.

## 2. A supply of genuinely nonformal crossed data

This construction works over any field. Fix n≥2 and the oriented cycle
with vertices indexed modulo n and arrows a_i:i→i+1. Let

    S = kC_n / (all paths of length n+1),
    c_i = a_i a_(i+1) ... a_(i+n-1).

S is symmetric: the trace taking value one on each c_i and zero on all
other standard paths is symmetrizing. Let J be a subset of the vertices.
Take M with basis v_i for every i and u_i for i∈J, where

    v_i in e_i M e_i,       u_i in e_i M e_(i+1).

Choose scalars alpha_i,beta_i for i∈J. The only possibly nonzero actions
of arrows on these basis vectors are

    a_i v_(i+1) = alpha_i u_i,
    v_i a_i     = beta_i u_i.

Both expressions are zero for i∉J. All arrow actions on the u_i vanish,
and all length-two radical actions on M vanish. These prescriptions
commute on the left and right and define an S-bimodule. Set

    h(v_i)=c_i,       h(u_i)=0.

This is a bimodule map. The c_i annihilate M on both sides, so the crossed
identity holds. The associated E has

    H^0(E) = B = kC_n/(all paths of length n),
    H^(-1)(E) = span{u_i : i∈J},
    dim E = n(n+2)+|J|.

The negative cohomology is annihilated by rad(B) on both sides.

If beta_i-alpha_i≠0, E is nonformal. Indeed, put

    b_i = a_(i+1) ... a_(i+n-1).

The products a_i b_i=c_i and b_i a_i=c_(i+1) are boundaries with chosen
primitives v_i and v_(i+1). Their triple Massey product is

    < [a_i], [b_i], [a_i] >
        = [v_i a_i - a_i v_(i+1)]
        = (beta_i-alpha_i)[u_i],

up to the harmless global convention for the Massey sign. Its
indeterminacy is zero because every radical action on H^(-1)(E) is zero.
A formal dg algebra would have zero in this Massey product. Thus the
nonzero value obstructs formality, not merely a particular choice of
splitting of the underlying complex.

### A numerical filter, not a finite-side certificate

For this family let C be the Euler-dimension matrix of the indecomposable
right projectives e_iE. Its entries are

    C_ij = 1 - 1_(i∈J and j=i+1).

Since E is nonpositive with split basic H^0(E), the classes [e_iE]
generate K_0(perf E). The rows for the right dual summands are the rows
of C^T. Right perfection of DE therefore requires row_Q(C^T)⊆row_Q(C);
left perfection requires the
reverse inclusion. Their ranks agree, so either requirement forces equality.

If 0<|J|≤n-2, equality fails. The row space of C is

    span_Q(1, e_(i+1) : i∈J),

and its column space is span_Q(1,e_i:i∈J). For a proper subset with at
least two omitted coordinates, the space span(1,e_i:i∈J) determines J:
it consists of vectors whose coordinates outside J are all equal. Equality
of the two spaces would force J=J+1. A nonempty proper subset of a single
cycle cannot have that property. Hence DE is nonperfect on both sides
throughout this subfamily, for every choice of alpha_i,beta_i.

This leaves, among others, the one-hole and full-support cases. Passing
this Euler test is not a perfection proof. It does not identify the actual
Massey products or replace the complex in Section 1.

## 3. An explicit nonformal corner with both duals perfect

For the rest of the construction take k=F_2, n=2, J={0}, alpha_0=0 and
beta_0=1. Write a:0→1, b:1→0, x=v_0, y=v_1 and z=u_0. Then

    E^0 has basis e_0,e_1,a,b,ab,ba,
    E^(-1) has basis x,y,z,
    d(x)=ab,       d(y)=ba,       d(z)=0.

The only nonzero radical action on E^(-1) is

    x a = z.

All products of two negative-degree elements vanish. In particular
ay=bx=yb=0, and length-three paths in E^0 vanish. This specifies a
nine-dimensional dg algebra. Its cohomology has dimension five, and
<a,b,a>=[z]≠0 with zero indeterminacy, so it is nonformal.

Put P_i=e_iE and I_i=D(Ee_i). There are actual quasi-isomorphisms

    I_0 ≃ P_1,
    I_1 ≃ Cone(a:P_1→P_0)[-1].

Here the map a is left multiplication by the arrow a, not an arbitrary
map with the same source and target.

### The first quasi-isomorphism

Define P_1→I_0 by sending e_1 to the functional b*. This is a closed
degree-zero element of I_0 at vertex 1 and hence defines a dg-module map.
It sends b to e_0*, and sends ba and y to zero. The source has cohomology
spanned by e_1,b in degree zero. The target has cohomology spanned by
b*,e_0* in degree zero; its remaining pair (ab)*→x* is contractible.
Thus the map is a quasi-isomorphism.

### The second quasi-isomorphism

Let Q=Cone(a:P_1→P_0). Denote elements in P_1[1] by a prime. Its graded
basis is

    degree  0: e_0, a, ab;
    degree -1: x, z, e_1', b', (ba)';
    degree -2: y'.

In characteristic two its differential is

    d(x)=ab,       d(z)=0,
    d(e_1')=a,     d(b')=ab,
    d((ba)')=0,    d(y')=(ba)'.

Consequently

    H^0(Q)=k[e_0],
    H^(-1)(Q)=k[b'+x] ⊕ k[z],

and other cohomology vanishes. The essential right action is

    [b'+x] a = [z].

It comes from the actual relation xa=z: the extra term (ba)' is a boundary.
Thus the degree-minus-one module is the ordinary right projective e_0B,
not the split sum of its two composition factors.

The closed element z*∈I_1[1] at vertex 0 defines a dg-module map
P_0→I_1[1]. Its composite with a:P_1→P_0 is strictly zero because
ay=0. Extend it to Q by sending P_1[1] to zero. The induced cohomology
map sends

    [e_0] ↦ [z*],
    [b'+x] ↦ [a*],
    [z] ↦ [e_1*].

These are bases of the corresponding cohomology of I_1[1]. The map is
therefore an actual quasi-isomorphism Q→I_1[1], proving the second formula.

### Why this repairs both sides

The formulas show DE=I_0⊕I_1 is right-perfect. But they show more:

    thick(DE_right) = thick(P_1, Cone(a)) = perf(E_right).

Field duality now gives left perfection without any uncomputed resolution.
Indeed E_right∈thick(DE_right), so dualizing gives

    DE_left ∈ thick(E_left).

This is the precise reason the construction cannot be asymmetric. In terms
of the right Serre functor, its two projective images are P_1 and the shifted
cone of a, and these already generate the entire perfect category.

More generally, once DE is right-perfect, left perfection is equivalent
to E_right∈thick(DE_right), simply by applying D in both directions.
A successful asymmetric repair must make DE a perfect NON-generator.
This observation is an equivalent-strength boundary, not a new resolution
of the symmetry question.

## 4. The associated ordinary algebra still has two infinite sides

Take the ordinary context R of Section 1 for the nine-dimensional E.
Its dimension is 3·6+3=21. Its dual-complex P is perfect by the proved
criterion, but DR itself is not perfect on either side.

For the left regular dimension, suppose DR were perfect as a right
R-module. Restriction X↦Xf sends perfect R-complexes to perfect S-complexes,
since eRf=fRf=S. It would follow that

    (DR)f = D(fR) = D(M⊕S)

is perfect as a right S-module. Since S is self-injective, this would make
M projective as a left S-module. But all left radical actions on M vanish,
and its nonzero simple summands are not projective over this S. Contradiction.

For the right regular dimension, suppose DR were perfect as a left
R-module. Restriction X↦eX preserves perfection because eR is free as a
left S-module. It would make

    e(DR) = D(Re) = D(S⊕M)

perfect as a left S-module, hence M projective as a right S-module.
As a right S-module M is a length-two uniserial module spanned by x,z
plus the simple spanned by y. The indecomposable projectives of S have
length three, so this M is not projective. Again a contradiction.

Therefore

    id(_R R) = id(R_R) = infinity.

The nonformal correction genuinely makes the corner dual perfect. It does
not make the ordinary regular dual perfect: the two displayed restrictions
retain the extra obstruction.

## 5. Computational provenance and the remaining construction problem

Exploratory exact QPA computations over GF(5), using the installed
qpa-rust 0.2.1 and the Python binding, suggested the small positive case.
They encoded the actual ordinary contexts and unit complexes from Section 1,
then used QPA's projective resolutions of complexes. The engine preflight
passed. The known zero-pairing regular-bimodule and split ideal-plus-dual
examples were positive controls. No custom module-resolution engine was used.

The larger one-hole cyclic probes were bounded diagnostics, not infinity
proofs. Their raw programs and outputs remain disposable scratch, not
canonical computation evidence. Every theorem stated in this note is proved
above without depending on those numerical prefixes. No data/ file was
produced or needed for these proofs.

The current gap is not how to specify a nonformal finite dg algebra or test
its dual. It is how to make its right dual perfect while keeping it a
non-generator. The explicit nine-dimensional mechanism fails that condition
by its cone triangle. Longer bounded prefixes do not settle the remaining
cyclic cases, and the Euler filter does not cover their one-hole or
full-support strata. More general nonsymmetric degree-zero algebras are
also permitted by Section 1. In the original source bridge, any successful
corner would still need all the separate gluing tests from the preceding
note; a dg-only example would not finish the ordinary GSC goal.

## Canonical implications

- Add the actual ordinary dual-complex criterion as claim87. It applies to
  arbitrary finite S, rather than only symmetric source corners.
- Keep the nonformal nine-dimensional construction, its two explicit dual
  models, and the ordinary 21-dimensional obstruction as supporting evidence,
  not as a GSC counterexample or a one-sided finite-regular construction.
- Use the Euler filter only for its stated proper-support cyclic family.
  Do not turn bounded one-hole computations into a family exclusion.
- The campaign remains active and unresolved; independent audits remain
  deferred. No paper edit or owner-checked status is implied.
