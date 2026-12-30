# Enough injectives: a finite-support obstruction and the larger perpendicular

Date: 2026-10-11T18:23:38+09:00
Agent: OpenAI coding agent
Status: proved/agent for the obstruction below; the then-open full-perpendicular question is settled in the subsequent note

## Subsequent full-perpendicular resolution

The [surjective-arrow obstruction](2026-10-11-185853-perpendicular-injectives-surjective-arrow-obstruction.md)
now proves that the full perpendicular E also does NOT have enough
injectives. It uses three projective-dimension-one test modules, not an
extension of this note's finite Ext-one support argument to all of E.
The original partial outcome and open boundaries below describe the
state at this note's checkpoint. No independent audit is claimed.

## Question and exact outcome

The owner asked whether E={}^perp{L_n:n>=0} has enough injectives. All
perpendiculars here use every positive Ext degree. Work over a
characteristic-zero field with finite left modules over the fixed algebra C
of [Claim 19's construction](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).

The answer obtained in this check is **partial and must not be overstated**:

- R=res{L_n:n>=0} does NOT have enough injectives. In fact C has no
  admissible embedding into any relative injective of R.
- This does not decide the owner's larger E={}^perp{L_n}. Equality E=R
  has not been proved or assumed.
- Any hypothetical injective embedding of C inside E must have cokernel
  outside R, with nonzero Ext^1 from every L_n. Its cokernel cannot even
  be annihilated by the added idempotent e.

This strengthens the earlier unresolved assessment of R into a negative
answer for that particular candidate. It does not resolve ENO-004 or restart
the owner's cleared exact goal. The construction itself is a dependency,
not independently audited in this run. No computation or data output is used.

## 1. Perpendicular and resolving categories

Put W=add{L_n:n>=0}, R=res W, and E={}^perp W. Thus

    W contained in R contained in E.

The inclusion W contained in R is strict because R contains C and eW=0.
Both R and E are resolving. With inherited exact structures their
projectives are exactly proj C, and C is a finite Ext-progenerator.
Each L_n is a relative injective in both categories. They therefore have
infinitely many indecomposable relative injectives and no finite relative
injective cogenerator, by the splitting/Krull--Schmidt argument already
recorded for R. These statements do not require enough injectives.

The distinction from Wakamatsu tilting remains essential. The proper
W-coresolution category X_W equals W: if 0->X->W^0->W^1 is exact,
then X is a kernel of a map within the wide subcategory W. Consequently
W itself cannot coresolve C. Extra relative injectives in E have not
been ruled out by this observation.

## 2. The low-degree calculation on syzygies

The input, with d_m=4(m+1), gives

    Hom_C(L_m,C) ~= (eC)^{d_m} as RIGHT C-modules,
    Ext_C^1(L_m,C)=0,
    Ext_C^2(L_m,C) ~= D L_m != 0,
    eL_n=0,
    Hom_C(L_m,L_n)=delta_(m,n) k.                         (1)

In particular, on the category of finite projectives P there is a natural
identification

    Hom_C(L_m,P) ~= Hom_C(L_m,C) tensor_C P
                    ~= (eP)^{d_m}.                     (2)

Fix a projective resolution

    ... -> P_2 -> P_1 -> P_0 -> L_n -> 0.

Applying e(-) yields an exact augmented complex with zero augmentation
target, since eL_n=0. Consequently the complex

    ... -> Hom_C(L_m,P_2) -> Hom_C(L_m,P_1)
        -> Hom_C(L_m,P_0) -> 0                          (3)

is exact. Notice that this is a covariant Hom functor applied to a
projective resolution in its second variable; its exactness here is a
special consequence of (2), not a general property of Hom.

The map Hom_C(L_m,P_0)->Hom_C(L_m,L_n) is zero. One can see this by
factoring its natural evaluation through
Hom_C(L_m,C) tensor_C L_n=(eL_n)^{d_m}=0. Alternatively, if m=n a
nonzero composition would split L_n off a projective, and if m!=n the
Hom target is zero.

The long exact sequence of
0->Omega L_n->P_0->L_n->0 now gives

    Ext_C^1(L_m,Omega L_n)=delta_(m,n) k.                 (4)

For r>=2, the sequence
0->Omega^r L_n->P_(r-1)->Omega^(r-1)L_n->0 gives

    Ext_C^1(L_m,Omega^r L_n)
      ~= coker[Hom_C(L_m,P_(r-1))
                   -> Hom_C(L_m,Omega^(r-1)L_n)],

since Ext_C^1(L_m,P_(r-1))=0. For r=2 the target equals
Hom_C(L_m,P_0), by the preceding zero augmentation. For r>=3 the target
is the kernel of Hom_C(L_m,P_(r-2))->Hom_C(L_m,P_(r-3)), because
Omega^(r-2)L_n embeds in P_(r-3). Exactness of (3) makes the cokernel
zero. Therefore

    Ext_C^1(L_m,Omega^r L_n)=0 for every r>=2.            (5)

Together with self-orthogonality and Ext_C^1(L_m,proj C)=0, this treats
all generators of R, not just the finite list used in a computation.

## 3. Finite Ext-one support throughout R

For a finite C-module X define

    s(X)={m>=0 : Ext_C^1(L_m,X)!=0}.

If 0->X_1->X->X_2->0 is exact, the long exact sequence gives
s(X) contained in s(X_1) union s(X_2). Finite sums and summands also
preserve finiteness of s(X).

The standard resolving-generation description is

    R=add Filt{C, Omega^r L_n : r>=0, n>=0},              (6)

where each filtration is finite. A proof is in
[the resolving-generation note](2026-10-08-230244-eno004-resolving-realization-and-finiteness.md#1-a-closure-lemma).
Equations (4)--(5) and self-orthogonality show that each generator in
(6) has finite Ext-one support. Hence

    s(X) is finite for every X in R.                    (7)

This is not a claim that the category of all finite-support objects is
itself resolving; kernel closure was not used or asserted for that category.

## 4. C cannot have an injective embedding in R

Suppose there were a conflation

    0 -> C -> I -> X -> 0,

with I relatively injective in R and X in R. Since L_m and Omega L_m
belong to R, relative injectivity and dimension shifting give

    Ext_C^1(L_m,I)=Ext_C^2(L_m,I)=0.

The connecting sequence therefore yields

    Ext_C^1(L_m,X) ~= Ext_C^2(L_m,C) ~= D L_m             (8)

for every m. These groups are nonzero for every m, contradicting (7).
Thus even the first required embedding of the regular module is impossible.
R does not have enough injectives.

This obstruction does not require a classification of all injectives in R.
In particular it does not incorrectly replace Inj(R) by W.

## 5. What this forces for the full perpendicular E

If I is relatively injective in E, the same dimension-shifting argument
still applies, because E is resolving and contains every L_m. Therefore
any conflation 0->C->I->X->0 inside E must satisfy exactly (8).

It follows that such a cokernel must lie outside R. To rule out enough
injectives in E by this method, it would suffice to prove that every
X in E has finite s(X). This stronger statement has NOT been proved.
Alternatively, a positive construction must provide an X in E satisfying
(8), along with the required extension whose middle term is relatively
injective. Existence of such an X alone would not prove enough injectives
for all of E.

There is a further proved restriction. An object X in E annihilated by e
cannot be such a cokernel. Write X=U as an inflated B-module, where
B=C/CeC is the original four-vertex algebra. Inflation gives

    Ext_B^1(M_m,U) ~= Ext_C^1(L_m,X),
    Ext_B^2(U,M_m) -> Ext_C^2(X,L_m) injective.           (9)

For clarity, this uses only the idempotent ideal CeC: for a B-module U,
Tor_1^C(B,U)=0 since CeC=(CeC)^2 and (CeC)U=0. The low-degree
change-of-rings sequence gives the Ext-one isomorphism and the Ext-two
injection. It does not assert that C->B is a homological epimorphism.

The seed calculation gives S_B(M_m)=M_m[3], where S_B=DB tensor_B^L -
is the Serre functor of the finite-global-dimension algebra B. Therefore

    D Ext_B^1(M_m,U) ~= Ext_B^2(U,M_m).

The latter is zero by (9) and X in E. Hence

    Ext_C^1(L_m,X)=0 for all m whenever X in E and eX=0. (10)

Thus a hypothetical cokernel in (8) must have a genuinely nonzero added-
vertex component, not merely be another inflated B-module.

## 6. Why the attempted shortcuts do not settle E

- Failure of a W-coresolution of C does not rule out an Inj(E)-coresolution.
  These are different subcategories unless an additional theorem identifies
  them.
- The formula Ext_C^2(L_m,C)=D L_m cannot be promoted to a Serre duality
  Ext_C^2(L_m,X)=D Hom_C(X,L_m) for all X in E. Taking X=L_m immediately
  disproves that proposed identity: its two sides are zero and k.
- Resolving generation yields (7) for R, not for the larger E. Membership
  in a left perpendicular does not supply a finite filtration of the form
  (6). No proof that E=R is available.
- The cotilting/perpendicular results in Enomoto, arXiv:1610.07589v3,
  source lines 893--965 and 1617--1642, require the cotilting/coresolution
  or enough-injectives hypotheses. They do not establish enough injectives
  from self-orthogonality of W alone.

The remaining concrete issue is finite Ext-one support for general objects
of E with nonzero e-component, or an explicit admissible embedding of C
into an additional relative injective. This run has not decided that issue.

## Canonical implications

Replace the earlier open enough-injectives assessment of R=res W by the
negative result (7)--(8). Keep Claim 19's infinite family and regular Ext
calculation at their existing constructing-agent evidence level. Record
E={}^perp W as a distinct, still unresolved enough-injectives question.
The owner's exact ENO-004 goal remains cleared, and no counterexample is
claimed from either category.
