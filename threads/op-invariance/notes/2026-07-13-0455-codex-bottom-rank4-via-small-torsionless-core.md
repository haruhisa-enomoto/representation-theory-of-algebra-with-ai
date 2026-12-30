Date: 2026-07-13 04:55 JST
Agent: codex
Type: proof

# Bottom rank four from annihilator induction and the three-object torsionless-core classification

## 0. Outcome

Let `A` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field, and use right modules.  Then

```text
[q^4] R_Q(A;q) = [q^4] R_S(A;q).                         (BR4)
```

This proof does **not** use the corank-four theorem.  It uses:

1. the already audited bottom-rank identities in ranks `0,1,2,3`;
2. the annihilator decomposition into faithful cells;
3. Ringel's equality of the numbers of indecomposable torsionless and
   co-torsionless modules;
4. hereditary-Dynkin OP, in the exact algebraically closed scope of ORT.

The new ingredient is a small-core classification.  If the common faithful
core has fewer than four objects, every connected case is hereditary or
Nakayama except one possible shape: two simples and exactly one
nonprojective indecomposable torsionless module.  In that shape the Gabriel
quiver is either Nakayama or a one-loop/one-arrow lollipop.  A loop joined to
a two-cycle would have a six-dimensional band quotient, contradicting
representation-finiteness.  The two lollipop relation variants have a
direct-sum-safe faithful singleton count `2=2`.

Thus rank four does not require the old ninety-percent Loewy typology.  The
straight/staggered packets are distributed among annihilator strata; only an
annihilator-zero four-set could survive the induction, and its torsionless
core is too small to support an unclassified junction.

## 1. Strong annihilator induction

Write

```text
c_Q^4(B) = [q^4]R_Q(B;q),       f_Q^4(B) = [q^4]F_Q(B;q),
```

and similarly on the S side.  The audited localization theorem gives, at
this one absolute rank,

```text
c_Q^4(B) = sum_(I two-sided ideal of B) f_Q^4(B/I),
c_S^4(B) = sum_(I two-sided ideal of B) f_S^4(B/I).       (1.1)
```

Every closed subcategory occurs exactly once, over the quotient by its
annihilator.  There is no change of grading in (1.1).

We prove simultaneously, by induction on `dim_k B`, that

```text
c_Q^4(B)=c_S^4(B),              f_Q^4(B)=f_S^4(B).        (1.2)
```

For every nonzero ideal `I`, the factor `B/I` has smaller algebra dimension;
it remains representation-finite because its modules inflate fully
faithfully into `mod B`.  Hence the induction hypothesis in (1.1) gives

```text
c_Q^4(B)-c_S^4(B) = f_Q^4(B)-f_S^4(B).                   (1.3)
```

This is the precise noncircular faithful reduction.  We will prove that the
right side of (1.3) vanishes.  Once it does, the first equality in (1.2)
follows; substituting it back into (1.1) gives the second equality as well.

### Disconnected algebras

Suppose first that `B=B_1 x ... x B_s`, with `s>1`.  Quotient- and
submodule-closed subcategories split componentwise, so

```text
R_Q(B;q)=product_i R_Q(B_i;q),
R_S(B;q)=product_i R_S(B_i;q).                             (1.4)
```

Every `B_i` has smaller algebra dimension.  In the coefficient of `q^4`, a
factor contributes a rank between zero and four.  Contributions of rank
four agree by induction, and contributions of ranks zero through three
agree by the audited bottom-rank theorem.  Therefore the `q^4`
coefficients of the products in (1.4) agree.  Equation (1.1), together with
the faithful induction hypothesis on proper factors, then gives faithful
rank-four equality as well.  We may henceforth assume `B` connected.

## 2. Faithful cores and the only unresolved numerical case

Put

```text
K_Q = ind Fac_B(inj B),          K_S = ind Sub_B(proj B).
```

The faithful normal form says that these are the unique minimal faithful
Q- and S-closed subcategories.  Ringel's torsionless duality gives

```text
|K_Q|=|K_S|=:m.                                           (2.1)
```

Here `K_S` is exactly the set of indecomposable torsionless modules, while
`K_Q` is the set of indecomposable co-torsionless modules.

If `m>4`, there is no faithful closed four-set on either side.  If `m=4`,
the core itself is the unique faithful closed four-set on either side.
Thus only `m<=3` needs analysis.

Let `v` be the number of simple modules.  Since the indecomposable
projectives belong to `K_S`,

```text
v <= m <= 3.                                               (2.2)
```

Two elementary reductions dispose of nearly every case.

### Lemma 2.1 (`m=v` implies hereditary)

