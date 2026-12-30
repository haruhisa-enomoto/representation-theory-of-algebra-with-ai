Date: 2026-07-13 11:48 JST
Agent: codex
Type: proof

# A complete two-sided singleton rejection chain is Nakayama, so its paired Horn systems are ranked-isomorphic

## 0. Outcome

The exact OP residue left by
`2026-07-13-1132-codex-singleton-rejection-shell-horn-theorem.md` collapses
completely for a **complete** two-sided singleton chain.

> **Theorem.**  Let `A` be a basic representation-finite algebra over an
> algebraically closed field.  Suppose there is a chain
>
> ```text
> mod A=C_0 superset C_1 superset ... superset C_m=0,
> ind C_(i-1)-ind C_i={P_i},                              (0.1)
> ```
>
> in which every inclusion is two-sided rejective.  Then every
> indecomposable `A`-module is uniserial; in particular, `A` is a (possibly
> disconnected) Nakayama algebra.  Consequently
>
> ```text
> L_Q(A) is ranked-isomorphic to L_S(A),
> R_Q(A;q)=R_S(A;q)=product_a [c_a+1]_q,                  (0.2)
> ```
>
> where `(c_a)` is the multiset of lengths of indecomposable projectives.

Thus Iyama's complete two-sided one-point chain produces no new non-Nakayama
OP class: it lands exactly inside the serial mechanism.  Nevertheless it
explains the chain dynamically.  The Q Horn rule is

```text
P_i -> P_i/soc_(C_(i-1))(P_i),                            (0.3Q)
```

and the S rule is

```text
P_i -> rad_(C_(i-1))(P_i).                               (0.3S)
```

Each nonzero consequent is a single later vertex.  These are two forests of
uniserial truncation chains.  They are ranked-isomorphic, but the isomorphism
is obtained by matching top and socle chains of equal height; a fixed
`tau`- or Nakayama-pair permutation is neither needed nor supplied by Iyama's
local ladder theorem.

This gives the requested exact separation:

1. complete singleton chain: OP and ranked-lattice isomorphism are proved;
2. a non-complete chain over a residual base: the exact pointed Horn residue
   remains;
3. an irreducible multi-point packet: even a whole-fiber Horn presentation
   remains open.

## 1. Complete singleton rejection forces uniseriality

By Iyama's one-point rejection lemma, `P_i` is projective-injective in the
current module category `C_(i-1)`.  Also `C_i` is the module category of a
factor algebra of the algebra underlying `C_(i-1)`.  Therefore an object of
`C_i` has exactly the same submodules when regarded in `C_i` or in
`C_(i-1)`.

We prove by descending induction on `i` that every indecomposable in `C_i` is
uniserial.  The assertion is vacuous for `C_m=0`.  Assume it for `C_i` and
consider `C_(i-1)`.

Every old indecomposable, namely every object of `ind C_i`, stays uniserial by
the factor-algebra observation.  It remains to treat `P_i`.

If `rad(P_i)=0`, then `P_i` is simple.  Otherwise, decompose its radical into
indecomposables.  No summand can be `P_i`, by composition length, so every
summand belongs to `C_i` and is uniserial by induction.  But `P_i` is
indecomposable injective, hence has simple essential socle, and

```text
soc(rad P_i)=soc(P_i).                                   (1.1)
```

If `rad(P_i)` had two nonzero indecomposable summands, its socle would contain
the direct sum of their two nonzero simple socles, contradicting `(1.1)`.
Thus `rad(P_i)` is a single uniserial indecomposable.  Since `P_i` is an
indecomposable projective, it is local and `rad(P_i)` is its unique maximal
submodule.  A module with uniserial radical and simple top is uniserial.
Therefore `P_i` is uniserial.

This completes the induction.  In particular all indecomposable projectives
are uniserial, and the same proof has actually shown that every indecomposable
module is uniserial.  This is precisely the Nakayama condition.

The argument also shows directly that the consequents in `(0.3Q)--(0.3S)`
are indecomposable or zero.  Indeed `P_i/soc(P_i)` is a quotient of a
uniserial module, and `rad(P_i)` is a submodule of one.

## 2. The exact paired-Horn OP residue before completeness

It is useful to state what completeness has eliminated.  At one reverse step,
let `B` be a Q-closed base in `C_i`.  The 1132 theorem gives

```text
R_Q(C_(i-1);q)
 = R_Q(C_i;q)
   + q sum_(X in L_Q(C_i), L_i in X) q^|X|,              (2.1Q)

L_i=P_i/soc_(C_(i-1))(P_i).                              (2.2Q)
```

The first term counts subcategories not containing `P_i`; the second counts
those containing it.  Dually,

```text
R_S(C_(i-1);q)
 = R_S(C_i;q)
   + q sum_(Y in L_S(C_i), R_i in Y) q^|Y|,              (2.1S)

R_i=rad_(C_(i-1))(P_i).                                  (2.2S)
```

Hence ordinary OP for the residual `C_i` does not alone close the induction.
The exact missing assertion is the pointed identity

```text
sum_(X in L_Q(C_i), L_i in X) q^|X|
 =
sum_(Y in L_S(C_i), R_i in Y) q^|Y|.                    (2.3)
```

For several rejected points over a nonzero terminal base, the 1132 Horn
system is the simultaneous version of these pointed residues.  This is a
genuine condition; bare rejectivity does not make it automatic.

For a complete chain, Section 1 puts every `C_i` in the Nakayama class, and
the top/socle cutoff isomorphism below supplies all pointed identities after
a suitable height matching.  Thus `(2.3)` is not left as a target-strength
lemma in the complete-chain theorem.

