Date: 2026-07-13 04:47 JST
Agent: codex
Type: proof

# Independent audit of star-forest faithful rigidity and the eighteen-point wall

## Verdict

I independently audited
`2026-07-13-0431-codex-six-outsider-star-forest-rigidity.md` and
`2026-07-13-0434-codex-star-forest-top-moment-rigidity-and-r18-wall.md`.
The proofs pass.

Precisely, in the algebraically closed, basic, representation-finite scope
of the completed corank-four theorem, suppose that after contracting the
faithful core the Q and S closure operators are generated entirely by unary
implications and that the resulting dependency relations are two-level
posets.  Then:

1. each dependency poset is a disjoint union of stars, rooted on the Q side
   at the noninjective projective outsiders and on the S side at the
   nonprojective injective outsiders;
2. the two forests have the same number `p` of roots;
3. for six outsiders, `(p,a_2)` determines the isolate count and hence
   `a_1`, so the full faithful profiles agree;
4. for every outsider number `r<=17`, the corank-four faithful tail
   determines the isolate count and hence proves FL1 in this class;
5. the first abstract failure of that tail-determination mechanism occurs
   at `r=18`, for degree multisets `(0,3,4,7)` and `(1,1,6,6)`.

The six-outsider factor-hereditary OP corollary also follows exactly as
stated.  General six-outsider FL1 and general OP remain open.

The words "dependency poset" are load-bearing: acyclicity/antisymmetry is
part of the hypothesis.  Merely drawing the unary edges of a closure system
which also has cooperative implications, or allowing a unary cycle, would
not suffice.  This is a scope clarification, not a correction to the two
notes, which explicitly use the poset and unary-generated hypotheses.

## 1. Independent reconstruction of the star shape

Put

```text
K_Q=ind Fac(I),                    X_Q=ind A-K_Q,
```

where `I` is an additive injective generator.  Let `cl_Q` denote the
relative closure on `X_Q`, and orient its unary dependency order by

```text
y<=x  iff  y belongs to cl_Q({x}).
```

### 1.1 Projective covers force roots

Let `y in X_Q` be nonprojective and take its projective cover

```text
P(y) ->> y.
```

No indecomposability of `P(y)` is needed.  Decompose it into indecomposable
projectives and let `F` be the set of those summand types which lie outside
`K_Q`.  The set `F` is nonempty: if every summand lay in `K_Q`, quotient
closure of `K_Q` would put `y` in `K_Q`.  The cover gives

```text
y in Fac(K_Q union F),
```

and hence `y in cl_Q(F)`.  For a closure operator generated entirely by
unary implications,

```text
cl_Q(F)=union_(x in F) cl_Q({x}).
```

Thus some projective outsider `P` satisfies `y<P`.

A projective outsider cannot lie below a distinct outsider.  Indeed an
epimorphism from a finite sum of core objects and copies of that outsider
onto the projective splits.  Krull--Schmidt would make the projective a
summand of the source, which is impossible unless it is already a core
object or isomorphic to the chosen outsider.

Now suppose `x>y` and `x` were nonprojective.  The preceding cover argument
would give a projective outsider `P>x`, producing a forbidden three-element
chain `P>x>y`.  Hence every strict relation has a projective outsider at its
top and a nonprojective outsider at its bottom.

### 1.2 The defect top gives a unique root

First observe the exact trace equality

```text
Tr_(K_Q)(y)=Tr_I(y).                                    (1.1)
```

Every member of `K_Q` is a quotient of a finite sum of copies of `I`.
Composing such a quotient map with any map into `y` shows that its image is
already an image of a map from a sum of copies of `I`; the reverse inclusion
is immediate because `I` belongs to the core.

Let `t_I(y)` be the image of `Tr_I(y)` in `top(y)` and put

```text
V_Q(y)=top(y)/t_I(y).
```

For an outsider this module is nonzero.  Otherwise
`Tr_I(y)+rad(y)=y`, and Nakayama gives `Tr_I(y)=y`, contrary to
`y notin K_Q`.

For the primitive projective `P_v=e_vA`, the image of `Tr_(P_v)(y)` in
`top(y)` is exactly the full `S_v`-isotypic block: maps
`e_vA -> y` correspond to elements of `y e_v`.  Using (1.1) and Nakayama
therefore gives, for `P_v` distinct from `y`,

