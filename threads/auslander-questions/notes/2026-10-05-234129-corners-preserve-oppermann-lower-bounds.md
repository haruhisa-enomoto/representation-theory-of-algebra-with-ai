# Corners preserve Oppermann lower bounds

Date: 2026-10-05T23:41:29+09:00
Agent: /root

The owner selected AUS-010 for attack: does repdim(eAe)≤repdim(A)?
The arguments below give positive cases and restrict a possible
counterexample. They do not settle the general question. The new arguments
have status **proved/agent**, without independent audit or owner checking;
no novelty or priority claim is made. The literature inputs have the exact
scope and locators given below.

## Conventions and result

Let A be a finite-dimensional k-algebra, e a nonzero idempotent, and B=eAe.
All modules are finite left modules unless a parameter algebra is specified.
Write D=Hom_k(-,k) and add M for summands of finite sums of M. The proofs
work over any field; in particular they respect the owner's algebraically
closed field scope. Semisimple algebras are treated separately, so the
choice between the usual semisimple representation-dimension conventions
does not affect the conclusions.

The two main assertions are:

1. Every positive-degree lower-bound witness in Oppermann's Theorem 1(b)
   for B gives the same representation-dimension lower bound for A.
   Consequently, for nonsemisimple B,

   `repdim(A) ≥ Odim(B)+2`.

   Here Odim is the polynomial-lattice Oppermann dimension. Thus the corner
   inequality holds whenever repdim(B)=Odim(B)+2. More generally it holds
   whenever a sharp lower bound for B is supplied by that complex criterion.
2. If A has only finitely many indecomposable torsionless modules, then B
   has the same finiteness property and repdim(B)≤repdim(A).

In particular, a counterexample to AUS-010 must have
`repdim(B)>Odim(B)+2`, and A cannot be torsionless-finite. These are necessary
conditions, not a construction of such a counterexample.

## 1. The lattice argument

Let R be a finitely generated commutative k-domain. A B⊗R-lattice is a
finite B⊗R-module L that is projective over R. Assume d≥1 and that the
maximal ideals p for which L⊗_R- induces a nonzero map on some
Ext_R^d(U,V), with U,V finite-length R_p-modules, are dense in MaxSpec R.
This is precisely the hypothesis of Oppermann's Corollary 4.9.

Form N=Ae⊗_B L. It is finite over R. Generic freeness gives f≠0 in R such
that N_f is projective (indeed free) over R_f. There is a natural
identification eN_f=L_f. The functor N_f⊗_{R_f}- is exact, and applying
the exact functor e(-) to its image gives L_f⊗_{R_f}-.

For a witness p with f∉p, view U,V as R_f-modules. Their Ext groups over
R_f and R agree. If the image of a witness extension under N_f⊗- were
zero in Ext_A^d, applying e(-) would make its nonzero image under L⊗-
zero in Ext_B^d, a contradiction. Thus the witness set for N_f contains
the intersection of the original dense set with D(f), which is dense
in MaxSpec R_f.

The ring R_f is again a finitely generated commutative k-domain. It need
not be a polynomial ring, but Oppermann's Corollary 4.9 explicitly allows
this more general parameter ring. Applying it gives repdim(A)≥d+2.

In particular, every positive-dimensional polynomial Oppermann lattice
for B supplies this bound. Taking the supremum yields the asserted
inequality with Odim(B) when Odim(B)>0. If Odim(B)=0 and B is
nonsemisimple, A is also nonsemisimple and repdim(A)≥2, giving the same
conclusion. This proof does **not** assert Odim(A)≥Odim(B): the lifted
lattice is constructed over a localization, and no polynomial extension
of it has been supplied.

## 2. The complex argument

This version also covers the standard examples whose cited lower bounds
are presented using complexes rather than ordinary Oppermann lattices.
Keep R as above and put A_R=A⊗_k R, B_R=B⊗_k R. The exact restriction
F=e(-) has right adjoint

