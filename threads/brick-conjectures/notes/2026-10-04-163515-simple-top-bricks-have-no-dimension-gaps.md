# Simple-top and simple-socle bricks in finite representation type

Date: 2026-10-04T16:35:15+09:00
Agent: /root/brick_nogap_structure (constructing proof); Codex /root (integration)
Status: proved/agent; not independently audited or owner-checked

This strengthens the [earlier restricted result](2026-10-04-161543-brick-accessibility-in-restricted-classes.md).
The former unresolved large-multiplicity simple-top case is now excluded
by the two-point classification. The general no-gap campaign remains open.
No claim of novelty is made.

## Result

**Theorem.** Suppose A is representation-finite and M is a brick with simple
top S_i. Then dim(e_i M) <= 3. If dim M > 1, M has a brick submodule or
quotient of dimension dim M - 1. In fact M is recursively accessible through
bricks, so A has bricks in every positive dimension at most dim M.

The dual statements hold for a brick with simple socle S_j, with
`dim(e_j M) <= 3`.

The proof of the multiplicity bound uses the published classification of
representation-finite two-point algebras. The remaining argument is elementary.
It does not assume finite projective dimension, finite injective dimension,
rigidity, or tau-rigidity of M.

## Literature ingredients and source checks

1. Every representation-finite basic algebra over k is distributive. For a
   distributive algebra each R_i=e_iAe_i is a truncated polynomial ring, and
   each e_jAe_i is cyclic as a left R_j-module or as a right R_i-module.

   Checked statement: Klaus Bongartz, "On representation-finite algebras and
   beyond", arXiv:1301.4088v2, TeX lines 166--176, proposition JansKupisch,
   part (2). The implication finite type => distributive follows also from
   the nondistributive accessible-module theorem stated at lines 198--209.
   The characterization is attributed there to H. Kupisch, "Symmetrische
   Algebren mit endlich vielen unzerlegbaren Darstellungen. I.", J. Reine
   Angew. Math. 219 (1965), 1--25, Satz 1.1. The Kupisch original was not
   separately checked.

2. Every basic connected representation-finite algebra with exactly two
   simple modules is isomorphic or anti-isomorphic to a quotient of one of
   the algebras in the Bongartz--Gabriel list.

   Checked source: K. Bongartz and P. Gabriel, "Covering spaces in
   representation-theory", Invent. Math. 65 (1982), 331--378; the statement
   beginning "Maximal Algebras with 2 Simple Modules" on printed p.368,
   followed by cases (1)--(14) and (14 bis) on pp.369--373. The final case is
   the characteristic-two exception. The source explicitly states the
   algebraically closed field convention.

   Original local PDF:
   [local literature archive: bi/bongartz-gabriel/covering-spaces-in-representation-theory.pdf]

   Existing statement derivative:
   references/derived/text/bongartz-gabriel-covering-pages368-372.ocr.txt,
   printed p.368 (PDF page 38).

   All load-bearing diagrams/relations were visually checked against newly
   rendered PDF pages 39--43 (printed pp.369--373), at 250 dpi:
   references/derived/pages/brick-nogap-two-point-20261004/covering-spaces-in-representation-theory_p39.png
   through _p43.png. These are repository-tool derivatives, not source edits.

## Two-point consequence of the classification

**Lemma.** If C is basic, connected, representation-finite, has two primitive
vertices e,f, and eCf=0, then dim(fCe) <= 3.

Here "triangular" means just that the reverse off-diagonal bimodule vanishes;
loops inside eCe or fCf are allowed.

Proof. Use the classification in ingredient 2. An epimorphism from a listed
basic two-point algebra onto C sends its two primitive idempotents, after
conjugacy and possibly exchange, to e and f. It cannot kill either simple,
since C still has two simple modules. All paths in the disappearing
cross-vertex direction are therefore killed. The maximum dimension of the
remaining off-diagonal space in each listed case is as follows; an opposite
algebra simply reverses the directions and gives the same bound.

| Listed case | Bound after killing one cross direction when necessary |
| --- | ---: |
| (1) | 1 |
| (2) | 2 |
| (3) | 1 |
| (4) | 2 |
| (5) | 3 |
| (6) | 2 |
| (7) | 3 |
| (8) | 3 |
| (9) | 2 |
| (10)_n | 1 |
| (11) | 2 |
| (12) | 2 |
| (13) | 2 |
| (14), (14 bis) | 2 |

