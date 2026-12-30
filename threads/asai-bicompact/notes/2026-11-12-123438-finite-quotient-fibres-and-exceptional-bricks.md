# Finite quotient fibres preserve functorial finiteness

Date: 2026-11-12T12:34:38+09:00
Agent: OpenAI Codex
Status: proved/agent, using proved/literature inputs; not independently audited or owner-checked

## The theorem

Let A be a finite-dimensional algebra over an arbitrary field k, let I
be a two-sided ideal, and put B=A/I. Modules in this note are finite-dimensional
right modules. Identify mod B with the full subcategory of mod A annihilated
by I. Write

    q: tors A -> tors B,       q(T)=T intersect mod B.

For U in tors B, its fibre consists of all torsion classes T with q(T)=U.

**Theorem 1.** If the fibre q^(-1)(U) is finite, then for every T in that
fibre:

1. T is compact if and only if U is compact.
2. T is cocompact if and only if U is cocompact.
3. T is functorially finite if and only if U is functorially finite.

Consequently, if every fibre of q is finite, Asai's conjecture holds for
A if and only if it holds for B. More locally, if Asai holds for B, every
bicompact counterexample over A must lie in an infinite fibre of q.

**Corollary 2.** Suppose only finitely many isomorphism classes of bricks
E satisfy EI != 0. Then every fibre of q is finite, and hence Asai for A
is equivalent to Asai for B. If there are r such bricks, every fibre has
at most 2^r elements. Over a functorially finite U, any two lifts are
connected within the fibre by at most r support tau-tilting mutations.

No splitness, separability, perfectness, or characteristic hypothesis is
required. This is a reduction theorem, not a resolution of general Asai.
The proof is developed here from established results; no claim of priority
over the full literature is made.

## 1. Literature inputs and conventions

We use three established facts, in their arbitrary-field form.

- Quotient restriction is a surjective complete lattice morphism and
  preserves functorial finiteness. See Demonet–Iyama–Reading–Reiten–Thomas,
  *Lattice theory of torsion classes: Beyond tau-tilting theory*,
  arXiv:1711.01785v4, local source arxiv-source.tex, lines 2375–2440,
  propositions labelled tau-rigid gives tau-rigid and surj nice.
  The elementary forms needed below are also proved directly.
- Every functorially finite torsion class is T_theta for an additive real
  weight theta on K_0(mod A). A compact torsion class of the form T_theta
  is functorially finite. Here T_theta consists of modules all of whose
  nonzero quotients have strictly positive theta-value. These are proved
  results of Asai, *Bicompact torsion classes and conjectures on brick
  infinite algebras*, arXiv:2604.04505v1: local source
  bicompact_tors1_arXiv1.tex, lines 711–731 (Thm_semistable_bicompact),
  and 953–1059 (Thm_bicom_num_dis and Lem_C_F_C_S). The arbitrary-field
  convention is at lines 447–452; algebraic closure is imposed only
  later, for the geometric argument. These results do not assume Asai's
  conjecture.
- If a torsion class covers or is covered by a functorially finite
  torsion class, it too is functorially finite, and the cover is a support
  tau-tilting mutation. This follows from Demonet–Iyama–Jasso,
  *Tau-tilting finite algebras, bricks, and g-vectors*, arXiv:1503.00285v6,
  content.tex, lines 505–529, theorem main-torsion-classes. The field is
  arbitrary by content.tex, line 3. Apply the theorem to the neighbouring
  torsion class: the intermediate mutation class must equal that neighbour.

The source files are under references/items/arxiv/<version>/source/.
Left-module formulations are applied to the opposite algebra when needed.
Weights may equivalently be taken in K_0(proj A)_R: the pairing with the
simple-module basis is diagonal with nonzero entries dim_k End_A(S).

## 2. The fibre interval and compactness

For any torsion pair (T,F) in mod A, its restriction to mod B is

    (T intersect mod B, F intersect mod B).

Indeed the torsion submodule and torsion-free quotient of a B-module are
again annihilated by I. If T=T_A(M), then

    T intersect mod B = T_B(M/MI).

To see the nontrivial containment, filter a B-module in T_A(M) by quotients
of finite sums of M. Each filtration factor is itself a B-module, and its
quotient map factors through a finite sum of M/MI. The filtration is then
a B-module filtration. Dually, if F=F_A(N), then

    F intersect mod B = F_B(N[I]),
    N[I]={n in N : nI=0}.

Thus q preserves compactness and cocompactness.

Fix U in tors B and put V=U^perp_B. Define

    L = T_A(U),             R = {}^perp_A V.

The filtration argument shows q(L)=U. Also q(R)={}^perp_B V=U.
Any T with q(T)=U contains L and is contained in R, since V lies in
T^perp_A. Conversely every torsion class between L and R restricts to U.
Therefore

    q^(-1)(U) = [L,R].

If U=T_B(M) is compact, then L=T_A(M) is compact. Suppose
C is compact and C' covers C in tors A. Choose any module X in C' but
not in C. The torsion class T_A(C union {X}) is strictly between C and
C', or equals C'; the cover condition forces equality. A finite torsion
generator of C together with X therefore generates C'. Compactness
propagates upward across each cover.

If [L,R] is finite, every member can be reached from L by a finite chain
of covers. Covers in this interval are covers in tors A, since the
interval is order-convex. Thus every member is compact when U is compact.
The reverse implication was proved above.