`H_R=Hom_{B_R}(eA_R,-)`.

The counit F H_R→Id is an isomorphism. Although H_R need not carry every
R-projective module to an R-projective module, it does so on the relative
injectives in the lattice category, as follows.

Let J be such a relative injective and P its underlying R-module. The
B_R-map

`J → Hom_R(B_R,P),  j ↦ (b ↦ bj)`

is split as an R-map by evaluation at 1. Its cokernel is R-projective,
so this is an admissible monomorphism of lattices. Relative injectivity
splits it as a B_R-map. Consequently J is a direct summand of
DB⊗_k P. There are natural identifications

`H_R(DB⊗_k P) ≅ D(eA)⊗_k P`.

The right A-module eA is projective, so D(eA) is injective as an
A-module. Thus H_R(J) is R-projective. It is relatively injective in
the A_R-lattice category: Hom_{A_R}(-,H_R J) identifies with
Hom_{B_R}(e(-),J), and restriction preserves admissible exact sequences.

For every finite-length R-module W, the natural base-change map

`H_R(J)⊗_R W → Hom_B(eA,J⊗_R W)`

is an isomorphism. This follows first for DB⊗P from the displayed formula
and then for its direct summands. Both J⊗W and H_R(J)⊗W are injective
over B and A respectively, by the same direct-summand description.

Now take a bounded complex G of relative injective B_R-lattices satisfying
Oppermann's Theorem 1(b) in degree d≥1. Apply H_R termwise to obtain a
bounded complex H_R G of relative injective A_R-lattices. On the bounded
injective complexes G⊗W, derived coinduction is ordinary termwise
coinduction, and the base-change isomorphisms above identify it with
(H_R G)⊗W. Hence maps induced by extensions over R correspond under this
operation.

Recall the condition in Oppermann's Definition 4.2: a chain map u:C→D
is locally null-homotopic when, separately in each degree i, its component
is a sum `u^i=d_D^{i-1}s_i+t_i d_C^i`. Any such componentwise factorization
after coinduction would restrict under e(-) to a factorization before
coinduction, since eH_R G=G. Thus a map which is not locally null-homotopic
remains so after coinduction. The dense witness set for G is therefore a
subset of the witness set for H_R G, with the same parameter ring R.
Theorem 1(b) applied to A now gives repdim(A)≥d+2.

No exactness of coinduction on arbitrary modules was used. Its action on
injective complexes and the explicit base-change check are essential.

### Sharp examples excluded from a counterexample search

The following B cannot be corners of algebras of smaller representation
dimension, over any field:

| Corner B | repdim(B) | Checked source for the sharp value and witness |
| --- | --- | --- |
| Exterior algebra on n≥2 generators | n+1 | Oppermann Examples 6.1 and A.6 |
| k[x₁,…,x_n]/(x₁,…,x_n)^l, n≥l≥2 | l+1 | Examples 6.2 and A.9 |
| l-level, n-arrow commutativity algebra, n≥l≥2 | l+1 | Examples 7.3 and A.8; Section 7 transports the complex witness |
| Tensor product of r≥1 representation-infinite bipartite path algebras | r+2 | Ringel Sections 6–7 and Theorem 9.1; ordinary Oppermann lattices |

The commutativity algebra in the table has vertices 1,…,l, n parallel
arrows x₁,…,x_n at each successive level, and relations making successive
products x_i x_j and x_j x_i equal. In particular this covers the
three-level, three-arrow algebra of representation dimension four.

## 3. Torsionless-finiteness descends

A module is torsionless if it embeds in a finite direct sum of projective
modules, equivalently in a finite sum of the regular module. Suppose
every torsionless A-module lies in add T for a fixed finite module T.

Given a torsionless B-module X, choose an embedding X⊂B^m. Identify B^m
with e(Ae)^m and regard X as a subspace of the A-module (Ae)^m. Set
U=AX. This is a submodule of the projective A-module (Ae)^m, hence lies
in add T. Since X=eX and X is B-stable,

