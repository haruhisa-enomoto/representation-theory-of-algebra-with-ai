# Tate groups of cyclic induction and the obstruction to repair by shifts

Date: 2026-09-26T07:15:49+09:00
Agent: codex
Status: proved/agent, using the checked cyclic construction and classical stable Serre duality
Scope: finite right modules over finite-dimensional algebras over any field

## The question and the result

The three-fold construction used in
[Claim 4's scalar-center reduction](2026-09-26-065415-scalar-center-reduction-and-the-central-thickening-boundary.md)
supplies a self-injective host and a fully self-orthogonal induced module.
Its Nakayama functor rotates the three copies. One direction of mixed Ext
vanishes already in the audited construction. The question here is whether
that vanishing, or separate syzygy shifts of the cyclic copies, supplies
a fully self-orthogonal Nakayama orbit.

The complete calculation answers this exactly. For any r>=3, the cyclic
induction has stable maps only on its diagonal and one neighboring
diagonal, in every integer degree. The neighboring groups are the shifted
duals of the diagonal groups. In particular, the backward mixed vanishing
used by Marczinzik holds in all Tate degrees, not only nonnegative ones.
This assertion needs full regular orthogonality of the input modules,
but not their self-orthogonality.

For a full Auslander--Reiten input M, the full cyclic orbit can be made
self-orthogonal by separately shifting its members if and only if

```text
Tor_n^A(M,M*)=0 for every n>=1,
M*=Hom_A(M,A).                                         (1)
```

When (1) holds, the unshifted orbit already works. Thus arbitrary choices
of syzygies and cosyzygies do not remove the existing mixed-Tor requirement
for this construction. Condition (1) is also exactly the requirement for
the ordinary symmetric induction to be self-orthogonal, as established in
[homological-implications:128](../../homological-implications/CLAIMS.md#128-resolution-support-and-the-common-mixed-tor-obstruction).
Its vanishing for a general full ARC input remains unproved.

## Conventions and the complete stable-Hom formula

Let A be a finite-dimensional k-algebra and r>=3. Put Gamma=T_r(A), with
diagonal A-corners indexed cyclically by i in Z/r, copies of DA in
corners (i,i+1), and every product of two off-diagonal terms zero. Set

```text
F_i(M)=M tensor_A e_i Gamma.
```

These are ordinary finite right Gamma-modules. Their components are M
at i, M tensor_A DA at i+1, and zero elsewhere. The Frobenius pairing
of the cyclic construction gives

```text
nu_Gamma F_i(M) ~= F_(i-1)(M).                          (2)
```

Here nu_Gamma=D Hom_Gamma(-,Gamma). Its stable category has suspension
[1]=Omega_Gamma^(-1) and Serre functor Omega_Gamma nu_Gamma. Write

```text
T^n(U,V)=Hom_st-Gamma(U,V[n]), n in Z.
```

For n>0 this is ordinary Ext_Gamma^n(U,V). On A, underline Hom means
ordinary Hom modulo maps through finite projectives; no triangulated
structure on the stable category of A is being assumed.

Suppose M and N satisfy

```text
Ext_A^j(M,A)=Ext_A^j(N,A)=0 for every j>0.              (3)
```

Define the following diagonal groups, independently of i:

```text
H^n(M,N) = Ext_A^n(M,N)                         if n>0,
H^0(M,N) = underline Hom_A(M,N),
H^(-a)(M,N) = underline Hom_A(M,Omega_A^a N)     if a>=1.
```

Then the complete profile is

```text
T^n(F_i M,F_j N) =
    H^n(M,N)                 if j=i,
    D H^(-n-1)(N,M)          if j=i-1,
    0                        otherwise,               (4)
```

for every integer n. The equalities denote natural vector-space
isomorphisms. In particular all composites of two neighboring-diagonal
stable morphisms are zero: their target is two corners behind their
source, which is outside both allowed diagonals when r>=3. We do not
assert formality of an endomorphism dg algebra or vanishing of its higher
operations.

### Positive degrees and the stable degree-zero diagonal

Duality gives

```text
D Tor_j^A(M,DA)=Ext_A^j(M,A).
```

Thus under (3), F_i sends a projective resolution of M to a projective
resolution of F_i M. Adjunction gives

```text
Ext_Gamma^n(F_i M,Z)=Ext_A^n(M,Z e_i), n>=0.            (5)
```

Taking Z=F_j N proves the positive part of (4) on the diagonal and
the vanishing off both allowed diagonals. Equation (5) also gives the
ordinary degree-zero identification Hom_Gamma(F_i M,F_i N)=Hom_A(M,N).

This identification preserves the projective-factor ideals. To check
the nontrivial direction, a map through a Gamma-projective can be
decomposed into maps through the block projectives e_j Gamma. A map
F_i M->e_j Gamma is zero unless j=i or j=i-1, by its e_i component.
If j=i-1, every map e_j Gamma->F_i N is zero, since (F_i N)e_(i-1)=0;
this uses r>=3. The only remaining factors pass through e_i Gamma,
and (5) identifies them with factors through A. Conversely every
A-projective factor induces to a Gamma-projective factor. Therefore

```text
underline Hom_Gamma(F_i M,F_i N)
    ~= underline Hom_A(M,N).                          (6)
```

The same argument works with any target in place of N at this step.

### Negative diagonal degrees

All syzygies of N again satisfy regular orthogonality. Induction sends
their projective short exact sequences to exact sequences with
Gamma-projective middle terms. Consequently

```text
Omega_Gamma^a F_i N ~= F_i(Omega_A^a N)
```

in the stable category, for every a>=1. This is enough for the argument;
no unproved exactness of F_i on all A-modules is required. Equation (6)
now gives the negative diagonal part of (4).

### Serre duality and both off-diagonal assertions

Stable Serre duality and (2) give, for every integer n,

```text
D T^n(F_i M,F_j N)
    ~= T^(-n-1)(F_j N,F_(i-1) M).                    (7)
```

When j=i-1 the right side is diagonal, proving the neighboring formula
in (4), including its degree-zero and negative-degree endpoints.

For n<0 the exponent -n-1 on the right side is nonnegative. If j is
neither i nor i-1, the e_j component of F_(i-1)M is zero. The already
proved nonnegative-degree vanishing makes the right side zero. This
proves the remaining cases of (4).

For r=3, equation (4) in particular gives

```text
T^n(nu_Gamma F_i M,F_i N)=0 for every n in Z.          (8)
```

The opposite direction is the neighboring diagonal and generally has
nonzero groups. Equation (8) is not mutual orthogonality.

## The negative diagonal is actual mixed Tor

There is an elementary identity valid even without (3). For any finite
right A-modules M,N, put M*=Hom_A(M,A), a left A-module. Then

```text
Tor_n^A(N,M*) ~= underline Hom_A(M,Omega_A^(n+1) N),
                    n>=1.                            (9)
```

Indeed, let P_bullet->N be a projective resolution. The evaluation
identifications

```text
P_j tensor_A M* ~= Hom_A(M,P_j)
```

commute with the differentials. In positive homological degree n, the
cycles of the complex on the right are maps M->Omega_A^(n+1)N. Its
boundaries are maps that factor through the projective cover used in the
next resolution term. This is precisely the whole ideal of maps through
finite projectives: any map from a projective Q to Omega_A^(n+1)N lifts
through that cover. Their quotient is (9).

Degree zero does not satisfy the same formula. Its correct statement is
the evaluation exact sequence

```text
0 -> underline Hom_A(M,Omega_A N)
  -> N tensor_A M* -> Hom_A(M,N)
  -> underline Hom_A(M,N) -> 0.                       (10)
```

To see the first term, use P_1->P_0->N->0 in the same complex.
The kernel of the induced evaluation map consists of maps M->Omega N
modulo those factoring through P_1, hence modulo all projectives.
The image consists exactly of maps through projectives, proving the
last two terms. No Gorenstein-projectivity assumption is needed in
(9)--(10); the corresponding complete-resolution interpretation in
homological-implications:128 uses that stronger assumption.

Combining (4) and (9) gives, for n>=1,

```text
T^n(F_i M,F_(i-1) N) ~= D Tor_n^A(M,N*).              (11)
```

This also follows directly from (5), because
(F_(i-1)N)e_i=N tensor_A DA=D(N*). The two calculations agree on
the side of the dual module, the neighboring corner, and the shift
by one in (9).

## Independent shifts cannot remove a positive mixed group

Now suppose M satisfies the full ARC hypothesis

```text
Ext_A^{>0}(M,M direct_sum A)=0.                        (12)
```

For integers a_i, consider the finite stable object

```text
Y_a=direct_sum_(i in Z/r) F_i(M)[a_i].
```

Every summand has an ordinary finite-module representative, since Gamma
is self-injective. Here self-orthogonal, or presilting, means that
Hom_st-Gamma(Y_a,Y_a[d])=0 for every d>0.

The following are equivalent:

1. Y_a is presilting for some integers a_i.
2. Tor_n^A(M,M*)=0 for every n>=1.
3. The unshifted direct sum Y_0 is presilting.

For 1=>2, suppose instead that Tor_n^A(M,M*) is nonzero for some n>=1.
By (11), each neighboring pair has a nonzero degree-n group. After
the shifts this group occurs in degree

```text
d_i=n+a_i-a_(i-1).                                    (13)
```

Summing around the cycle gives sum_i d_i=rn>0. At least one d_i
is positive, contradicting presilting. This argument allows arbitrary
positive or negative shifts and does not assume bounded support of the
mixed Tor groups.

For 2=>3, the positive diagonal groups vanish by (12), the positive
neighboring groups vanish by (11), and every other group vanishes by
(4). Finally 3=>1 takes all a_i=0.

Thus changing the number of corners, choosing different syzygy levels
on them, or adding projective summands does not improve the existence
criterion for this orbit completion.

## Relation to the symmetric completion and the open campaign

The right-module form of the already audited symmetric induction formula
is

```text
Z=M tensor_A T(A),
Ext_T(A)^n(Z,Z) ~= Ext_A^n(M,M) direct_sum D Tor_n^A(M,M*),
                         n>=1.                       (14)
```

Under (12), a nonprojective M remains nonprojective after induction.
Thus (1) is also exactly the condition needed to produce a nonprojective
fully self-orthogonal module over the symmetric algebra T(A). The new
shift calculation shows that separately moving the cyclic summands
does not bypass the condition in (14).

No positive mixed-Tor vanishing for a hypothetical full ARC obstruction
has been established. Nor does this note prove that such a group must
be nonzero. The exact profile (4) exposes the missing negative self-maps
of M rather than excluding them. The infinite-grade/support-equality
problem of the Auslander--Gorenstein campaign remains unresolved.

## Source and proof scope

- The cyclic Frobenius pairing, induction comparison, and orientation of
  nu in (2) are those audited in
  [homological-implications:181](../../homological-implications/notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md),
  with the r>=3 version in
  [its quantitative companion](../../homological-implications/notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md).
- Stable Serre duality has the right-module convention checked in Alex
  Dugas, *Torsion pairs and simple-minded systems in triangulated
  categories*, arXiv:1207.7338v3, local
  `references/items/arxiv/1207.7338v3/source/arxiv-source.tex`:
  the arbitrary-field and right-module conventions precede Section 2,
  and line 207 identifies the stable Serre functor as Nakayama followed
  by Omega. Basicness is immaterial by Morita equivalence. The more
  restrictive assumptions introduced in Section 5 are not used.
- Formula (14) and the ordinary symmetric pushdown are already proved
  in the [cyclic-completion audit](../../homological-implications/notes/2026-09-10-170058-cyclic-symmetric-completion-retains-the-mixed-tor.md).
  Its displayed formulas use left modules; passage to the opposite
  algebra gives exactly (14).
- The full Tate profile, the elementary generality of (9)--(10), and
  the cycle-sum obstruction (13) are proved in this note. These proofs
  have been checked by their author, not independently or by the owner.
  No publication-novelty claim is made.

## Canonical implications

Record the all-degree cyclic profile and the exact criterion for shifted
orbit completion as a reusable claim. It strengthens the diagnosis of
the attempted symmetric completion without asserting a universal
reduction from ARC to symmetric Tachikawa II. Retain the full campaign
as active and open. No computation data files were produced.