```text
y in cl_Q({P_v})
iff V_Q(y) is nonzero and S_v-isotypic.                 (1.2)
```

A nonzero semisimple module cannot be isotypic for two different simple
types.  Since `A` is basic, (1.2) permits at most one projective outsider
above `y`.  The cover argument supplied at least one.  Thus every
nonprojective outsider is a leaf below exactly one projective root.

An indecomposable projective belongs to `K_Q` exactly when it is injective:
an epimorphism from a sum of injectives onto it splits, and the converse is
immediate.  If `s` is the number of simple modules and `e` the number of
indecomposable projective-injectives, the Q forest therefore has

```text
p=s-e
```

roots.  Applying the dual argument to `A^op` gives an S star forest rooted
at its nonprojective injective outsiders, with the same root count `p`.
This independently proves the structural statement used in both notes.

The same split-cover argument also verifies the intrinsic isolate statement
from the 04:34 note.  Under unary generation, a Q outsider is maximal in the
dependency poset exactly when its co-singleton is quotient-closed, and this
happens exactly when it is projective.  It is isolated precisely when its
singleton extension of `K_Q` is closed as well.  Dually one obtains the
injective S characterization.

## 2. Six-point coefficient check

If the root degrees are `d_1,...,d_p`, then

```text
d_i>=0,              p+sum_i d_i=6.
```

The order-ideal polynomial of one star is

```text
F_d(q)=(1+q)^d+q^(d+1),
```

because an ideal omitting the root contains an arbitrary set of leaves,
whereas an ideal containing the root contains the whole star.  Hence the
forest polynomial is the product of these factors.  If
`z=#{i:d_i=0}`, its singleton coefficient is

```text
a_1=(6-p)+z.                                            (2.1)
```

I independently expanded every partition of `6-p` into at most `p`
positive parts, padded by zeros.  The complete `(p,z,a_2)` list is

```text
p=1:  (5)             -> (z,a2)=(0,10)
p=2:  (4,0)           -> (1,10)
      (3,1),(2,2)     -> (0,7),(0,6)
p=3:  (3,0,0)         -> (2,10)
      (2,1,0)         -> (1,7)
      (1,1,1)         -> (0,6)
p=4:  (2,0,0,0)       -> (3,10)
      (1,1,0,0)       -> (2,8)
p=5:  (1,0,0,0,0)     -> (4,11)
p=6:  (0,0,0,0,0,0)   -> (6,15).
```

For fixed `p`, different isolate counts have disjoint `a_2` values.  Thus
`(p,a_2)` determines `z`, and (2.1) determines `a_1`.  All eleven rows and
their full profiles agree with the permanent certificate.

## 3. Independent check of the logarithmic moment criterion

Reverse a star factor by setting

```text
G_d(t)=t^(d+1)F_d(t^(-1))=1+t(1+t)^d.
```

A direct formal expansion, not using the experiment, gives

```text
log G_d(t)
 = t
 + (d-1/2)t^2
 + ((d^2-3d)/2+1/3)t^3
 + ((d^3-9d^2+11d)/6-1/4)t^4
 + O(t^5).                                               (3.1)
```

For `S_j=sum_i d_i^j`, summing (3.1) over the roots yields

```text
[t]   log G = p,
[t^2] log G = S_1-p/2,
[t^3] log G = (S_2-3S_1)/2+p/3,
[t^4] log G = (S_3-9S_2+11S_1)/6-p/4.                  (3.2)
```

Formal logarithm is a bijection on truncated series with constant term one.
For two forests on the same `r` vertices, `S_1=r-p`.  Consequently equality
of coefficients in coranks `0,...,4` is equivalent to

```text
p=p',                 S_2=S'_2,                 S_3=S'_3.
```

This verifies that no moment or constant was omitted in the 04:34 note.

## 4. Independent finite enumeration and the sharp wall

I reran the permanent verifier

```text
bash tools/uv-run python \
  experiments/op-invariance/faithful_coordinate_isolate_audit.py
```

