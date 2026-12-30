Date: 2026-07-13 05:07 JST
Agent: codex
Type: proof

# Independent adversarial audit of the bottom-rank-four theorem

## Verdict

I independently reconstructed the proof in
`2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md` and find
it correct.  In particular, over an algebraically closed field, for every
basic representation-finite finite-dimensional algebra `A`,

```text
[q^4] R_Q(A;q) = [q^4] R_S(A;q).                         (BR4)
```

The proof is independent of the corank-four theorem and of the old incomplete
rank-four Loewy typology.  It uses only the already audited bottom ranks
`0,1,2,3`, annihilator localization, Ringel's numerical core equality,
hereditary-Dynkin OP, and the elementary small-core classification checked
below.

Two expository points should be read as follows.

1. Passage to the opposite algebra in the lollipop reduction preserves the
   common core size: duality identifies torsionless `A^op`-modules with
   co-torsionless `A`-modules, and Ringel equates the latter count with the
   torsionless count of `A`.
2. Field-independence of the lollipop table follows not merely because its
   displayed string matrices have entries `0,1`, but because the Hom equations
   below only set coordinates to zero or identify two coordinates.  The
   coverage and joint-kernel ranks therefore have unit minors.  This supplies
   the precise justification behind the source note's abbreviated sentence.

Neither point changes the proof or its scope.

## 1. The induction is strong enough and noncircular

For an algebra `B`, set

```text
c_*^4(B)=[q^4]R_*(B;q),       f_*^4(B)=[q^4]F_*(B;q),
```

where `*=Q,S`.  Annihilator localization gives

```text
c_*^4(B)=sum_(I ideal B) f_*^4(B/I).                      (1.1)
```

Induction on `dim_k B` simultaneously proves equality of `c^4` and `f^4`.
Every nonzero-ideal factor has smaller dimension and remains
representation-finite, so the proper-factor terms in (1.1) already agree.
Consequently

```text
c_Q^4(B)-c_S^4(B)=f_Q^4(B)-f_S^4(B).                     (1.2)
```

There are two legitimate ways used later to close the induction step:

- prove the faithful difference on the right of (1.2) directly, or
- invoke an independently known full OP theorem for `B` (hereditary or
  Nakayama) and then recover faithful equality by subtracting the matched
  proper-factor cells.

Thus no occurrence of ordinary rank four is assumed for the algebra currently
being proved unless it comes from an independent class theorem.

If `B=product_i B_i` is disconnected, closed subcategories and their ranks
split componentwise, so `R_*(B)=product_i R_*(B_i)`.  In the coefficient of
`q^4`, each factor contributes a degree in `0,...,4`.  Degree four agrees by
the dimension induction on the smaller connected factor, while degrees
zero through three agree by the previously audited universal bottom-rank
theorem.  Hence ordinary rank four agrees for the product, and (1.1) then
gives faithful rank-four equality.  This checks the potentially delicate
disconnected step without assuming equality of full profiles.

## 2. Core-size reduction

The faithful normal form gives unique minimal faithful cores

```text
K_Q=ind Fac(inj B),             K_S=ind Sub(proj B).
```

Ringel's Corollary 5 gives their common size `m`.  If `m>4`, both faithful
rank-four coefficients vanish.  If `m=4`, the core is the unique faithful
four-set on each side.  Hence only `m<=3` remains.

Let `v` be the number of simples.  The `v` indecomposable projectives lie in
`K_S`, so `v<=m`.  The small numerical cases are exhaustive:

- If `v=m`, every indecomposable torsionless module is projective.  Every
  right ideal is a direct sum of such modules, hence is projective; therefore
  `B` is hereditary.  Connected, basic, representation-finite, and split over
  an algebraically closed field then means a Dynkin path algebra, covered by
  hereditary OP.
- If `v=1`, two loops would give a projective line of pairwise nonisomorphic
  nonsplit self-extensions of the simple.  Thus there is at most one loop,
  and a finite-dimensional admissible quotient of its path algebra is
  `k[x]/(x^L)`.  This is Nakayama.
- The only remaining possibility is `v=2,m=3`, with exactly one
  nonprojective indecomposable torsionless module `T`.

This accounts for all pairs `v<=m<=3`, including `v=2,m=2` and `v=3,m=3`
under the hereditary case.

## 3. Arrow ideals and exhaustion of the two-vertex quivers