For completeness, the bounds can be read without examining the AR quivers:

* (1) has only two opposite arrows. Killing one kills every path of length
  at least two, so only the other arrow remains off-diagonal.
* (2) has the relation sigma rho^2=0, so its arrow and its product with rho
  span the off-diagonal space.
* (3) has BOTH relations lambda sigma=0 and sigma rho=0. Its off-diagonal
  space is spanned by sigma alone.
* (4) has lambda sigma=0 and rho^2=0, giving at most sigma, sigma rho.
* (5) has lambda sigma=sigma rho^2, lambda^2=0, rho^3=0. The three elements
  sigma, sigma rho, sigma rho^2 span.
* (6) has lambda sigma=sigma rho and lambda^2=0, so sigma rho^2=0.
* (7) has lambda sigma=sigma rho and lambda^3=0, so sigma rho^3=0.
* (8) has a loop rho with rho^3=0 and opposite arrows. Killing either
  cross direction leaves an arrow with at most two loop factors.
* (9) has rho^2=0, so after killing one arrow at most an arrow and one loop
  factor remain.
* (10)_n has rho delta=0=sigma rho. After one cross direction disappears,
  the surviving arrow has no surviving loop multiple.
* (11)--(12) have sigma rho^2=0 and rho delta=0. Thus the sigma direction
  has dimension at most two and the delta direction at most one.
* (13), (14), and (14 bis) have delta sigma=rho^2. Killing either cross
  direction therefore kills rho^2, leaving at most one loop multiple of
  the surviving arrow.

Additional quotient relations can only decrease these dimensions. This
proves the lemma in every characteristic, including the extra case (14 bis).

## Faithful cyclic reduction and the multiplicity bound

Pass from A to A/ann(M). It remains basic and representation-finite, M remains
a brick with simple top, and its submodules, quotients, and dimensions are
unchanged. Hence assume M faithful. Choose m in e_iM generating M, and put

  P=Ae_i,  K=ker(P -> M),  a |-> a m,  R=e_iAe_i.

The distributive characterization gives R=k[t]/(t^n). Since M is cyclic,
e_iM=Rm. This R-module is faithful: an element of e_iAe_i acting trivially
on e_iM acts trivially on all M. A faithful cyclic module over the commutative
ring R is regular, so R -> e_iM is an isomorphism. In particular

  e_iK=0,  n=dim e_iM.

Assume n>1. Right multiplication by t^(n-1) on P cannot preserve K. Otherwise
it descends to a nonzero nilpotent endomorphism of M: its value at m is the
nonzero vector t^(n-1)m. This contradicts brickness.

Thus there is some j different from i such that K_j=e_jK is not stable under
right multiplication by t^(n-1). Put B=e_jAe_i. If B were cyclic as a left
R_j=e_jAe_j module, then B would be uniserial on that side, and every left
submodule would be invariant under every R_j-linear endomorphism. Right
multiplication by t^(n-1) is such an endomorphism, contradicting the choice
of K_j. Therefore B must be cyclic on the right over R. Write

  B ~= R/(t^l),  l <= n,

with right generator b. If l<n, multiplication by t^(n-1) vanishes on B,
again impossible. Hence l=n and B=bR is free of rank one over R.

There is x in K_j with x t^(n-1) outside K_j. Write x=b u. If u belonged
to the radical tR, then x t^(n-1)=0. Thus u is a unit of R.

Now take c in e_iAe_j. Because K is a left submodule,

  c x = c b u belongs to e_iK = 0.

Multiplying by u^(-1) on the right gives c b=0. Moreover e_jM=B m=bR m,
so c annihilates e_jM. Since c has source idempotent e_j, it annihilates
all other vertex spaces automatically. Faithfulness of M therefore gives
c=0. We have proved

  e_iAe_j=0,  dim e_jAe_i=n.

The full corner C=(e_i+e_j)A(e_i+e_j) is a connected triangular two-point
algebra. It is representation-finite: for any indecomposable C-module X,
A(e_i+e_j) tensor_C X is finite-dimensional, and restricting it by e_i+e_j
recovers X. Decomposing the induced module into indecomposable A-modules
shows that X is the restriction of one of the finitely many indecomposable
A-modules. Thus only finitely many indecomposable C-modules occur.

