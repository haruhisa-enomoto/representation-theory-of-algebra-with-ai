# An ordinary finitely presented weight marker and its noncompact adjoint

Date: 2026-10-09T23:09:58+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

This construction makes the degree-zero reset an ordinary idempotent
operation. It also identifies the cost: its actual right adjoint does
not preserve compact objects, even on the distinguished witnesses.
It therefore does not give a finite-dimensional GSC counterexample.

Work over Q. Let P be the five-generator graded algebra of claim25,
with P_0=R, degrees of x_i,y_i,t equal to1,-1,0 and zero differential.
Here P is used as an ordinary algebra. Adjoin h,s with relations

    h x_i - x_i h = x_i,
    h y_i - y_i h = -y_i,
    h t = t h,
    h s = s h,    h²s=h,    s²h=s.

Call the result B. It has seven generators and thirteen defining
relations. Put p=1-hs. Then p²=p, hp=ph=sp=ps=0. The grading of P
extends to B by giving h,s degree zero.

## The corner is the exact recursive algebra

For a homogeneous word r of P-degree d, h r=r(h+d). Consequently

    p r h = -d p r.

If d is nonzero, multiply by p to obtain p r p=0 and then by s to
obtain p r s=-(1/d)p r. If d=0, multiplication by hs gives
p r(1-p)=0, so p r=p r p and p r s=0.
These reductions use that every nonzero integer is invertible in Q.

Start a word of B with p and move through its P-homogeneous factors,
h and s in order. At each h or s the displayed rules replace that
factor by a scalar (or kill the word), depending on the accumulated
P-degree. Thus pB_d=pP_d. Multiplication by a final p kills every
nonzero degree and leaves pBp=pP_0p=pRp. The map R→pBp, r↦pr,
is therefore a surjective unital algebra map, with corner unit p.

For injectivity, use the graded Fock modules W_n=F⟨n⟩ from claim25,
for every n≥0. Let h act by the internal degree j on (W_n)_j,
and s act by 1/j for j≠0 and by zero at j=0. The defining relations
of B all hold. The idempotent p acts as projection to degree zero,
which is the coordinate R-module Y_n. The family Y_n jointly detects
R. Hence pr=0 in B implies r=0 in R, and

    pBp ≅ R.

The analogous reduction from the right gives B_d p=P_d p. These
identifications are not merely surjections of R-modules: P_d→pP_d
and P_d→P_d p are injective as well. A nonzero homogeneous element
has a nonzero action between two Fock components. To see this directly,
write it in the normal forms x_α r y_β from claim25 and reduce to
degree zero by multiplying by word operators. For positive degree,
the Cohn relations give Σ_{|α|=d}x_α y_α r=r, so one y_α r is
nonzero; the negative-degree argument uses r x_α. Faithfulness of
the coordinate representation of R detects that element. Choosing
the internal shift of F that places the source or target component
in degree zero then detects r p or p r, respectively.
Here shifts with a negative index are allowed for this detection;
they are legitimate B-modules even when their degree-zero part is zero.

Thus, as one-sided R-modules,

    Bp ≅ ⊕_{d∈Z} P_d,       pB ≅ ⊕_{d∈Z} P_d.

Each component is finitely generated projective on both sides, by
claim25. Both displayed modules are projective, but are generally
not finitely generated over R.

## Exact ordinary adjoints and reset

Let a:B-Mod→R-Mod take pM, let I=Bp tensor_R -, and let
J=Hom_R(pB,-). Then I⊣a⊣J, all three functors are exact, and
aI=aJ=Id. With the source adjunction H⊣G from claim15, define

    T=I H a,          T^R=J G a.

These are the actual adjoint functors. As in claim25,
TT^R≅Ia with its induction counit, and T applied to that counit
is an isomorphism on every B-module. Also I(Y_n) identifies with
the weight-labelled Fock module W_n above, so it has exact
T-lifetime n+1. The identification follows componentwise from
B_d p≅P_d and the multiplication description in claim25.

The coordinate Y_n is finitely generated projective over R: its
coordinate matrix block is a central direct factor of R. Therefore
W_n=Bp tensor_R Y_n is finitely generated projective over B.
This supplies compact witnesses for the ordinary reset.

## The reset does not preserve the compact generator

The R-module a(B)=pB is a direct sum of its homogeneous components.
For every negative d, P_d is a nonzero finite free left R-module,
and H(P_d) is again a nonzero free module. Hence H(pB) contains
an infinite direct sum of nonzero R-modules and is not finitely
generated. This last assertion follows directly because each finite
set of elements has support in only finitely many summands.

Induction I reflects finite generation. If I(Y) is generated over B
by finitely many tensors, collect the finitely many elements of Y
appearing in those tensors and let Y0 be their R-span. The image
of I(Y0) contains the proposed generators. Thus I(Y0)→I(Y) is
surjective, and applying a gives the surjection Y0→Y. It follows
that Y is finitely generated.

Consequently T(B)=I H(pB) is not finitely generated over B. Since it
is concentrated in degree zero, it cannot be a perfect complex.
Thus this actual reset does not preserve Perf(B). In particular, a
compact-preserving localization sending a finite-base generator to B
cannot globally intertwine its perfect tensor kernel with this T.

## The actual right adjoint is noncompact on each compact witness

The obstruction is visible even on W_n. Since aW_n=Y_n and
G(Y_n)=Y_(n+1), one has

    T^R(W_n)=J(Y_(n+1))=Hom_R(pB,Y_(n+1)).

The direct-sum decomposition of pB makes this a product over all
integers d of Hom_R(P_d,Y_(n+1)). Infinitely many of these factors
are nonzero finite-dimensional Q-vector spaces, since P_d is free
for d<0. The product has uncountable underlying set.

B has a countable underlying set: it is a finitely generated algebra
over Q. Every finitely generated B-module therefore has a countable
underlying set. It follows that T^R(W_n) is not finitely generated,
and hence is not perfect. This argument uses Q only to make the
failure of finite generation immediate by cardinality.

The adjoint is an ordinary coinduced completion, whereas I(Y_n) is
the direct-sum Fock module. Replacing the product by the graded
coinduction from claim25 would change the ambient category and the
actual right adjoint. That replacement cannot be made silently in a
finite-dimensional regular-module test.

## Exact remaining issue

An ordinary finite presentation can therefore encode R as an idempotent
corner and turn its reset into an ordinary exact functor with an actual
eventual counit. What it does not provide is a perfect tensor kernel
with a compact-preserving right adjoint. The failure occurs already on
B and on the compact witnesses W_n, not merely on arbitrary large modules.
No assertion excludes a different finite realization or a correction
that changes these functors outside the witness subcategory.
