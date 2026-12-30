# The Nakayama unit and the finite-id square obstruction

Date: 2026-09-13T22:26:53+09:00
Agent: /root
Status: proved/agent; the identified literature criterion has proved/literature scope

Let A be finite-dimensional over any field, W=DA, and assume
Ext_A^{>0}(W,A)=0. Put E=W*, N=W tensor_A W, and let
L_i=Omega_A^i W, with L_0=W, using a minimal projective resolution
P in nonpositive cohomological degrees. All modules are finite.
Regular duality * switches sides; D is k-duality. Write
K=ker(W->W**) and B=coker(W->W**). Here B denotes a module,
not an auxiliary algebra.

## 1. The complete adjunction defect shifts along the resolution

On the unbounded derived category of left modules, use the adjunction

    F=W tensor_A^L -,    G=RHom_A(W,-),    eta:Id->GF.

Dimension shifting from Tor_{>0}(W,W)=0 gives Tor_{>0}(W,L_i)=0
for every i. Thus F L_i is the ordinary module D(L_i*), and finite
duality gives natural identifications

    GF L_i=RHom_(Aop)(L_i*,A).                      (1)

The degree-zero component of eta_{L_i} is ordinary regular evaluation.
This follows from the tensor-Hom unit and the natural identification
Hom_A(W,DY)=Hom_(Aop)(Y,A), for a finite right module Y.

Let Delta_i be a cone of eta_{L_i}. The projective cover triangles
L_(i+1)->P_i->L_i->L_(i+1)[1], together with naturality of eta,
give morphisms of triangles. The middle vertical map eta_{P_i}
is an isomorphism: F and G restrict to the usual mutually inverse
equivalences between finite projectives and finite injectives.
Taking cones therefore gives

    Delta_(i+1) ~= Delta_i[-1],
    Delta_i ~= Delta_0[-i].                         (2)

One can form these cones with the standard complex models for the
derived adjunction; (2) asserts existence of the induced isomorphisms,
not a choice-free functorial cone in an abstract triangulated category.

The cohomology of Delta_0 is

    H^-1 Delta_0=K,   H^0 Delta_0=B,
    H^r Delta_0=Ext_(Aop)^r(E,A) for r>=1.           (3)

In particular the delayed evaluation kernel is the first layer of
one fixed derived defect. It is not a sequence of unrelated defects.
The unit cone is zero exactly when A is self-injective: zero cone
implies K=0, and the torsionless injective W is projective; conversely
self-injectivity makes W a projective object on which eta is an
isomorphism.

For i>=2 the unit induces ordinary reflexivity of L_i. However (2)
does not split GF L_i as L_i direct_sum Delta_i. The connecting
map Delta_i->L_i[1] need not vanish: its source has positive
cohomology and its target is in degree -1, which is not the
orthogonality direction of the standard t-structure. This differs
from the zero-map argument in the preceding derived-splitting note.

## 2. All positive regular Ext of the dual syzygies

Put X_m=L_(m+1)*, m>=1. Equations (1)--(3) give the entire tail:

    Ext_(Aop)^j(X_m,A) =
      0                              if 1<=j<m,
      K                              if j=m,
      B                              if j=m+1,
      Ext_(Aop)^(j-m-1)(E,A)          if j>=m+2.     (4)

These are isomorphisms of left A-modules. There is also a direct
check independent of the cone construction. Dualizing the resolution
of W gives exact sequences

    0->L_i*->P_i*->L_(i+1)*->0.

Positive Ext dimension shifts through them. For the first sequence,
Ext^1(L_1*,A) is the cokernel of P_0->E*, namely B. For the
second, Ext^1(L_2*,A)=K by the evaluation calculation already proved
in Claim 3. Further shifting gives (4), including its higher tail.

If d=pd_(Aop) E is finite and A is not self-injective, these same
sequences show that every X_m has finite projective dimension and

    m <= pd_(Aop) X_m <= m+1+d.                     (5)

The upper bound follows inductively from the exact sequences, and
the lower bound follows from Ext^m(X_m,A)=K!=0. If E=0, use the
upper bound with d=0; the conclusion is unchanged. Hence a
hypothetical counterexample with pd_(Aop) E finite forces the
right little finitistic dimension to be infinite. Since N=DE,
finite pd of E is equivalent to finite injective dimension of N
on the left. Consequently the Tachikawa hypothesis, together with

    fin.dim(Aop)<infinity and id_A(N)<infinity,

does imply self-injectivity. Neither additional finiteness condition
has been proved from the hypothesis. In particular the canonical
tensor square has not been shown to have finite injective dimension.

## 3. The actual injective complex is not automatically a resolution

Set J=nu(P), applying the ordinary Nakayama equivalence termwise.
It is a bounded-above complex of finite injectives and computes
F W=N under the hypothesis. Moreover, already without the hypothesis,

    End_K(J)=End_A(W)=Aop,
    Hom_K(J,J[r])=0 for every r!=0.                 (6)

Indeed termwise Nakayama is an equivalence on the relevant homotopy
categories, and P is a bounded-above projective resolution. Thus
these groups are Hom_D(W,W[r]), which vanish in nonzero degrees
because W is injective and an ordinary module.

Under the hypothesis the following equivalence holds:

    J is K-injective iff A is self-injective.        (7)

If J is K-injective, its ordinary Hom complex Hom_A(W,J) computes
G N. Termwise inverse Nakayama identifies that Hom complex with P.
The adjunction unit W->G N is then the isomorphism represented by
the termwise projective units. Its degree-zero evaluation is
injective, so K=0 and W is projective. Conversely, for a
self-injective algebra the minimal resolution P is concentrated in
degree zero, and J is an injective module, hence K-injective.

Therefore (6), together with ordinary bounded cohomology of J,
does not provide an independent proof that J is K-injective.
Nor does it identify Hom_K(J,J[r]) with Ext_A^r(N,N). The latter
comparison requires additional control of localization to the
derived category. The full hypothesis supplies the bounded
cohomology, not that control.

## 4. Source check for a possible replacement

Liran Shaul, with an appendix by Tsutomu Nakamura and Peder Thompson,
*Acyclic complexes of injectives and finitistic dimensions*,
[arXiv:2303.08756v2](https://arxiv.org/abs/2303.08756v2), was checked
against the current arXiv version. Local source:
references/items/arxiv/2303.08756v2/source/main.tex.

The theorem labelled `thm:exact-criteria`, lines 1141--1174, states
and proves that, for a two-sided noetherian ring with a dualizing
complex R, finiteness of the big projective finitistic dimension is
equivalent to R tensor_A - preserving quasi-isomorphisms between
bounded-below complexes of projectives. Lines 188--194 specify the
big, not little, finitistic dimension. This is a genuine additional
condition, not automatic termwise Nakayama exactness. The theorem
does not establish K-injectivity of the bounded-above J in (7).
The finite-module argument (5) uses the little finitistic dimension
and does not import the source's arbitrary-module hypothesis.

## Canonical implications

The all-degree identity (4) and finite-pd bounds (5) extend Claim 3.
The tensor-square finite-id branch now has a precise same-algebra
finitistic-dimension obstruction. The Nakayama comparison does not
force the unit cone to vanish: treating J as K-injective would
assume an equivalent-strength condition. The universal proof goal
remains open. No computation engine or new data files were involved.
