# Coinduction and the next canonical localization

Date: 2026-09-10T09:03:05+09:00
Agent: /root/fresh_gsc_route and /root; independently audited by /root/fresh_nakayama_route
Status: proved/agent; /root checked the formulas and /root/fresh_nakayama_route
independently audited the full text in sections 1–5. Scratch only.

This is a bounded continuation of canonical GSC109. It neither proves that
the ordinary unit is a ring epimorphism nor removes its kernel or cokernel.
The example of a non-DA localization considered separately is not used.

## 1. Canonical setup

Let A be finite-dimensional over an arbitrary field, with

    id(_A A)=pd(DA_A)=2,   T=DA,
    U=RHom_right-A(T,A),  F=−⊗_A^L T,
    G=RHom_right-A(T,−),
    K=FU → A → R → K[1].

The actual canonical localization has GF=Id, GR=0, and R is its unital
dg localization bimodule. In particular localization of a right complex Y
is Y⊗_A^L R, with triangle FGY→Y→Y⊗_A^L R. Put

    V=H²U, Q=H¹R, S=H⁰R, α:A→S,
    I=ker α, C=coker α,
    E=V*=Hom_right-A(V,A)=D(Q_A).

Stars denote ordinary regular duals, not vector-space duals. The two
outside actions on V come from the target and source of Ext, respectively.
Use the already audited natural identifications

    V**=S⊗_A V,   e_V(v)=1⊗v,
    Tor₁^A(S,V)=0,   Q=V⊗_A T.

Here V** has its natural left S–right A structure. The module E is left
semi-Gorenstein-projective because it is an ordinary right dual, hence a
second left syzygy, and id(_A A)=2.

## 2. The ordinary coinduction and its exact complement

There are natural identifications

    E** = D(V**⊗_A T)
         = D(S⊗_A Q)
         = Hom_right-A(S,E).                         (1)

The first is ordinary tensor-dual adjunction, applied to the right module
V**=E*. The last is the same adjunction for finite vector-space duality.
Under (1), natural evaluation is

    e_E(e)(s)=e s.                                  (2)

To check the map, an element of E** evaluates a map E→A. Transposing that
evaluation through D(S⊗Q) gives the functional s⊗q↦e(sq), exactly the
right S action on E=DQ. Equivalently this is the dual of the actual
multiplication μ:S⊗_A Q→Q. Thus (1) identifies the natural evaluation,
not merely two isomorphic modules.

Evaluation at 1 is an A-bimodule retraction of (2). Its kernel is precisely

    Hom_right-A(C,E)=D(C⊗_A Q).                     (3)

Indeed a right A-linear map S→E vanishes at 1 if and only if it vanishes
on α(A). Alternatively tensor the right-exact sequence A→S→C→0 with Q.
The first resulting map is q↦1⊗q, and multiplication μ retracts it. Hence

    0→Q --(1⊗−)→S⊗_A Q→C⊗_A Q→0

is split as A-bimodules, with ker μ naturally isomorphic to C⊗Q. Therefore

    E** ≅ E ⊕ D(C⊗_A Q)                           (4)

as A-bimodules. Although (1) has a right S action and e_E is right
S-linear, evaluation at 1 is asserted to be right A-linear only. No
S-linear splitting of the complement is assumed.

The complement in (4) is left semi-Gorenstein-projective, since E** is
an ordinary right dual and hence a second left syzygy. It is torsionless;
if nonzero it has a nonzero map to A. Consequently it is not itself a
Strong Nakayama witness.

## 3. The first right Ext group embeds in the unit cokernel

Write J=H¹U and L=τ≤1U. Right regular duality applied to
L→U→V[−2] gives

    RHom_right(V,A)[2] → DK → RHom_right(L,A).

The last term is supported in degrees at least −1 and its degree −1
cohomology is Hom_right(J,A). The degree −1 segment therefore gives
the natural exact sequence of bimodules

    0→Ext¹_right(V,A)→DC→Hom_right(J,A)
      →Ext²_right(V,A)→D H⁰K.                     (5)

Here H¹K=C by the actual counit triangle. Boundedness of L above by 1
is sufficient for the stated lower bound on its derived dual; no finite
right injective dimension of A is used. This also follows from the
bounded cohomology hyper-Ext spectral sequence: its term
Ext¹_right(H²U,A) has no possible incident differential.

In particular, if α is surjective, then

    Ext¹_right(V,A)=0.                             (6)