If all indecomposable torsionless modules are projective, every right ideal
of `B` is projective: it is a submodule of the regular projective and each
of its indecomposable summands is torsionless.  Hence `B` is hereditary.
In the connected representation-finite algebraically closed scope it is a
Dynkin path algebra, so its full OP identity is the ORT theorem.

### Lemma 2.2 (the one-simple case is Nakayama)

If `v=1`, the Gabriel quiver has at most one loop.  Two independent loops
would give a projective line of nonsplit length-two self-extensions of the
simple module.  Thus a connected basic one-simple representation-finite
algebra is

```text
k[x]/(x^L)
```

for some `L`: the one-loop path algebra is `k[x]`, and an admissible ideal
containing a power of `x` is generated by a power of `x`.  This algebra is
Nakayama (indeed self-injective).

Consequently, among connected algebras with `m<=3`, the only case not yet
covered by hereditary or one-simple Nakayama structure is

```text
v=2,       m=3.                                           (2.3)
```

In (2.3) there is exactly one nonprojective indecomposable torsionless
module.  Denote it by `T`.

## 3. Arrow ideals in the three-object torsionless core

We use two elementary facts repeatedly.

First, a representation-finite algebra over an algebraically closed field
has at most one Gabriel arrow for each ordered pair of vertices, loops
included.  If `dim Ext^1(S_i,S_j)>=2`, the nonsplit length-two extensions
with top `S_i` and socle `S_j` are parameterized by the infinite projective
space `P Ext^1(S_i,S_j)`.

Second, for a Gabriel arrow `alpha:i->j`, the cyclic right ideal
`alpha B` has simple top `S_j`: its top is generated by the nonzero class
of `alpha` modulo `alpha J`.  Therefore `alpha B` is indecomposable and
torsionless.  In the situation (2.3),

```text
alpha B is either P_j or T.                                (3.1)
```

If it is projective, the canonical projective-cover map

```text
P_j -> alpha B,       e_j |-> alpha
```

is an isomorphism.  A loop ideal `xB`, however, cannot be projective: it is
a proper submodule of `P_i J` with the same simple top as `P_i`.  Thus every
loop ideal is isomorphic to `T`, and its loop vertex is determined by
`top T`.

It follows immediately that there cannot be loops at both vertices.  If
there is no loop, the connected two-vertex quiver is either one arrow or an
oriented two-cycle.  In both cases every vertex has at most one outgoing
arrow, so every indecomposable projective is uniserial: `B` is Nakayama.

It remains to analyze one loop.  Let

```text
x:1->1
```

be the loop.  Connectivity supplies at least one arrow between `1` and
`2`.  Section 4 excludes arrows in both directions.  With only one
connecting arrow, Section 5 gives the two lollipops.

## 4. The loop-plus-two-cycle shape has a band quotient

Assume for contradiction that the Gabriel quiver contains

```text
x:1->1,       a:1->2,       b:2->1.                     (4.1)
```

By (3.1), `xB=T`.  The ideal `aB` has top `S_2`, different from `top T`,
so `aB=P_2`.  Hence left multiplication by `a` embeds `P_2` into `P_1`.
The ideal `bB` has top `S_1`.  It cannot be `P_1`: otherwise `P_2` embeds
properly in `P_1` and `P_1` embeds properly in `P_2`, giving simultaneously
`length P_2<length P_1<length P_2`.  Therefore

```text
bB=T.
```

Restricting the injection `P_2 -> P_1` to `bB` gives

```text
abB isomorphic to bB isomorphic to T isomorphic to xB.    (4.2)
```

In particular `ab` is nonzero.

Let `J=rad B`, and let `H` be the two-sided ideal generated by

```text
J^3,       x^2,       xa,       bx,       ba.             (4.3)
```

We claim `ab` survives in `B/H`.  If not, then after taking the
`e_1(-)e_1` component modulo `J^3`, the only other length-two path parallel
to `ab` is `x^2`, so

```text
ab-c x^2 in J^3
```

for some `c in k`.  Every path of length at least three from vertex `1`
back to vertex `1` starts either with `x`, or with `ab`.  Hence

```text
e_1 J^3 e_1 subset x J^2 + ab J.
```

We may write

```text
ab = c x^2 + x r + ab s,       r in J^2, s in J.
```

Since `1-s` is a unit,

```text
ab(1-s)=x(cx+r)
```

implies `abB subset xB`.  The two modules have the same finite length by
(4.2), so they would be equal.  This is impossible: `abB subset P_1J^2`,
whereas the top generator `x` is not in `J^2`.  Thus `ab` survives.

The factor

```text
C=B/H
```

is therefore the six-dimensional bound-quiver algebra with basis

```text
e_1,e_2,x,a,b,ab
```

and relations

