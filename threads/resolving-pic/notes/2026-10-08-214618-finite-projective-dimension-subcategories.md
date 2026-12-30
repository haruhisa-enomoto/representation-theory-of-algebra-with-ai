# Finite projective dimension, approximation finiteness and dimension symmetry

Date: 2026-10-08T21:46:18+09:00
Agent: /root

The owner requested further natural directions and hidden implications around
the counting and dimension-symmetry questions. This note identifies several
equivalent formulations of the dimension-symmetry question, not additional
independent conjectures. The deductions have status proved/agent, without
independent audit or owner check. No novelty claim is made. The termination
argument is already in Enomoto's 2023 paper; classical tilting approximation
theory supplies another essential input.

## Setting and statement

Fix a field k. Let E be a nonzero skeletally small, Hom-finite,
idempotent-complete k-linear exact category with exact projective generator
P and injective cogenerator I. Unless explicitly stated, dualizingness is
not needed. Suppose d=pd_E I is finite. Put

```text
E_fin = {X in E : pd_E X is finite},
findim(E) = sup {pd_E X : X in E_fin},
E_injfin = {X in E : id_E X is finite}.
```

All these subcategories carry the inherited exact structure. A resolving
closure inside E contains add P and is closed under direct summands,
extensions and kernels of deflations between its objects. Write res_E I
for the smallest such subcategory containing I.

**Theorem.** Under these assumptions, the following are equivalent:

1. id_E P is finite.
2. findim(E) is finite.
3. E_fin is a dualizing k-variety.
4. E_fin has weak kernels.
5. The resolving Morita image of E_fin in mod A, for
   A=End_E(P)^op, is contravariantly finite.
6. E_fin=res_E I.
7. E_fin is generated as a resolving subcategory of E by a single object.
8. E_fin=E_injfin.

In (5), contravariantly finite can be replaced by functorially finite.
If E itself is dualizing, (5) is also equivalent to E_fin being
contravariantly finite, or functorially finite, inside E.

When these conditions hold,

```text
pd_E I = id_E P = findim(E) = gl.dim(E_fin) = d.
```

Moreover E_fin consists exactly of the objects admitting finite
add I-coresolutions in E. It has the same projective and injective
objects as E, so |P|=|I| holds by classical tilting theory without assuming
the counting conjecture.

## The finite-projective-dimension part retains both exact generators

The exact Morita embedding identifies E with a resolving subcategory
C of mod A. Projective dimensions are preserved, including infinite
dimensions: projective resolutions in mod A stay in C, and projectivity
inside C agrees with ambient projectivity. Thus E_fin corresponds to
C intersect P^{<infinity}(A), a resolving subcategory containing A.
The projective generator is still P, and its intrinsic projective
dimensions agree with those in E.

For X in E_fin take a conflation

```text
0 -> X -> I_X -> X' -> 0,
```

with I_X in add I and X' in E. Since X and I_X have finite projective
dimension, so does X'. Therefore I remains an injective cogenerator of
E_fin. Conversely every injective of E_fin is a summand of an I_X by
splitting this conflation. In particular passing to E_fin loses neither
the finite injective cogenerator nor the exact projective generator.

## Finitistic dimension and termination

Take any I-coresolution of P, expressed by conflations

```text
0 -> K_j -> I_j -> K_(j+1) -> 0,   K_0=P, I_j in add I.       (1)
```

All K_j have finite projective dimension. If findim(E)=N is finite,
dimension shifting in the second variable gives

```text
Ext^1_E(K_(N+1),K_N) = Ext^(N+1)_E(K_(N+1),P) = 0.
```

Thus the conflation at j=N splits, K_N is injective, and id_E P≤N.
This is exactly the termination mechanism in Enomoto's lemma `lem:GSC`;
finite representation type there is used to ensure finiteness of findim(E).
It proves (2) implies (1).

For the converse we use top-Ext detection. If X has finite projective
dimension n>0, then Ext^n_E(X,P) is nonzero. Under exact Morita this is
the familiar statement for finite modules over an Artin algebra. One
elementary proof takes a minimal projective resolution of length n. If
Ext^n(X,A) vanished, then Ext^n(X,Q_n) would vanish for its last nonzero
projective Q_n. The identity of Q_n would extend over Q_(n-1), splitting
the last differential and contradicting minimality. Thus finite id_E P=m
bounds the finite projective dimensions by m. The case n=0 causes no
difficulty. Hence (1) implies (2).

