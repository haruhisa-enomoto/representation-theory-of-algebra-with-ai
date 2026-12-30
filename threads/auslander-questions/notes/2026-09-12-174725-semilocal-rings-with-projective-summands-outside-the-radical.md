# Semilocal rings with projective summands outside the radical

Date: 2026-09-12T17:47:25+09:00
Agent: /root

Status: proved/agent. No owner check or publication-priority claim.

## The original question

Maurice Auslander, *Comments on the functor Ext*, Topology 8 (1969),
151–166, [DOI](https://doi.org/10.1016/0040-9383(69)90006-8),
asks in the Note following Proposition 2.5, printed p. 157
(PDF p. 7), for rings satisfying the following condition beyond
S.B.I. rings and left hereditary rings:

(W) Every left ideal J not contained in rad A has a nonzero
projective direct summand as an A-module.

The summand is required to split in J. It need not split in A.
The standing assumption at the bottom of printed p. 154 (PDF p. 4)
is that A/rad A is semisimple Artinian and that the modules being
discussed are finitely generated. Proposition 2.4 and the definition
on p. 156 identify the source's S.B.I. rings with semiperfect rings
under this standing assumption. Pages 154, 156 and 157 were visually
checked against the imported source. Thus an example must be semilocal,
fail idempotent lifting, and fail left heredity. Merely taking a
triangular ring over k[t] misses the semilocal hypothesis.

## Construction and theorem

Let k be any field and m≥1. In k[t], let

S={f : f(0)≠0 and f(1)≠0},   D=S⁻¹k[t].

Then D is a principal ideal domain with exactly two maximal ideals,
tD and (t−1)D. Evaluation at zero induces D/tD≅k. Define

A = [[D, k^m], [0, k]],

where the left D-action on k^m is evaluation at zero and the right
k-action is scalar multiplication. Explicitly,

(a,u,b)(a′,u′,b′)=(aa′, a(0)u′+ub′, bb′).

**Theorem.** A is a connected semilocal ring, finite over its
commutative noetherian center D. It satisfies (W), is not semiperfect,
and has left global dimension exactly two. In particular it answers
the original existence question affirmatively.

Here connected means that A has no central idempotents other than
zero and one. The ring need not be finite-dimensional over k;
Auslander's question allows this.

### The center, finiteness and radical

Write e₁=(1,0,0) and e₂=(0,0,1). Commuting with e₁ forces the
upper-right coordinate of a central element to vanish. Commuting
with every (0,u,0) then forces b=a(0), since m≥1. Therefore

Z(A)={diag(a,a(0)): a∈D}≅D.

As a module over this center, A≅D⊕k^m⊕k. It is finite, and so
A is left and right noetherian. The center is a domain, proving
connectedness.

An element (a,u,b) is a unit precisely when a∈D× and b∈k×;
in that case its inverse has upper-right entry −a(0)⁻¹ub⁻¹.
Consequently

r=rad A=[[t(t−1)D,k^m],[0,0]],   A/r≅k×k×k.

For completeness, every x in the displayed ideal has 1−yx a unit
for every y∈A, by the unit criterion and rad D=t(t−1)D. Thus the
ideal is contained in rad A. Its quotient is semisimple Artinian,
which gives the reverse inclusion. This also verifies semilocality.

### Every left ideal outside r has a projective summand

Let J be any left ideal. First-diagonal projection restricts to an
A-linear surjection

J → I⊆D,

where I is an ideal of D and D is given its A-module structure
through first-diagonal projection. This A-module D is Ae₁, hence
projective. If I≠0, the PID property gives I=dD≅D for some d≠0.
Thus I is projective as an A-module, and the surjection splits.
Its section provides a nonzero projective direct summand of J.

If I=0 and J is not contained in r, some (0,u,b)∈J has b≠0.
Left multiplication by (0,0,b⁻¹) gives e₂∈J. Every element of J
has zero first diagonal, so J⊆Ae₂. The reverse inclusion follows
from e₂∈J. Hence J=Ae₂ is nonzero projective. This proves (W)
for all left ideals; no finite-generation qualification is needed.

### Idempotents do not lift

Order the factors of A/r by evaluation at zero, evaluation at one,
and the lower-right entry. The idempotent (1,0,0)∈k³ cannot lift.
Indeed, the first diagonal a of an idempotent of A satisfies a²=a
in the domain D, so a=0 or a=1. Its two evaluations must coincide.
Thus A is not semiperfect and is not an S.B.I. ring in the source.

One can also see the precise difference between splitting in J and
splitting in A. The left ideal J₀=(t−1)D e₁ is isomorphic to Ae₁,
is not contained in r, and is itself projective. But it contains no
nonzero idempotent: an idempotent in it would require an idempotent
of D lying in the proper ideal (t−1)D. Hence J₀ contains no nonzero
direct summand of the left regular module A.

### Left global dimension is two

Let P₁=Ae₁ and P₂=Ae₂. In the usual description of a left module
by its two components and the upper-right action, these are

P₁=(D,0),   P₂=(k^m,k).

Let L=(k,0) with D acting by evaluation at zero, and let T=(0,k).
There are exact sequences

0 → P₁ --t→ P₁ → L → 0,

0 → L^m → P₂ → T → 0.

The first does not split: every A-map L→P₁ is zero because t
annihilates L and is a nonzerodivisor on D. Thus L is nonprojective.
It occurs as a left ideal of A by using one coordinate of its
upper-right corner. This already proves that A is not left hereditary.

Splicing gives the projective resolution

0 → P₁^m --t→ P₁^m → P₂ → T → 0,

where the middle map is reduction modulo t into the upper-right
corner. Since Hom_A(P₂,P₁)=e₂P₁=0, applying Hom_A(−,P₁) gives

Ext²_A(T,P₁)≅D^m/tD^m≅k^m≠0.

For the upper bound, every left A-module X has a canonical exact
sequence

0 → (e₁X,0) → X → (0,e₂X) → 0.

Every D-module has projective dimension at most one, since D is a
PID. A D-projective module placed in the first component is
A-projective, being a summand of a direct sum of P₁'s. Thus the
left term has A-projective dimension at most one. The right term
is a direct sum of copies of T, hence has projective dimension at
most two by the displayed resolution. Therefore pd_A X≤2 for all
X, and the nonzero Ext² proves left global dimension exactly two.

## Literature audit and its limits

The existing DOI-based forward-citation output for the source was
reused: `data/auslander-questions/trace-uniqueness/comments-ext-citations.json`.
Both providers completed with the correct target: 27 Semantic Scholar
records and 52 OpenAlex records, 52 merged works. The citing titles
were screened, followed by focused searches for the source title,
projective direct summands of ideals, and the weaker S.B.I. condition.
No exact later answer to this existence question was identified.
Pagination and title screening are not an exhaustive literature audit.

Güney–Mermut, *Decompositions into a direct sum of projective and
stable submodules*, [arXiv:2503.07271v1](https://arxiv.org/abs/2503.07271v1),
was fetched through the repository helper. Its abstract and introduction
(`source/main.tex`, lines 238–295) and the semilocal observation
(lines 337–356) concern decompositions M=P⊕N with P projective
and N having no nonzero projective summand. That statement allows
P=0. It does not by itself imply (W), which forces P≠0 for a
specified class of ideals. This was a focused scope check, not a
claim to have audited every result or later version of that paper.
No literature result is needed in the construction's proof beyond
elementary facts about PIDs and projective modules, as used above.

The separate §3 question in Auslander's paper, about submodule
closure for an Ext¹-vanishing class, was already answered negatively
by Huang (2007); see the reading audit. Its settlement does not
answer the §2 existence question treated here.

Another lead was excluded during selection: Alfred Wiedemann,
*The finite-infinite partition of the simple modules over orders*,
Communications in Algebra 12 (1984), 2619–2629,
[DOI](https://doi.org/10.1080/00927878408823123), explicitly repeats
and refutes the final order-decomposition question of Auslander–Smalø,
*Preprojective lattices over classical orders*. The statement and
counterexample on printed pp. 2620–2621 (PDF pp. 2–3) were visually
checked after repository preparation of the Benson source. This is
a literature exclusion, not a result credited to the current proof.
The reusable derivative is
`references/derived/text/wiedemann-finite-infinite-partition.txt`.

## Canonical implications

- Normalize the original §2 existence question as AUS-076.
- Record its affirmative construction and full proof as Claim 59,
  with status proved/agent.
- The distinct original question is answered; this completes the
  unbudgeted pool goal requested after AUS-075. Publication priority
  and owner checking remain uncertified.
