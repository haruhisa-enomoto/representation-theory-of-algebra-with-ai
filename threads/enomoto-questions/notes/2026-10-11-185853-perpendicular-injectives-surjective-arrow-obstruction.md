# The full perpendicular does not have enough Ext-injectives

Date: 2026-10-11T18:58:53+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked

## Question and answer

Serves: the owner's continued investigation of enough Ext-injectives in
E={}^perp{L_n:n>=0}, with all positive Ext degrees, over the fixed algebra C.
All modules are finite left modules over a characteristic-zero field k.

**Theorem.** E does not have enough Ext-injectives. More precisely, none
of the four old-vertex projectives C f_j, nor C itself, admits an
admissible embedding into a relative injective of E.

The proof is different from the
[earlier finite-support obstruction for R=res{L_n}](2026-10-11-182338-enough-injectives-finite-support-obstruction.md).
It does not identify E with R and does not assert that Ext_C^1(L_n,X)
has finite n-support for every X in E. Instead it constructs three
projective-dimension-one test modules in E. Relative injectivity against
them forces surjectivity of the t-arrows, which bounds maps to the L_n.

This resolves the specific perpendicular question negatively, not ENO-004
in general. The owner's cleared exact campaign remains cleared. No new
computation, data output, or independent audit of the input is involved.

## 1. The ordinary-algebra input

