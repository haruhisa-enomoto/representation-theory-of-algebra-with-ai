# A-linear bar truncation and torsion boundary

Date: 2026-07-24T07:23:06+09:00
Agent: codex; proof attack supplied by internal agent
`resolution_torsion_orientation`, independently audited by internal agent
`audit_resolution_torsion`

## Outcome

Finite global dimension canonically crosses the existence part of Claim
32's `A`-linearity seam.  After fixing the split section `S -> A`, the
actual multiplication bar resolution has a bounded `A-S`-projective
truncation and a canonical comparison map to it.  The contraction of the
infinite tail still requires choices.

This finite replacement does not orient the Cartan determinant.  Its
projective multiplicity matrix is exactly `C(A)^(-1)`, so over `F_4` it
has the same permutation parity as `C(A)`.  Additive `K`-theory records
the inverse matrix; binary-complex torsion records an element of `K_1(A)`;
and the Cartan sign is an element of `K_1(Z)` or, equivalently, the
determinant character of the induced coordinate automorphism.  These are
different categorical levels.

The remaining target is an absolute sign-refined simple structure
comparing a noncanonical `A`-linear splitting of the bar tail with the
canonical `S`-linear extra-degeneracy contraction.  Standard resolution,
Waldhausen, determinant-functor, Grayson, and Whitehead formalisms do not
choose that comparison.

## The normalized relative bar resolution

Let `A` be split basic over a field, fix the primitive-idempotent section

```text
S=A/J=k^n -> A,
```

and use left modules.  The normalized relative bar resolution of the
left `A`, right `S` bimodule `S` has terms

```text
Bar_r=A tensor_S J^(tensor_S r),       r>=0.
```

Its differential is induced by the actual multiplication in `A`.  In bar
notation,

```text
d(a|x_1|...|x_r)
 =a x_1|x_2|...|x_r
  +sum_(t=1)^(r-1)(-1)^t
       a|x_1|...|x_t x_(t+1)|...|x_r.
```

It is an exact augmented complex.  Put

```text
R_ij=dim_k e_i J e_j.
```

Then, with the campaign's row-simple/column-projective convention,

```text
Bar_r e_j
 ~= direct_sum_i (Ae_i)^((R^r)_ij).                 (1)
```

Define

```text
Omega_bar^r(S)=im(d_r:Bar_r -> Bar_(r-1)).
```

The right `S` action decomposes every syzygy into its simple columns.

## Finite global dimension gives the truncation

Assume `gldim A=D<infinity` and choose `N>=D`.  Columnwise,
`Omega_bar^N(S)e_j` is the `N`th syzygy of `S_j`, so it is projective.
Hence

```text
Q^N:
0 -> Omega_bar^N(S) -> Bar_(N-1) -> ... -> Bar_0
  -> S -> 0                                           (2)
```

is a bounded `A-S`-linear projective resolution.

Relative to the fixed bar construction and `N`, there is a canonical
augmented chain map

```text
pi_N:Bar -> Q^N                                      (3)
```

which is the identity below degree `N`, is

```text
(pi_N)_N=d_N:Bar_N -> Omega_bar^N(S)
```

in degree `N`, and is zero above degree `N`.

Its kernel is the exact tail

```text
... -> Bar_(N+2) -> Bar_(N+1)
    -> Omega_bar^(N+1)(S) -> 0.                     (4)
```

The target of `Bar_N -> Omega_bar^N(S)` is projective, so that
epimorphism splits `A`-linearly.  Its kernel
`Omega_bar^(N+1)(S)` is projective.  Inductively, all later short exact
sequences split.  Choosing the splittings columnwise makes them
`A-S`-linear, so (4) is contractible and (3) is a chain-homotopy
equivalence.

The map (3) is canonical only after fixing the section, bar model, and
truncation degree.  The tail contraction and its splittings are not
canonical.  When `D=0`, `A=S` and the augmentation already gives the
finite resolution.