`eU=eAX=eAeX=BX=X`.

It follows that X belongs to add(eT). Hence there are only finitely many
indecomposable torsionless B-modules. Ringel's Corollary 4.2 gives
repdim(B)≤3.

If A is representation-infinite, repdim(A)≥3, proving the desired
inequality. If A is representation-finite, let V be an additive generator
of mod A. Every B-module Y is e(Ae⊗_B Y), and therefore lies in add(eV).
Thus B is representation-finite too. If A is nonsemisimple this gives
repdim(B)≤2=repdim(A); if A is semisimple, so is B. This finishes all cases.

## 4. What the upper-bound route would need

Let M be a generator-cogenerator of A with gldim End_A M=d≥2. Then
N=eM is a generator-cogenerator of B: eA contains B and eDA contains DB
as direct summands. Restricting an M-resolution of a lift of any B-module
gives an exact add N-resolution of length at most d−2. The dual procedure
also gives exact add N-coresolutions. Neither operation establishes the
Hom-exactness required to bound gldim End_B N.

One sufficient condition is

`Hom_B(eA,eM) ∈ add M`.

Indeed C'=H(add N) is then a full subcategory of C=add M, equivalent
to add N. Its inclusion has left adjoint HF, because F is left adjoint
to H and FH=Id. Xi's Theorem 3.3 bounds the global dimension of the
corresponding covariant functor category by that for C. Left and right
global dimensions of finite-dimensional algebras agree, so
gldim End_B N≤gldim End_A M. If M is optimal, this proves the corner
inequality. The analogous criterion with Ae⊗_B eM follows from the left
adjoint and Xi's Theorem 3.1.

The closure condition itself can be forced by replacing M with
M⊕HF(M), since (HF)^2≅HF. What is missing is a bound on the global
dimension of this enlarged generator's endomorphism algebra. Finite
closure under the adjunction alone does not supply such a bound.

### Short resolutions and coresolutions are insufficient

This gap has a small exact witness over every field. Let

`B=k[x]/(x³), S=B/(x), X=B/(x²), N=B⊕S`.

Every B-module is a direct sum of B,S,X. The sequences

`0→S→B→X→0` and `0→X→B→S→0`

give add N-resolutions and add N-coresolutions of length at most one
for every B-module. Yet gldim End_B N is infinite.

To see this, the map f:B⊕S→X given by f(b,s)=b mod x²+sx is a right
add N-approximation: its first summand covers Hom(B,X), and its second
covers Hom(S,X). It is right minimal. In fact, if f h=f for an
endomorphism h of B⊕S, comparison on B modulo x forces the B-diagonal
entry of h to be a unit, while comparison on S forces its S-diagonal
entry to be 1. The off-diagonal maps are radical, so h is invertible.

Its kernel is generated by (x,−1) and has basis (x,−1),(x²,0), hence
is isomorphic to X. Thus the minimal relative syzygy Ω_N X is again X,
which is not in add N. Applying Hom_B(N,-) produces an indefinitely
periodic minimal projective resolution of the nonprojective module
Hom_B(N,X). This proves the infinite global dimension assertion.

Already the quotient B→X in the first short sequence is not Hom(N,-)
surjective: a map S→B lands in kx² and has zero composite to X, whereas
S→X with image kx is nonzero. This example refutes the proposed inference
from weak resolutions, not AUS-010; B itself is representation-finite.

## 5. Literature checks and their limits

- **Original question.** Auslander, *Representation dimension of Artin
  algebras*, retyped Queen Mary notes, question (a), PDF p. 69; local
  prepared text `benson-auslander-m-representation-dimension-of-artin-algebras-retyped.txt`,
  lines 4140–4144. Projective modules give corners after the usual Morita
  and opposite-algebra identifications; injectives follow by duality.