```text
x^2=xa=bx=ba=0,       rad(C)^3=0,       ab != 0.         (4.4)
```

It is representation-infinite.  Here is a self-contained certificate, so
no band-classification theorem is needed.  For every `lambda in k^x`, take
the left `C`-representation

```text
V_1=k^2=<e_1,e_2>,          V_2=k=<f>,
x(e_2)=e_1, x(e_1)=0,
a(e_2)=f,   a(e_1)=0,
b(f)=lambda e_1.                                      (4.5)
```

All relations in (4.4) hold.  An endomorphism commuting with `x` has
matrix

```text
[ c d ]
[ 0 c ]
```

at vertex `1`; compatibility with `a` forces the scalar at vertex `2` to
be `c`, and compatibility with `b` imposes no further condition.  Thus the
endomorphism ring is local, so (4.5) is indecomposable.  An isomorphism from
the `lambda` representation to the `mu` representation has `c!=0`, and the
`b` equation reads `c lambda=c mu`; hence `lambda=mu`.  Because an
algebraically closed field is infinite, these give infinitely many
pairwise nonisomorphic indecomposables.

Every `C`-module inflates to a `B`-module, preserving indecomposability and
isomorphism.  This contradicts representation-finiteness of `B`.  Therefore
the looped vertex cannot be joined to a two-cycle.

## 5. The remaining lollipops

There is exactly one connecting arrow.  Up to passage to the opposite
algebra, write it as

```text
a:1->2,       x:1->1.                                    (5.1)
```

We first show that no hidden loop nilpotency remains.  If `x^2` were
nonzero, then `x^2B` would be an indecomposable torsionless module with
simple top `S_1`.  It is neither projective (it is a proper submodule of
`P_1J`) nor isomorphic to `T=xB` (it is a proper submodule of the
finite-length module `xB`).  This contradicts uniqueness of `T`.  Hence

```text
x^2=0.                                                   (5.2)
```

The only possible path of length two is `xa`.  Thus there are exactly two
relation variants:

```text
L_0: x^2=xa=0,                 L_1: x^2=0 and xa!=0.      (5.3)
```

The opposite orientation gives the opposite algebras and will interchange
the Q/S tables below.

For completeness, here is a direct-sum-safe calculation of the faithful
singleton coefficient.  Write

```text
cl_Q^K(Z)=ind Fac(add(K_Q union Z))-K_Q,
cl_S^K(Z)=ind Sub(add(K_S union Z))-K_S.                  (5.4)
```

Thus (5.4) uses the trace of the whole direct sum, respectively the joint
kernel of all maps, not just single-module quotients or submodules.

### The dead path `L_0`

There are five indecomposables.  Denote the two simples by `S_1,S_2`, the
loop string by `X`, the arrow string by `A`, and the projective fork by
`P=P_1`.  Directly from the injective/projective strings,

```text
K_Q={X,A,S_1},                 K_S={P,S_2,S_1}.           (5.5)
```

Solving the two arrow-commutation equations for all Hom maps gives

```text
Q outsiders:  cl_Q^K(P)={P},       cl_Q^K(S_2)={S_2};
S outsiders:  cl_S^K(X)={X},       cl_S^K(A)={A}.         (5.6)
```

For example, on the Q side every indecomposable quotient of `P` is already
`P`, `X`, `A`, or `S_1`; the full trace from `K_Q+P` to `S_2` is zero.
The dual joint-kernel check gives the S line.  Hence both faithful
singleton counts are two.

### The live path `L_1`

The seven indecomposables, up to inversion of strings, are

```text
S_1, S_2, X=x, A=a, U=xa, W=x^(-1)a, P=a^(-1)xa.         (5.7)
```

Here `P=P_1` and `P_2=S_2`.  The faithful cores are

```text
K_Q={X,U,S_1},                 K_S={P,S_2,A}.             (5.8)
```

Using the standard string matrices (every displayed arrow map is `0` or
`1`), the full trace/joint-kernel calculation is

```text
Q:
cl_Q^K(P)   ={P,W,A},          cl_Q^K(W)={W,A},
cl_Q^K(A)   ={A},              cl_Q^K(S_2)={S_2};

S:
cl_S^K(X)   ={X,W,S_1},        cl_S^K(W)={W,S_1},
cl_S^K(S_1) ={S_1},            cl_S^K(U)={U}.             (5.9)
```

One can reproduce (5.9) without string terminology by assigning a
one-dimensional space to each occurrence in (5.7), writing identity maps
along its letters, and solving `f_t M(alpha)=N(alpha)f_s`.  Taking the span
of **all** resulting image maps gives the Q rows; intersecting the kernels
of **all** resulting maps gives the S rows.  In particular, the occurrence
of `W` in `cl_S^K(X)` is the cooperative embedding into a direct sum and is
not omitted.  All ranks are `0` or `1`, so the table is valid over every
field.