This sharpens Claim 32: finite global dimension automatically supplies
both an `A`-linear finite replacement and an `A`-linear comparison from
the multiplication bar.  The missing sign is not their existence.

## The truncation has Euler matrix `C^(-1)`

Let `T_N` be the projective multiplicity matrix of the top syzygy:

```text
Omega_bar^N(S)e_j
 ~= direct_sum_i (Ae_i)^((T_N)_ij).
```

The alternating multiplicity matrix of (2) is

```text
H_N=sum_(r=0)^(N-1)(-1)^r R^r+(-1)^N T_N.           (5)
```

Taking composition multiplicities in the exact resolution gives

```text
I=C(A) H_N,
H_N=C(A)^(-1),
det H_N=det C(A).                                   (6)
```

The last equality uses `det C(A)=+-1`.

This also holds at the `K`-spectrum level.  Let

```text
p,s:K(k)^n -> K(Perf A)
```

be the projective and simple functors.  Tensoring (2) on the right with a
variable finite-dimensional `S`-module and applying Waldhausen additivity
gives

```text
s ~= p H_N.                                         (7)
```

The projective composition filtrations give

```text
p ~= s C(A).                                        (8)
```

Thus the paired loop has two determinant factors

```text
det H_N det C(A)=(det C(A))^2=1.                    (9)
```

A coherent nullhomotopy of the composite proves the squared tautology
unless one of the two comparisons is separately oriented.

## The `F_4` detector remains odd

Take `k=F_4` and choose a generator of

```text
K_1(F_4)=F_4^x=F_3.
```

On `K_1(F_4)^n=F_3^n`, the maps (7) and (8) reduce to `H_N` and
`C(A)` modulo three.  Claim 29's permutation-sign formula gives

```text
sgn_perm(C(A))=det C(A),
sgn_perm(H_N)=det H_N=det C(A).                     (10)
```

The actual finite `A`-linear resolution therefore supplies the inverse
odd comparison when `det C(A)=-1`; it does not select the even component.

Exact additivity itself allows odd permutation parity.  In
`Vect_(F_4)`, the natural exact sequence

```text
0 -> Id -> Id direct-sum Id -> Id -> 0
```

has middle functor acting by multiplication by `2=-1` on
`K_1(F_4)=F_3`, which is an odd permutation.

## Three distinct torsion levels

### Additive bounded-complex `K`-theory

The Gillet--Waldhausen comparison identifies bounded projective complexes
with projectives at the level of `K`-theory.  The differential establishes
that (2) represents `S`; additivity then remembers the alternating term
matrix (5).  This is why the passage from Claim 32's split `S`-linear
pattern to an actual `A`-linear resolution is load-bearing for existence
but invisible in the final additive matrix.

Grayson's bounded-complex and comparison-category scope is recorded at

```text
references/items/arxiv/1310.8644v2/source/rkgr.tex,
lines 75--130.
```

The infinite bar resolution is not itself an object of that bounded
theory; the truncation (2) is required first.

### Binary-complex torsion

A Grayson binary acyclic complex compares two acyclic differentials on one
finite graded object.  Its class lies in

```text
K_1(Proj A)=K_1(A).
```

The exact presentation and length-one classes are stated at

```text
references/items/arxiv/1811.10954v2/source/ladders-arxiv4.tex,
lines 180--220.
```

For finite global dimension over `F_4`, resolution and devissage identify

```text
K_1(A) ~= K_1(F_4)^n.
```

An `A`-linear chain comparison produces an element of this coordinate
group.  The Cartan sign is instead

```text
[C(A)] in K_1(Z)={+1,-1},
```

or the determinant of the automorphism of `K_1(F_4)^n` comparing the
projective and simple coordinates.  There is no automatic map from the
first datum to the second.

### Absolute and Whitehead torsion

The based two-term integral lattice cone of

```text
C:L_P -> L_S
```