- **Lower-bound theorem.** Steffen Oppermann, *Lower bounds for Auslander's
  representation dimension*, Duke Math. J. 148 (2009), 211–249,
  DOI [10.1215/00127094-2009-025](https://doi.org/10.1215/00127094-2009-025).
  Checked [author manuscript](https://opperman.folk.ntnu.no/repdim.pdf),
  local prepared text `oppermann-lower-bounds-representation-dimension-2009.txt`:
  Section 3, lines 420–455 (parameter domains and generic freeness);
  Definition 4.2, lines 530–559; Definition 4.7, Theorem 1(b), Corollary
  4.9, lines 812–879. The sharp-example locators are Examples 6.1, 6.2,
  7.3, A.6, A.8 and A.9. These results, rather than a presumed monotonicity
  of representation dimension, are the literature inputs.
- **Torsionless and polynomial-lattice results.** Claus Michael Ringel,
  *On the representation dimension of artin algebras*,
  [arXiv:1107.1861v1](https://arxiv.org/abs/1107.1861v1), local
  `references/items/arxiv/1107.1861v1/source/arxiv-source.tex`,
  lines 1000–1032 (Theorem 4.1, Corollary 4.2 and Auslander lemma),
  1340–1451 (Odim and the equality question), 1468–1558 (tensor lattices),
  1880–1894 (Theorem 9.1). The equality Odim+2=repdim is a question in
  this source, not an available theorem. Lines 1304–1318 also warn that
  torsionless-finiteness does not exhaust algebras of repdim at most three.
- **Adjoint criterion.** Changchang Xi, *Adjoint Functors and Representation
  Dimensions*, Acta Math. Sin. (English Ser.) 22 (2006), 625–640,
  DOI [10.1007/s10114-005-0685-3](https://doi.org/10.1007/s10114-005-0685-3).
  Local prepared text `xi-adjoint-functors-representation-dimensions-2006.txt`,
  lines 214–253 and 285–291, Theorems 3.1 and 3.3. Xi's
  [relative Auslander–Reiten manuscript](https://www.wemath.cn/~ccxi/Papers/Articles/rart.pdf),
  Theorem 7.2, pp. 24–25, already proves the desired corner inequality
  when induction and coinduction agree on every B-module. No such
  hypothesis is automatic for an arbitrary idempotent.

Forward-citation lookups were run on October 5 and the raw responses are
preserved under `data/auslander-questions/aus010-corners/`:

- `oppermann-citations.json`: DOI-matched targets; 69 Semantic Scholar and
  60 OpenAlex records, 67 merged records, both provider paginations complete.
- `xi-adjoint-citations.json`: DOI-matched targets; 18 and 17 records,
  16 merged records, both provider paginations complete.
- `auslander-title-citations-mixed.json`: **mixed identities**. Semantic
  Scholar resolved Oppermann's 2010 survey, while OpenAlex resolved
  Auslander's 1995 reprint. Its 377 merged entries are discovery leads;
  this is not a completed two-provider audit of Auslander's original work.

Title screening and focused searches for the corner inequality and strict
Oppermann gaps found no general settlement used here. The adjoint citation
list includes later Frobenius-bimodule and recollement papers; their titles
alone are not evidence of a solution. Neither provider pagination nor the
historical conjecture on Xi's problem page certifies current openness.
The source-identity defect in the original-work lookup remains explicit.

## Canonical implications

AUS-010 remains open in the repository, with general literature settlement
not established by this bounded search. Its current attack has two positive
boundaries: ascent of Oppermann lower bounds and descent of torsionless
finiteness. A counterexample must evade both. The upper route requires a
controlled generator or a mechanism ensuring Hom-exactness; merely
restricting short resolutions, even together with coresolutions, fails.
No computational search or paper edit was made. Further work needs a
specific mechanism beyond these failed transfers, rather than enumeration
of corners drawn from the sharp lower-bound families above.