The two-point lemma yields n<=3. The case n=1 was already included, proving
the stated multiplicity bound.

## From multiplicity at most three to a brick cut

Two elementary facts are used.

**Fact 1 (simple top and simple socle).** Over a distributive algebra, a brick
with simple top S_i and simple socle S_j has either dim e_iM=1 or dim e_jM=1.
In the first case all nonzero quotients are bricks; in the second all nonzero
submodules are bricks.

Proof. Let P=Ae_i -> M have kernel K and generator m. Put B=e_jAe_i. If B
is cyclic on the left over R_j, K_j=e_jK is stable under all right
multiplications by R. This forces K stable under all those multiplications:
if x in K and r in R gave xrm !=0, essentiality of the simple socle would
give a in e_jA with axrm !=0. But ax in K_j and (ax)r in K_j, contradiction.
Thus right multiplication by every r descends to M. The image of R in End M
has dimension dim Rm=dim e_iM, so this dimension is one. Evaluation at a
generator then bounds the endomorphism dimension of every nonzero quotient
by one. If B is cyclic on the right, apply this argument to D(M) over A^op.
This proves the fact.

**Fact 2 (quotient stabilizers).** In the faithful cyclic setup above, let S
be any simple submodule of M and K_S its inverse image in P. No simple
submodule is isomorphic to the top S_i: a top quotient followed by such an
embedding would be a nonzero proper-image endomorphism of the brick. Hence
e_iS=0 and R -> e_i(M/S) is still an isomorphism. Consequently

  End(M/S) ~= E_S={r in R : K_S r subset K_S},

as algebras (an opposite multiplication would be harmless, since R is
commutative). Indeed an endomorphism is determined by the image of its
cyclic generator, that image is uniquely r m modulo S, and this defines an
endomorphism exactly when the displayed kernel condition holds.

For distinct simple submodules S,T, one has K_S intersection K_T=K, hence

  E_S intersection E_T = End(M) = k.

For n<=3, every subalgebra of R=k[t]/(t^n) properly containing k contains
t^(n-1). For n=2 this is immediate; for n=3, if a t+b t^2 is nonconstant,
then either a=0 or its square is a^2t^2. Therefore at most one simple S
can yield a nonbrick quotient M/S.

If soc M has length at least two, choose another simple submodule; its
quotient is the required brick of dimension dim M-1. If soc M is simple,
Fact 1 gives either a brick quotient or a brick submodule of that dimension.
This proves the brick-cut assertion.

For recursive accessibility, every brick quotient selected in the first
case retains simple top, so the theorem applies repeatedly. Whenever Fact 1
chooses submodules instead, every nonzero submodule is already a brick;
a composition series supplies the remaining cuts. Thus bricks exist in every
smaller positive dimension and can be reached recursively by simple cuts.
Duality proves the simple-socle assertions.

## Provenance and correction during construction

The faithful-cyclic/kernel argument and the stabilizer argument were developed
by /root/brick_nogap_structure. The lead suggested looking for a large free
corner bimodule; this prompted the sharper triangular-corner reduction.

During visual source reading, this agent initially misread Case (3) as a
nonzero relation lambda sigma=sigma rho^2 and briefly reported that the
10-dimensional corner with t^4=u^2=0, u b=b t^2 might be representation-finite.
This was an incorrect source reading, never used in a durable mathematical
claim. Fresh higher-resolution source images show lambda sigma=sigma rho=0.
The independent computational discovery agent simultaneously produced a
conflicting family for that 10-dimensional algebra, which prompted the lead
to request resolution of the discrepancy. No proof audit of that family was
performed here. The corrected published table, not the computational family,
is the load-bearing ingredient of the theorem above.

This theorem settles the simple-top/simple-socle subclass only. A brick with
both nonsimple top and nonsimple socle is not addressed by this argument.
The full finite-type brick-dimension no-gap question remains open in this work.

## Canonical implications

Every finite-type brick with simple top or simple socle has bricks in every
smaller positive dimension, obtained recursively by simple cuts. Thus any
brick witnessing a failure of the original no-gap assertion must have both
nonsimple top and nonsimple socle, as well as Loewy length at least three.
The conditional simple-top bounds from the earlier note remain useful over
general distributive algebras but are no longer the finite-type frontier.