## 3. The two Horn forests are products of chains

I rechecked the dedicated proof
`2026-07-12-2355-codex-nakayama-cancellation-lattice-isomorphism.md`; the
load-bearing direct-sum arguments and the height count are correct.  Here is
the part needed for the present rejection interpretation.

Let the simple modules be `S_a`, let `P_a` be their projective covers, and put

```text
c_a=length(P_a).                                         (3.1)
```

The indecomposables with top `S_a` form one quotient chain

```text
M_a(1), M_a(2), ..., M_a(c_a),                           (3.2)
```

ordered by length.  An epimorphism from a direct sum to a uniserial target
has an epic component: all proper component images lie in the unique maximal
submodule.  Hence a quotient-closed subcategory chooses an initial prefix in
each chain `(3.2)`, independently of the other top chains.  Therefore

```text
L_Q(A) isomorphic to product_a [0,c_a].                   (3.3Q)
```

Dually, with `I_b` the indecomposable injectives and

```text
d_b=length(I_b),                                         (3.4)
```

the indecomposables with socle `S_b` form one submodule chain of height
`d_b`.  A monomorphism from a uniserial source into a direct sum has a monic
component: its component kernels are linearly ordered and cannot all be
nonzero with zero intersection.  Thus

```text
L_S(A) isomorphic to product_b [0,d_b].                   (3.3S)
```

These two observations audit closure under arbitrary direct sums on both
sides.

For every positive integer `ell`, count the length-`ell` indecomposables
first by top and then by socle:

```text
#{a:c_a>=ell}
 = #{indecomposables of length ell}
 = #{b:d_b>=ell}.                                        (3.5)
```

The tail counts `(3.5)` determine a finite multiset, so

```text
{c_a:a}={d_b:b} as multisets.                             (3.6)
```

Match top chains and socle chains of equal height, and send a prefix of
length `t` in one to the prefix of length `t` in the other.  This is an
inclusion- and rank-preserving lattice isomorphism between `(3.3Q)` and
`(3.3S)`, proving `(0.2)`.

In the language of `(0.3)`, the Q Horn forest is the disjoint union of the
chains obtained by repeatedly deleting the socle while fixing the top.  The S
Horn forest is the disjoint union obtained by repeatedly taking the radical
while fixing the socle.  Equation `(3.5)` is exactly the conservation law
which pairs their component heights.

## 4. What Nakayama pairs do and do not contribute

There is a correct local `tau` shadow.  If `P_i` is not simple, put

```text
L_i=P_i/soc(P_i),       R_i=rad(P_i)                     (4.1)
```

in `C_(i-1)`.  The boundary maps

```text
R_i -> P_i -> L_i                                        (4.2)
```

are the unique incoming and outgoing irreducible maps at the uniserial
projective-injective `P_i`.  Since the arrow `P_i -> L_i` belongs to the mesh
ending at the nonprojective `L_i`, translation gives

```text
tau_(C_(i-1))(L_i)=R_i.                                  (4.3)
```

This is the one-step ladder relation behind the paired consequents.

Iyama's Nakayama-pair theorem gives a similar bijection between the internal
supports of a source and sink characteristic: in

```text
references/derived/text/iyama-tau-categories-II.txt,
lines 501--538,
```

the internal sets `s^-(A)-{A}` and `s^+(B)-{B}` are paired by translation.
But this does not by itself give one fixed permutation of the vertices in
`(0.1)`: the translation and source/sink data change after every quotient,
and Iyama's theorem does not assert compatibility of those local bijections
with the next rejection step.

Accordingly, the proof does **not** claim that the toppling order or a
canonical Nakayama permutation directly identifies the two Horn forests.
The ranked isomorphism is the noncanonical but exact height matching `(3.6)`.
This is also consistent with the campaign's older failures of fixed
vertexwise `tau` refinements outside the serial class.

The source which explicitly records complete two-sided rejection for cyclic
Nakayama algebras is Iyama, *Rejective subcategories of artin algebras and
orders*,

```text
references/derived/text/iyama-rejective-subcategories.txt,
lines 1178--1217 (rejective chains and saturation),
lines 1393--1397 (cyclic Nakayama complete chain).         (4.4)
```

The theorem here proves the converse implication needed for the OP residue:
any complete saturated two-sided singleton chain in an Artin module category
already forces seriality, whether or not it was presented as Iyama's cyclic
Nakayama example.

## 5. Scope after this theorem

The complete singleton-chain route is now closed:

```text
complete two-sided singleton chain
  => every indecomposable is uniserial
  => top/socle cutoff products
  => ranked Q/S lattice isomorphism and graded OP.         (5.1)
```

Therefore a genuinely new Iyama route to general OP must pass through at
least one of the following:

1. an irreducible multi-point rejectable packet;
2. a partial singleton chain with a nonserial terminal residual and a proof
   of the pointed identities `(2.3)`;
3. a state-dependent coupling of several source/sink characteristics, rather
   than independent one-point wall matching.

The one-shell scalar Green conjecture remains relevant precisely in those
nonserial scopes.

## Proposed ledger changes

None without owner instruction.  If later recorded, the implication
"complete two-sided singleton rejective chain implies Nakayama" and the
resulting graded OP/ranked-lattice isomorphism are `proved/agent`.  The OP
claim is not a new algebra class beyond the existing Nakayama row, whose
dedicated proof is `2026-07-12-2355-codex-nakayama-cancellation-lattice-isomorphism.md`.