For equality of the dimensions, top-Ext detection on I gives d≤m
(trivially if d=0). Apply the same argument to E^op, whose projective
generator is I, to obtain m≤d. Since I lies in E_fin, the finitistic
dimension equals d. The equality with gl.dim(E_fin) follows from
preservation of projective dimensions noted above.

## Finite coresolutions and resolving generation

Assume (1). A finite projective resolution of X, whose terms have
injective dimension at most m=id_E P, shows that id_E X≤m. This follows
inductively from the Ext sequence of each conflation, beginning at the
last projective syzygy. Consequently every X in E_fin has a finite
I-coresolution. Conversely a finite I-coresolution gives finite pd of X
by working backwards from its final term. Its intermediate kernels lie
in E, and successive applications of the same argument bound pd_E X
by d. We have proved

```text
E_fin = {objects with finite add I-coresolutions} = E_injfin.
```

Every such finite coresolution constructs its initial object by kernels
of deflations between objects already constructed from add I. Therefore
E_fin is contained in res_E I. The reverse inclusion follows because
E_fin is resolving and contains I. This proves (1) implies (6) and (8).

Condition (6) implies (7). If E_fin=res_E G for a finite-pd object G,
every object of this resolving closure has projective dimension at most
pd_E G: bounded projective dimension is preserved by extensions, summands
and kernels of epimorphisms between bounded-pd objects. Thus (7) implies
(2). Finally, (8) implies (1) because P belongs to E_fin.

## Weak kernels and approximations

E_fin has P and enough injectives, as proved above. The established
intrinsic criterion, resolving-pic:8, gives (3) iff (4) iff (5), including
functorial finiteness in (5).

If (3) holds, the intrinsic extension-generation theorem gives an object
G in E_fin and a uniform bound on the length of admissible filtrations
with factors in add G, up to direct summands. Projective dimension is
bounded by pd_E G on all those objects. Hence (3) implies (2).

For (1) implies (5), let T be the Morita image of I. Finite pd_E I,
self-orthogonality, and the finite I-coresolution of P make T a classical
tilting A-module. By the previous section the image of E_fin is exactly
the category of finite add T-coresolutions in mod A. For the converse
in this identification, kernels of such a finite coresolution lie in C
by resolvingness, working backwards from its last term. The dual of
Auslander–Reiten's tilting correspondence says that this category is
contravariantly finite in mod A. This proves (5).

If E is dualizing, C is contravariantly finite in mod A. Right
approximations by E_fin inside C compose with right C-approximations
to give right approximations in mod A. Conversely ambient right
approximations restrict to C. This proves the final internal version.
Ambient functorial finiteness also restricts, so the internal
contravariant and functorial versions are equivalent here.

## What a counterexample must contain

Suppose id_E P is infinite while d=pd_E I is finite. For every n≥1
the conflation in (1) at j=n-1 is nonsplit: splitting it would make
K_(n-1) injective and give a finite coresolution of P. Consequently

```text
0 != Ext^1_E(K_n,K_(n-1)) = Ext^n_E(K_n,P).
```

Together with the projective-dimension inequalities in (1), this gives

```text
n ≤ pd_E K_n ≤ n + max(d-1,0),   n≥1.                         (2)
```

Indeed pd K_1≤max(d,1) and induction gives the upper bound. The lower
bound follows from the nonzero Ext group. These bounds hold for every
chosen I-coresolution; minimality is unnecessary. In fact the dimensions
eventually grow by exactly one per step: once n>d, pd K_n>d and the
long Ext sequence gives pd K_(n+1)=pd K_n+1.

Thus failure cannot be localized to one object of anomalous dimension.
E_fin would contain an explicit sequence of finite-pd objects of
unbounded dimensions. It would still have P and I, but would fail weak
kernels, dualizingness, and finite resolving generation. If E is
dualizing, it would fail contravariant finiteness inside E as well.

## Equivalent conjectures and relation to counting

Restrict now to dualizing E. The following are natural equivalent
formulations of the universal dimension-symmetry conjecture:

- If pd_E I is finite, then findim(E) is finite.
- If pd_E I is finite, then E_fin has weak kernels.
- Under that hypothesis, E_fin is functorially finite inside E.
- Under that hypothesis, E_fin=res_E I.
- Under that hypothesis, finite projective dimension and finite
  injective dimension define the same objects of E.