Over an algebraically closed field, two independent Gabriel arrows with the
same ordered endpoints would produce the infinite projective space of
length-two extension middle terms.  Thus there is at most one arrow for each
ordered pair, loops included.

For a Gabriel arrow `alpha:i->j`, the cyclic ideal `alpha B` satisfies

```text
alpha B / alpha BJ = k alpha,
```

because `alpha` is nonzero modulo `J^2` while `alpha BJ` is contained in
`J^2`.  Hence `alpha B` has simple top `S_j`, is indecomposable, and is
torsionless.  In the residual case it is therefore `P_j` or `T`.  A loop
ideal cannot be projective: it is a proper finite-length submodule of `P_i`
with the same top as `P_i`.  Hence each loop ideal is `T`, and loops at both
vertices are impossible because their tops differ.

With no loop, the connected quiver has one cross-arrow or one arrow in each
direction.  There is at most one outgoing and one incoming arrow at every
vertex, and all projective radical layers have dimension at most one.  The
algebra is Nakayama, including the oriented two-cycle relation cases.

It remains to check one loop, one or two cross-arrows.  The two-cross-arrow
case is genuinely impossible, as follows.

## 4. The loop-plus-two-cycle quotient

Use the source note's orientation

```text
x:1->1,       a:1->2,       b:2->1.
```

Then `xB=T`.  Since `aB` has top `S_2`, it must be `P_2`; hence left
multiplication by `a` embeds `P_2` properly into `P_1`.  The ideal `bB` is
not `P_1`, since that would also embed `P_1` properly into `P_2` and force
opposite strict length inequalities.  Thus `bB=T`.  Restricting
`P_2 -> aB` to `bB` gives

```text
abB isomorphic to bB isomorphic to T isomorphic to xB,    (4.1)
```

so in particular `ab` is nonzero and `abB,xB` have the same length.

Let `H=(J^3,x^2,xa,bx,ba)`.  I checked carefully that `ab` survives modulo
`H`.  If it did not, the `e_1(-)e_1` component modulo `J^3` would give

```text
ab-cx^2 in J^3
```

for a scalar `c`, since `x^2` is the only other parallel length-two path.
Every length-at-least-three path from `1` to `1` begins either with `x`, or
with `ab`; hence

```text
e_1J^3e_1 subset xJ^2+abJ.
```

It follows that `ab=cx^2+xr+abs` for `r in J^2,s in J`.  Since `1-s` is a
unit,

```text
ab(1-s)=x(cx+r)
```

would put `abB` inside `xB`.  Equal finite lengths in (4.1) would force
equality, impossible because `abB` lies in `J^2` while `x` does not.  This
verifies the load-bearing survival claim, including the contribution of all
possible paths in `J^3` rather than only monomial paths.

Therefore `B/H` has basis `e_1,e_2,x,a,b,ab` and precisely the displayed
relations in the source note.  Its explicit left-module family also checks
with the path convention.  On

```text
V_1=k^2=<u_1,u_2>,       V_2=k=<w>,
```

put `x(u_2)=u_1`, `x(u_1)=0`, `a(u_2)=w`, `a(u_1)=0`, and
`b(w)=lambda u_1`.  Then `x^2,xa,bx,ba` act by zero while `ab` acts
nontrivially.  An endomorphism has vertex-one matrix

```text
[ c d ]
[ 0 c ]
```

and vertex-two scalar `c`.  This ring is local, so the module is
indecomposable.  An isomorphism between parameters `lambda,mu` has `c!=0`,
and the `b` equation gives `c lambda=c mu`; hence `lambda=mu`.  The infinite
family over algebraically closed `k` contradicts representation-finiteness.
The loop-plus-two-cycle shape is therefore excluded without invoking a band
classification theorem.

## 5. The two lollipops and the direct-sum test

After passage to the opposite if necessary, the only remaining quiver is

```text
x:1->1,       a:1->2.
```

If `x^2` were nonzero, `x^2B` would have simple top `S_1` and would be a
proper nonprojective submodule of `xB`.  It is neither projective nor
isomorphic to `T=xB`, contradicting uniqueness.  Hence `x^2=0`.  The sole
remaining length-two path is `xa`, giving exactly

```text
L_0: x^2=xa=0,              L_1: x^2=0, xa!=0.           (5.1)
```

For `L_0`, the five indecomposables are the two simples, the loop string
`X`, arrow string `A`, and projective fork `P`.  Direct submodule/quotient
inspection gives