This is additional to the left reflexivity of E already proved in
GSC109. It does not concentrate U in degree two.

## 4. The next actual localization of Q

In the finite-column spectral sequence for GR=0, the terms
Ext¹_right(T,Q) and Ext²_right(T,Q) in the highest row H¹R have no
possible incident differential: there are only columns 0,1,2 and no
cohomology of R above degree 1. Consequently

    GQ=Hom_right(T,Q)=V**[0].                      (7)

The final identification is the natural edge of GSC109. The actual
counit FGQ→Q induces in degree zero the multiplication map

    V**⊗_A T=(S⊗_A V)⊗_A T=S⊗_A Q --μ→ Q.        (8)

For example s⊗v in Hom_right(T,Q) is the map t↦s(v⊗t), so evaluating
it at t gives exactly (8). This verifies compatibility with the actual
counit. Since μ is surjective, its localization triangle gives

    Q⊗_A^L R ≤ −1,
    H^(−1)(Q⊗_A^L R)=ker μ=C⊗_A Q.               (9)

Thus the ordinary coinduction complement is also the highest possible
cohomology of the next canonical localization.

Assume now that α is surjective, and write Z=IV. GSC109 gives the exact
sequence

    0→Z→V --e_V→V**→0.

Every map V→A vanishes on ker e_V, by the definition of evaluation.
Dualizing this sequence, and using (6), therefore gives

    Ext¹_right(V**,A)=Hom_right(Z,A).              (10)

In detail V***→V* is an isomorphism (its composite with e_E is the
identity and e_V is onto), and the restriction V*→Z* is zero. The
following connecting map Z*→Ext¹(V**,A) is then an isomorphism because
Ext¹(V,A)=0. One must not infer Z*=0 from the fact that maps V→A kill Z:
maps Z→A need not extend to V.

Now μ is an isomorphism, so the same actual localization triangle gives

    Q⊗_A^L R ≤ −2,
    H^(−2)(Q⊗_A^L R)
       = Tor₁^A(V**,DA)
       = D Hom_right-A(IV,A).                     (11)

The last equality is finite-dimensional tensor–Ext duality and (10).
All these statements retain the outside A-actions; the tensor factors
in (11) are respectively a right A module and the canonical left DA.
This identifies a further obstruction, not its vanishing.

## 5. Idempotents in the actual unit kernel

For an idempotent e∈A,

    e∈I  if and only if  id((eA)_A)<infinity,

and in this case that finite injective dimension is at most two. Indeed
α(e)=0 means that the direct summand eA of the regular right object
vanishes under the actual localization. The compact kernel is

    Loc(T)∩per(A)=thick(T)=Kᵇ(inj A),

since T=DA is compact and generates the finite injectives. Thus eA is
represented by a bounded injective complex exactly when e∈I. Conversely
a finite right injective resolution puts eA in this kernel.

Finally D(eA) has finite left projective dimension; every finite left
module of finite projective dimension d has nonzero Ext^d(-,A), as seen
from its last nonzero term in a minimal projective resolution. Since
id(_A A)=2, this forces d≤2.

This characterization alone does not give a corner reduction of GSC.
No assertion about the self-injective dimension of the complementary
corner, or about stratifyingness of an ideal generated by e, is made.

## 6. Remaining gap

The ordinary surjective-unit branch now has a reflexive left module
E=V*, a vanishing Ext¹_right(V,A), and the next obstruction (11).
Neither I⊂rad A nor minimality of a hypothetical GSC counterexample has
been shown to imply IV=0 or Hom_right(IV,A)=0. No new vanishing follows
by iterating ordinary biduals without a separate bound or splitting
theorem; the prior finite-approximation obstruction still applies.

## Canonical implications

[GSC109](../CLAIMS.md) now includes the natural coinduction complement,
the first-Ext injection, and the actual localization of Q. These refine
the finite defects in the
[ordinary bidual theorem](2026-09-10-084326-the-general-unit-is-ordinary-bidual-scalar-extension.md).
In the surjective-unit branch the next obstruction is
Hom_right-A(IV,A), whose vanishing has not been proved. Even vanishing
of that group alone would not establish disappearance of the deeper
localization cohomology. No complete Gorenstein-symmetry or other
classical resolution is asserted; the goal and resolution counts remain
unchanged.

The independent audit is stored at
`.research-scratch/homological-implications/2026-09-10-negative-return/nakayama/coinduction-and-localization-refinement-independent-audit.md`.
No computation data files were produced.