The singleton-closed outsiders are therefore

```text
Q: A,S_2,                       S: S_1,U.                 (5.10)
```

Again both faithful rank-four counts are two.  Passing to the opposite
algebra swaps the two calculations and preserves the equality.

This finishes the classification in (2.3).

## 6. Independent Nakayama calculation

For clarity, the proof does not rely on the under-documented archived
Nakayama assertion.  Let `N(i,l)` be the indecomposable uniserial module of
top `S_i` and length `l`, where `1<=l<=c_i=length P_i`.

A quotient-closed subcategory of a Nakayama algebra is exactly a choice of
an initial segment in every top chain:

```text
{N(i,1),...,N(i,a_i)},          0<=a_i<=c_i.              (6.1)
```

Necessity follows from the uniserial quotient chain.  Conversely, if an
indecomposable `Y` is a quotient of a direct sum of selected modules, the
epimorphism to `Y` has some component nonzero on the simple top of `Y`.
Nakayama's lemma makes that component itself epic, so `Y` is already a
quotient of one selected summand.  Thus (6.1) is safe for quotients of
direct sums.  Consequently

```text
R_Q(B;q)=product_i (1+q+...+q^(c_i)).                     (6.2)
```

Dually, if `d_j` is the length of the indecomposable injective with socle
`S_j`,

```text
R_S(B;q)=product_j (1+q+...+q^(d_j)).                     (6.3)
```

For every `l`, counting indecomposable modules of length exactly `l` by
their unique top and by their unique socle gives

```text
#{i:c_i>=l}=#{j:d_j>=l}.
```

Hence the multisets `{c_i}` and `{d_j}` agree, and (6.2)--(6.3) prove full
OP for Nakayama algebras.

## 7. Completion of the induction

Return to a connected `B` with `m<=3`.

- If `v=m`, Lemma 2.1 and hereditary-Dynkin OP give
  `c_Q^4(B)=c_S^4(B)`; (1.1) and the proper-factor induction then give
  `f_Q^4(B)=f_S^4(B)`.
- If `v=1`, Lemma 2.2 and Section 6 give the same conclusion.
- The only remaining numerical case is `v=2,m=3`.  Sections 3--5 show that
  it is either Nakayama, handled by Section 6, or one of the two lollipops,
  whose faithful rank-four count is `2=2` directly.

Together with the automatic cases `m>4` and `m=4`, this proves that the
right side of (1.3) is always zero.  Strong induction proves (BR4).

## 8. Hostile controls and scope

The proof routes the standard controls as follows.

| algebra | `n` | common core `m` | rank-four Q/S | proof gate |
|---|---:|---:|---:|---|
| hereditary `A3` fork | 6 | 3 | 5 / 5 | `m=v`, hereditary |
| hereditary outward `D4` | 12 | 4 | 23 / 23 | unique faithful four-core |
| lollipop `ax=x^3=0` | 7 | 4 | 4 / 4 | unique faithful four-core |
| crossing `ad=bc=0` | 13 | 7 | 51 / 51 | no faithful four-cell |
| `L_0` above | 5 | 3 | — | faithful rank four `2 / 2` |
| `L_1` above | 7 | 3 | — | faithful rank four `2 / 2` |

The first four exact ordinary counts are the already stored targeted table
in `2026-07-12-2323-codex-rank4-shallow-hammock-localization.md`; the core
sizes are in the permanent faithful-defect data.  They are controls, not
proof input.

Algebraic closedness is used in three places:

1. Gabriel arrow spaces are ordinary `k`-spaces and two arrows give an
   infinite projective line of extensions;
2. the explicit family (4.5) has infinitely many parameters;
3. hereditary representation-finite algebras are ordinary Dynkin path
   algebras in the ORT scope used here.

The Nakayama and lollipop calculations themselves are field-independent.
No arbitrary-field or valued-species extension is claimed.

## Proposed ledger changes

None without owner instruction.  After an independent proof audit, add:

- **Bottom rank-four theorem:** over an algebraically closed field,
  `[q^4]R_Q(A;q)=[q^4]R_S(A;q)` for every basic representation-finite
  finite-dimensional algebra; status `proved/agent`.
- Record the load-bearing new classification: a connected algebra with two
  simples and exactly one nonprojective indecomposable torsionless module is
  Nakayama or a one-loop/one-arrow square-zero lollipop; the forbidden
  loop-plus-two-cycle has the explicit band quotient (4.4)--(4.5).
- Record that the proof is independent of corank four and replaces the old
  incomplete straight/staggered rank-four typology by strong annihilator
  induction.