has absolute torsion

```text
tau_C=det C in K_1(Z).
```

Classical simple homotopy passes to

```text
Wh(1)=K_1(Z)/{+1,-1}=0,
```

so it removes both possible Cartan signs.  Ranicki's absolute torsion
formalism distinguishes the `K_1`-valued torsion from its reduced quotient
and includes cell-interchange sign terms:

```text
Andrew Ranicki,
The algebraic theory of torsion I. Foundations,
Lecture Notes in Mathematics 1126 (1985), 199--237,
Introduction and Sections 3--4.
```

Saying that a comparison is simple only after the Whitehead quotient is
therefore too weak.  An absolutely oriented-simple comparison would
require additional structure; if its torsion is identified with `tau_C`,
its triviality is exactly the conjecture.

## Stabilization shows the ordinary `K_1(A)` ambiguity

Let `Q -> S` be a bounded projective resolution and let `u:P->P` be a
projective automorphism.  In two adjacent positive degrees form

```text
E(u): 0 -> P --u--> P -> 0.
```

Then

```text
Q'=Q direct-sum E(u)
```

is another bounded resolution with the same augmentation, top maps, Euler
matrix, and Cartan parity.  The projection `Q'->Q` is a finite
chain-homotopy equivalence whose relative torsion changes by
`[u]^(+-1)`.  After stabilization, every class of `K_1(A)` occurs in this
way.

This does not say that stabilization changes the fixed Cartan comparison.
It does not.  Nor does `Q'` preserve the literal canonical truncation,
minimality, or a prescribed cell list.  The conclusion is narrower:
ordinary stabilization-invariant resolution and torsion formalisms cannot
identify their `K_1(A)` class with the absolute Cartan orientation.
A stronger construction normalized to the literal bar cells is not ruled
out.

## The remaining simple-structure problem

The cone of (3) contains the infinite bar tail, so classical finite
Reidemeister torsion is not directly defined for `Bar -> Q^N`.  Choosing
the finite model equips the bar resolution with a finite structure, but
its `A`-linear tail contraction depends on the splittings in (4).

After forgetting to `S`, the simplicial bar construction has a canonical
extra-degeneracy contraction.  That contraction is only `S`-linear.
Finite global dimension supplies `A`-linear splittings, but no standard
formalism compares them to the semisimple contraction with an absolute
sign refinement.

The remaining target must simultaneously provide:

1. the bounded `A`-projective domination supplied above;
2. a comparison of its `A`-linear tail contraction with the canonical
   `S`-linear extra degeneracy;
3. compatibility with the labelled projective-cover maps `P_i->S_i`;
4. absolute control of cell-interchange and contractible-stabilization
   signs; and
5. a proof that the resulting automorphism of the relative top exterior
   line of `K_1(F_4)^n` is even.

Items 1 and the existence part of 2 are automatic.  Item 5 is

```text
det C(A)=+1.
```

No absolute compatible simple structure was constructed here.

## Verification

The identities `C H=H C=I`, determinant characters, and exact
permutation parities on `F_3^n` were checked for Happel's algebra, the
cyclic Nakayama example, and Claim 12's formal table by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  resolution-torsion-orientation/verify_boundaries.py
```

The script also checks that multiplication by `2` on `F_3` is odd.  The
bar-truncation theorem and stabilization distinction are direct
homological-algebra arguments independently audited at the stated scope.

## Canonical implications

- Add Claim 35.
- Refine Claim 32's boundary: finite global dimension automatically
  supplies the actual bounded `A`-linear bar truncation and comparison.
- Ordinary additive and chain-torsion theories stop at `C^(-1)`,
  `K_1(A)`, or a Whitehead quotient; none is the absolute Cartan lattice
  orientation.
- The surviving finite-field/torsion route is an absolute compatible
  simple structure comparing the noncanonical `A`-linear tail splitting
  with the canonical `S`-linear bar contraction.