For cocompactness apply the same argument in the torsion-free lattice.
If V=F_B(N), then R^perp_A=F_A(N). This follows directly from
R={}^perp_A V and F_A(V)=F_A(N). Hence R is cocompact, and cocompactness
propagates downward through the finite fibre interval. This proves
Theorem 1(1)–(2).

## 3. A semistable lift supplies one functorially finite member

Suppose U is functorially finite. Choose a real additive weight eta on
K_0(mod B) such that U=T_eta^B, using the literature input above.

The simple B-modules are exactly the simple A-modules annihilated by I,
so K_0(mod B) embeds as the subgroup on that subset of the simple basis.
Extend eta to a real additive weight theta on K_0(mod A), assigning
arbitrary values on the remaining simples. A quotient of a B-module as
an A-module is still a B-module. Therefore

    T_theta^A intersect mod B = T_eta^B = U.

Thus T_theta^A lies in the finite fibre [L,R]. Since U is compact,
Section 2 makes T_theta^A compact. Asai's proved semistable theorem now
makes T_theta^A functorially finite.

Every member of a finite interval is joined to this member by a finite
undirected path of covers inside the interval, for example through L.
The DIJ mutation theorem propagates functorial finiteness across every
edge. Hence all members of q^(-1)(U) are functorially finite.

Conversely, if T=Fac_A(G) is functorially finite, then

    q(T)=Fac_B(G/GI).

Every epimorphism from a finite sum of G onto a B-module factors through
the corresponding sum of G/GI. Since q(T) is a torsion class, this finite
Fac presentation implies functorial finiteness. This proves Theorem 1(3).

The finite-fibre hypothesis is essential to this proof. Restriction on
functorially finite torsion classes is not surjective for arbitrary
quotients: DIRRT, arXiv:1711.01785v4, lines 2485–2499, gives the quotient
from the three-arrow to the two-arrow Kronecker algebra as an example.
No unrestricted lifting theorem is used here.

## 4. Asai transfer and exceptional bricks

Assume every fibre is finite. If Asai holds for B and T is bicompact over
A, then q(T) is bicompact by Section 2 and therefore functorially finite.
Theorem 1(3) makes T functorially finite.

Conversely, suppose Asai holds for A and U is bicompact over B.
Sections 2 and 3 show that every member of its nonempty finite fibre is
bicompact. Asai for A makes such a member functorially finite, and
restriction makes U functorially finite. This proves the equivalence.

Now let E be the finite set of bricks not annihilated by I. Every torsion
class is determined by the bricks it contains. Here is an elementary
proof: if a nonzero module X is not a brick, choose a nonzero
noninvertible endomorphism f. Both im f and coker f are nonzero proper
quotients of X, hence remain in any torsion class containing X. Induction
on dimension filters X by bricks in that torsion class. The zero module
requires no factors.

In a fibre over U, membership of each brick annihilated by I is already
fixed by U. Hence T is determined by E intersect T, giving an injection

    q^(-1)(U) -> subsets of E.

This proves the cardinality bound 2^r and the Asai equivalence in
Corollary 2. If U is functorially finite, Theorem 1 makes every lift
functorially finite. For two lifts T,T', their intersection is another
lift. Along a saturated descending chain from T to T intersect T', at
least one element of (E intersect T) minus T' disappears at each step.
The analogous ascending chain to T' adds elements of (E intersect T')
minus T. Their combined length is at most the size of the symmetric
difference of these two subsets of E, hence at most r. Every step is a
mutation by the DIJ theorem.

## 5. Concrete consequences and limits

**Corollary 3.** If A has only finitely many bricks E with E(rad A)^2
nonzero, then Asai holds for A over its given field.

Indeed A/(rad A)^2 has radical square zero, and the arbitrary-field
radical-square-zero case is established in
[the radical-square-zero proof](2026-11-12-034923-radical-square-zero-and-self-injective-cube-zero-over-every-field.md).
Apply Corollary 2. This uses the radical-square-zero result at its
recorded proved/agent level. More generally the same conclusion holds
whenever A/I is in any established Asai class and only finitely many
bricks survive I.

This weakens the earlier projective-injective thickening hypothesis:
the modules outside mod(A/I) need not be projective-injective, nor need
there be finitely many indecomposables outside it. Finiteness is required
only for bricks. The statement also includes ideals annihilating every
brick, whose quotient map on torsion lattices has singleton fibres.

**Corollary 4.** Suppose A is a counterexample of least algebra dimension
over its field, and let T be a bicompact non-functorially-finite class.
For every nonzero ideal I, the fibre over T intersect mod(A/I) is
infinite. In particular infinitely many bricks E satisfy EI != 0.

Proof. Asai holds for the smaller quotient A/I by minimality, so the
restriction of T is functorially finite. A finite fibre would contradict
Theorem 1(3). Corollary 2 gives the brick assertion. ∎

This does not show that a suitable finite fibre or a finite exceptional
brick set exists for an arbitrary algebra. It excludes a new kind of
minimal counterexample and supplies a transfer criterion. General Asai
over Q, F_3(t), and algebraically closed fields remains open.

## Canonical implications

- Add the finite-fibre quotient transfer and exceptional-brick criterion
  to the Asai claim catalog and current route map.
- The radical-square-zero consequence enlarges the stated positive
  class to algebras with finitely many bricks surviving the radical square.
- A minimum-dimensional counterexample has infinite fibres and infinitely
  many surviving bricks at every nonzero ideal.
- No computational search or data file is used. This is an agent proof
  based on the cited literature and the previously recorded radical-square-zero
  theorem; it has not been independently audited or owner-checked.