Each single forward formulation recovers full symmetry by applying it
also to E^op. These are one conjecture, not five separate nodes.
The finite-pd assumption on I is indispensable to the argument, and
dualizingness of E alone is not a claim that findim(E) is finite.

In module language, for a complete hereditary cotorsion pair (C,V) with
core add T and pd_A T finite, dimension symmetry is equivalent to

```text
C intersect P^{<infinity}(A) = res_A T,
```

and equivalent to approximation finiteness of the left side. If T is
tilting, this subcategory is independent of the chosen complete pair
with core add T: it is always the finite add T-coresolution category.
No uniqueness of the complete pair itself is asserted. For example,
over a nonsemisimple self-injective algebra, (proj A,mod A) and
(mod A,proj A) are distinct complete hereditary pairs with the same core.

For E=mod A with pd_A DA finite, these equivalences reduce to ordinary
Gorenstein symmetry for that side, including

```text
id_A A finite  iff  findim(A) finite
              iff  P^{<infinity}(A) contravariantly finite
              iff  P^{<infinity}(A)=res_A DA.
```

The displayed equivalence is under pd_A DA finite; without that
assumption finite finitistic dimension need not supply approximations.

Counting would still only say |P|=|I|. Since E_fin retains exactly these
two classes even when it is not dualizing, the new theorem identifies a
specific missing step for a counting-to-dimension argument: numerical
balance must somehow force weak kernels or finite resolving generation
of E_fin. That step remains open. Under counting the previous completion
bridge already settles d≤1, so a counterexample compatible with counting
would require d≥2 and exhibit (2).

## Literature and provenance

1. Haruhisa Enomoto, *Maximal self-orthogonal modules and a new generalization
   of tilting modules*, arXiv:2301.13498v2,
   https://arxiv.org/abs/2301.13498v2. Local TeX
   `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
   lines 860–889, lemma `lem:GSC` and its proof. This gives the
   finitistic-bound termination mechanism under representation-finiteness;
   the proof explicitly uses only the resulting finite finitistic bound.
   The exact WTC/dimension-symmetry connection appears later in the same
   source and is already credited in the thread.
2. Maurice Auslander and Idun Reiten, *Applications of contravariantly
   finite subcategories*, Advances in Mathematics 86 (1991), 111–152,
   Theorem 5.5(b), dualized. The needed tilting-to-approximation direction
   is stated explicitly by Birge Huisgen-Zimmermann and Manuel Saorín,
   *Dualities for modules of finite projective dimension*, Theorem 3,
   PDF p. 6, https://web.math.ucsb.edu/~birge/dualitiesfinitepdim.pdf.
   Its preceding sentence identifies the Auslander–Reiten source.
   The page was visually checked; local PDF
   `references/inbox/huisgen-zimmermann-saorin-dualities-finite-pdim.pdf`,
   rendered through the repository helper to
   `references/derived/pages/huisgen-zimmermann-saorin-dualities-finite-pdim_p6.png`.
   The surrounding setting is resolving subcategories; the printed
   Theorem 3 omits that adjective in its abbreviated statement. Only
   its explicit tilting-to-finite-coresolution direction is used here.
3. Hongxing Chen and Jiangsheng Hu, *Resolving dualities and applications
   to homological invariants*, arXiv:2209.11627v1,
   https://arxiv.org/abs/2209.11627v1. Local TeX
   `references/items/arxiv/2209.11627v1/source/arxiv-source.tex`,
   lines 389–415, recalls Miyashita duality and the finite-coresolution
   description of tilting perpendiculars. This supplies related context;
   the proof above instead derives its finite-coresolution identification
   directly inside E.
4. The earlier repository note
   [finite-support coresolutions](../../homological-implications/notes/2026-09-17-143300-finite-support-coresolutions-and-finitistic-dimension.md)
   records the general local finitistic-dimension termination mechanism
   and unbounded cosyzygy obstruction. The present contribution to this
   thread is the exact-category equivalence with preservation of weak
   kernels, approximations and resolving generation, together with its
   placement in the good-Wakamatsu conjecture map.

## Canonical implications

Add the equivalence theorem and obstruction to the resolving-pic catalog,
and include these as alternative formulations of dimension symmetry in
the framework. Neither central conjecture is resolved, and the implication
from full counting to full dimension symmetry is still unproved.