Use the multiplication-table construction in
[the nonsplit-extension note, Section 2](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md#2-a-finite-ordinary-algebra-realizing-the-crossed-extension).
Write f_0,...,f_3 for the four old vertices and e for the added vertex.
The seed B has

    f_b B f_a = R_(b-a) for a<=b,

where R is the homogenized enveloping algebra of sl_2, with central
degree-one element t. Its PBW basis implies that multiplication by t
is injective from R_d to R_(d+1). Write

    t_j in f_(j+1) B f_j,   j=0,1,2,

for the three consecutive t-arrows. Consequently right multiplication
induces monomorphisms of LEFT B-projectives

    B f_(j+1) --(- t_j)--> B f_j.                       (1)

The ordinary algebra is

    C = [[B_alpha, DB], [B, k]],
    0 -> J -> B_alpha -> B -> 0,
    J = (DB tensor_k B)/i(B),   i(b)(x)=x b.

The two off-diagonal actions factor through B, and J^2=0. Choose the
vertex lifts from the relative normalized extension, and let tau_j be
any lift of t_j in f_(j+1) B_alpha f_j.

The module L_n is inflated from the B-module with the absolutely simple
sl_2-module V_n at all four vertices, identity t-arrows, and the sl_2
operators on the other arrows. Thus dim V_n=n+1, dim L_n=4(n+1), and
eL_n=0.

Only these ordinary-algebra and module facts are needed for the negative
enough-injectives theorem. In particular its proof does not use the
bar-spectral-sequence cancellation of positive self-Ext, the regular
Ext calculation, or seed Serre duality. The already recorded
self-orthogonality is used only for the additional statement about
left approximations in Section 5.

## 2. Three monomorphisms of C-projectives

First observe that J is projective as a RIGHT B-module. Indeed, under
DB tensor B=Hom_k(B,B), evaluation at 1 defines a right B-linear map

    ev_1: DB tensor B -> B,   F |-> F(1),
    ev_1 i = id_B.

Hence i(B) is a right-module direct summand of the free right B-module
DB tensor B, and its quotient J is right projective. This is a
right-module splitting, NOT an algebra or bimodule splitting of B_alpha.

For any projective right B-module N, (1) implies that right multiplication
by t_j is injective from N f_(j+1) to N f_j: this holds for N=B, hence
for finite sums and direct summands of B. In particular it holds for J.

Consider right multiplication by tau_j on the exact rows

    0 -> J f_a -> B_alpha f_a -> B f_a -> 0,

for a=j+1 and a=j. On the submodule J and quotient B it is respectively
right multiplication by t_j, since J^2=0. Both maps are injective, so
the middle map is injective as well. On the lower-left row of C,
right multiplication by tau_j is the injective map (1), because this
row's right B_alpha-action factors through B. Thus

    0 -> C f_(j+1) --mu_j--> C f_j -> Z_j -> 0,
    mu_j(c f_(j+1)) = c tau_j,                          (2)

is exact for j=0,1,2. In particular pd_C Z_j<=1. In fact tau_j lies
in rad C, so (2) is a nontrivial minimal projective resolution and
pd_C Z_j=1.

Applying Hom_C(-,X) to (2) gives, naturally for every finite X,

    Ext_C^1(Z_j,X)
      = coker[tau_j: f_j X -> f_(j+1) X],
    Ext_C^a(Z_j,X)=0 for a>=2.                          (3)

On L_n each tau_j acts as the identity on V_n. Therefore

    Hom_C(Z_j,L_n)=0,
    Ext_C^a(Z_j,L_n)=0 for every a>0 and every n.        (4)

All three Z_j belong to E.

## 3. Relative injectives have surjective t-arrows

E is extension-closed. Hence its inherited Ext-one groups agree with
ambient Ext-one between its objects. If I is relatively injective in E,
(3)--(4) imply

    tau_j: f_j I -> f_(j+1) I is surjective
    for j=0,1,2.                                       (5)

This uses only three finite modules, not a classification of Inj(E).

Here is the consequence of (5) that replaces the earlier Ext-support
argument. Let X be any finite C-module satisfying (5), and let
h:X->L_n be a nonzero map. Put W_j=im(f_j h), viewed as a subspace of
V_n using the specified coordinates of L_n. Commutativity with tau_j
and its surjectivity on X give

    W_(j+1) = W_j.

Thus the image of h has one common subspace W at all four old vertices.
Its stability under the remaining arrows says that W is an sl_2-submodule
of V_n. Since V_n is simple and h is nonzero, W=V_n. The added-vertex
component of L_n is zero, so h is an epimorphism of C-modules.

We have proved

    Hom_C(X,L_n)!=0 and (5)  ==>  X ->> L_n
                                     ==> 4(n+1)<=dim_k X.       (6)

In particular, for each relative injective I of E,

    Hom_C(I,L_n)=0 whenever 4(n+1)>dim_k I.              (7)

The finite support here is Hom FROM a relative injective TO the family.
It is not the unproved finite-support assertion for Ext^1(L_n,X) on all E.

## 4. No admissible injective embedding of the regular module

Suppose that there were a conflation in E

    0 -> C -> I -> X -> 0

with I relatively injective. Since X belongs to E, Ext_C^1(X,L_n)=0.
Applying Hom_C(-,L_n) therefore gives a surjection

    Hom_C(I,L_n) ->> Hom_C(C,L_n) ~= L_n                (8)

for EVERY n. The right side is always nonzero. This contradicts (7)
for any n with 4(n+1)>dim I.

The same proof applies to C f_j for j=0,1,2,3, since
Hom_C(C f_j,L_n)=f_j L_n has dimension n+1 for every n.
All these projectives belong to E. None has the required first injective
embedding, so E does not have enough injectives. QED.

An ordinary monomorphism into a relative injective whose cokernel lies
outside E is not excluded by this proof. The admissibility condition in
(8) is essential.

## 5. Additional consequences and the remaining boundary

Using the inherited all-degree self-orthogonality, every L_n is an
injective object of E. Thus C has no left Inj(E)-approximation either:
if C->I were one, every C->L_n would factor through I, again contradicting
(7). More generally, (2)--(8) rule out enough injectives for any full additive
extension-closed subcategory F contained in E and containing C,Z_0,Z_1,Z_2;
relative injectivity in F already supplies the three tests (5).

The earlier results remain distinct and useful:

- R=res{L_n} lacks enough injectives by finite Ext-one support.
- The full perpendicular E lacks enough injectives by (2)--(8).
- Both still have C as finite Ext-progenerator and infinitely many
  indecomposable relative injectives, using the inherited self-orthogonality.
- Neither category is an ENO-004 counterexample, since both fail its
  enough-injectives hypothesis.

Whether every X in E has finite support {n:Ext_C^1(L_n,X)!=0}, and a
classification of Inj(E), are not established here. Neither is needed to
answer the owner's question. No broader construction campaign is begun.

## Canonical implications

Strengthen Claim 25 and the current answer record: enough injectives for
the full perpendicular is now ruled out at proved/agent level, not open.
Keep the general ENO-004 question unresolved and the exact goal cleared.
Add explicit subsequent-update notices to the earlier notes rather than
silently rewriting their original partial conclusions.