```text
K_Q={X,A,S_1},                 K_S={P,S_2,S_1},
Q singleton outsiders: P,S_2, S singleton outsiders: X,A.
```

No cooperative direct-sum forcing is missed: every map from `K_Q+P` to
`S_2` is zero, while the trace of `K_Q+S_2` in `P` lies in `rad P`; dually,
the joint kernels for the two S outsiders remain nonzero.

For `L_1`, completeness of the string list is immediate: a string contains
at most one occurrence of the loop in either direction (`x^2` and its
inverse are forbidden), and the sink arrow can occur only at an end, or at
both ends around that one loop.  Up to string inversion the seven modules
are exactly

```text
S_1,S_2,X,A,U,W,P.
```

I independently recomputed all Hom spaces.  With

```text
J = [[0,0],[1,0]],
```

one may use the following right-representation matrices `(x,a)`:

```text
S_1: (0,0),             S_2: (empty,empty),
X:   (J,empty),         A:   (0,[1]),
U:   (J,[0,1]),         W:   (J,[1,0]),
P:   (J,I_2).
```

For a map `M->N`, the equations are

```text
F_1 x_M=x_N F_1,             F_2 a_M=a_N F_1.            (5.2)
```

Solving (5.2), spanning all Hom images for Q, and intersecting all Hom
kernels for S gives exactly

```text
K_Q={X,U,S_1}:
P -> {P,W,A},   W -> {W,A},   A -> {A},   S_2 -> {S_2};

K_S={P,S_2,A}:
X -> {X,W,S_1}, W -> {W,S_1}, S_1 -> {S_1}, U -> {U}.
```

Thus the faithful rank-four singleton counts are `2` on both sides.  In
particular the S closure of `X` contains `W` through the full joint-kernel
test, so the familiar direct-sum trap was not replaced by a list of
single-module embeddings.

The equations (5.2) only kill a coordinate or equate two coordinates; the
trace and joint-kernel certificates contain unit pivots.  Hence this table is
valid in every characteristic.  As an independent computational control, I
reran

```text
bash tools/uv-run python \
  experiments/op-invariance/bottom_rank4_small_core_control.py
```

and obtained the complete `GF(2)` closure families for `L_0,L_1` and their
opposites.  The module counts are `5,7`, ordinary rank-four counts are `2,4`,
both faithful counts are `2/2`, and the relative singleton-closure size
multisets are respectively `[1,1]` and `[1,1,2,3]` on both sides.  This is a
control, not the field-extension argument.

## 6. Nakayama cases are direct-sum safe

For a Nakayama algebra, write `N(i,l)` for the indecomposable with top `S_i`
and length `l<=c_i=length P_i`.  A quotient-closed class chooses an initial
segment in each fixed-top chain.  If a direct sum maps epimorphically to the
uniserial module `Y`, some component is nonzero on the simple top of `Y`;
that component is already epic by Nakayama's lemma.  Thus no cooperative
quotient adds a further condition, and

```text
R_Q(q)=product_i (1+q+...+q^(c_i)).                       (6.1)
```

Dually, a monomorphism of a uniserial module into a direct sum has a
component nonzero on its essential simple socle; that component is already
monic.  If `d_j` are the injective lengths,

```text
R_S(q)=product_j (1+q+...+q^(d_j)).                       (6.2)
```

For every `l`, counting length-`l` indecomposables by top and by socle gives
`#{i:c_i>=l}=#{j:d_j>=l}`.  Hence the multisets of `c_i` and `d_j` agree,
and (6.1)--(6.2) prove full Nakayama OP without using (BR4).

## 7. Scope and conclusion

Algebraic closedness is used exactly where claimed: to turn a two-dimensional
arrow space into infinitely many extension middle terms, to make the
parameter family in Section 4 infinite, and to invoke the audited ordinary
Dynkin form of hereditary OP.  No valued or arbitrary-field extension is
implicit.

The classification covers every connected `m<=3` case; `m=4` and `m>4` are
automatic; disconnected products and proper annihilator cells are controlled
by strong induction.  Therefore the faithful difference in (1.2) always
vanishes, and the universal bottom-rank-four identity follows.

## Proposed ledger changes

None without owner instruction.  If the owner records the result, the
bottom-rank-four theorem may be marked `proved/agent; independently verified:
codex 2026-07-13`, citing the source proof, this audit, and the paired
small-core verifier.  The scope must remain basic representation-finite
finite-dimensional algebras over an algebraically closed field.