and obtained its recorded summary exactly.  SHA-256 hashes of both generated
outputs were unchanged before and after the run.

I then used a separate enumeration which did not import the permanent
script.  For each `(r,p)` it enumerated every weakly increasing tuple

```text
0<=d_1<=...<=d_p,                 sum_i d_i=r-p,
```

expanded the integer polynomial `product_i F_(d_i)`, and grouped the tuples
by the last five coefficients.  It inspected all `1,211` degree multisets
with `r<=17` and found no group with two different isolate counts.  At
`r=18` it inspected all `385` degree multisets and found exactly one such
collision:

```text
(0,3,4,7)                 and                 (1,1,6,6).
```

Their power sums are

```text
                          S1   S2   S3    S4
(0,3,4,7)                 14   74  434  2738
(1,1,6,6)                 14   74  434  2594,
```

and their exact profiles are

```text
[1,15,105,455,1366,3016,5082,6710,7096,6136,
 4425,2703,1407,622,234,76,20,4,1],

[1,14,93,390,1158,2586,4499,6228,6946,6286,
 4639,2812,1422,616,234,76,20,4,1].
```

Thus the common reversed prefix is `[1,4,20,76,234]`, the isolate counts
are one and zero, and the singleton coefficients are fifteen and fourteen.

I also checked the permanent script's stated stopping count `1,281`.  The
independent total through `r=17` is `1,211`; at `r=18` there are respectively
`1,9,27` degree multisets for `p=1,2,3`; and in the script's documented
descending-partition order the second member of the collision is the 33rd
`p=4` tuple.  Hence

```text
1211+1+9+27+33=1281.
```

The computational claim and its minimality scope therefore pass exactly.
The collision is only an abstract star-forest obstruction, not an algebra
counterexample.

The certificate's separate GF(2) controls also reran unchanged: 23 distinct
algebras, six unary two-level cases on both sides, and the recorded endpoint,
isolate, and star-parent assertions all pass.  Those controls are not used
to extrapolate the class theorem.

## 5. Corank-four localization and the OP corollary

Let `n(B)=|ind B|`, and let `f_Q(B,k)` be the faithful Q coefficient at
absolute rank `k`.  The annihilator decomposition gives

```text
[q^k]R_Q(B;q)=sum_(J ideal B) f_Q(B/J,k),               (5.1)
```

and dually on S.  Assume ordinary Q/S equality through corank four for every
factor algebra.  Induction on `dim B` in (5.1) gives

```text
f_Q(B,k)=f_S(B,k)                   for k>=n(B)-4.       (5.2)
```

Indeed, after subtracting the `J=0` term, every proper factor `C=B/J` either
has `n(C)<k`, so both coefficients vanish, or satisfies

```text
0<=n(C)-k<=n(B)-k<=4,
```

so its faithful coefficient is already matched by induction.  The scope is
closed under factors: a factor of a basic representation-finite algebra is
again basic and representation-finite over the same algebraically closed
field.

For six outsiders, Ringel gives a common faithful-core size
`m=n-6`.  Equation (5.2) therefore matches relative levels

```text
j=2,3,4,5,6.
```

The level-zero coefficient is the unique core and equals one.  The star
table matches the remaining level-one coefficient, proving the full
six-outsider faithful identity under the hypotheses.

More generally, for `r<=17`, (5.2) matches the five relative top-corank
coefficients.  The moment criterion and the exact finite rigidity result
then match `z`, and `a_1=(r-p)+z` proves FL1.  No uncontrolled middle
coefficient for `7<=r<=17` is claimed.

Finally suppose every factor `B=A/J` has at most six outsiders and that each
factor with six outsiders satisfies the unary two-level hypotheses on both
sides.  If `r(B)<=5`, the corank-to-global theorem with `c=4` gives the
entire faithful identity of `B`; if `r(B)=6`, the preceding theorem does.
Thus every summand in the annihilator decompositions

```text
R_Q(A;q)=sum_J F_Q(A/J;q),
R_S(A;q)=sum_J F_S(A/J;q)
```

matches, proving OP for `A`.  This is the stated factor-hereditary corollary
and uses only the completed corank-four theorem plus the star lemma; it does
not assume the full faithful identity.

## Proposed ledger changes

None.
