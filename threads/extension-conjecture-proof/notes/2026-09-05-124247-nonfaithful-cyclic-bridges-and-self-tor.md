# Nonfaithful cyclic bridges and self-Tor of the final tail

Date: 2026-09-05T12:42:47+09:00
Agent: codex
Status: proved/agent

## A uniform theorem with arbitrary additional relations

Let `k` be any field and let `Q` be the quiver

```text
x:p->p,       a:p->q,       b:q->p.
```

For every admissible ideal `I` containing `x^2-ab`, the marked simple of
`A=kQ/I` satisfies

```text
Ext_A^n(S_p,S_p)!=0 for infinitely many n>0.                 (1)
```

The ideal may contain arbitrary further admissible relations. There is
no bound on the dimension of `A`, its Loewy length, second self-Ext, or a
hypothetical last self-Ext degree. The bridge actions may be nonfaithful.
The other vertex has no loop, so (1) proves the Extension Conjecture for
every algebra in this class.

We prove the following coordinate-free version. Let `A` be finite-dimensional
split basic, `p` primitive, `f=1-p`, and set

```text
R=pAp=k[x]/(x^N),       N>=2,       A/AfA=k[x]/(x^2),
Gamma=fAf,             U=pAf,      V=fAp.
```

Suppose both bridges are nonzero and cyclic over `R` on their respective
sides and

```text
Gamma=k f+VU.                                             (2)
```

Then (1) holds. Condition (2) forces `Gamma` to be local and hence
`f` to be primitive. It says that the complementary corner is generated,
as a vector space, by its identity and products through `p`.

For the stated quiver theorem, `ab=x^2` reduces every path from `p` to
`p` to a power of `x`. Finite-dimensionality and admissibility give
`R=R_N` for some `N>=2`. Paths ending at `q` are `x^i a`, paths from
`q` to `p` are `b x^i`, and nontrivial paths from `q` to `q` are
`b x^i a`. Thus the coordinate-free hypotheses hold, including
`UV=(x^2)` and (2).

## A criterion which uses the finite prefix

We first isolate a useful result with no restrictions on the marked
corner or on the number of loops. Here `A` is finite-dimensional split
basic over any field, `p` is primitive, and `f=1-p!=0`. Assume
`Gamma=fAf` is commutative. Commutativity lets us regard the right
module `U=pAf` and left module `V=fAp` as modules on the same side.

A commutative ring is **Tor-persistent** if eventual vanishing of
`Tor_i^Gamma(Z,Z)` for a finite module `Z` implies finite projective
dimension. Suppose `Gamma` has this property and

```text
U belongs to thick(V direct-sum Gamma) in D^b(mod Gamma),   (3)
```

or the same condition with `U,V` exchanged. Here `thick` means closure
under shifts, cones, finite direct sums, and direct summands. Then
`Ext_A^1(S_p,S_p)!=0` implies (1). In particular, an isomorphism
`U~=V` of `Gamma`-modules suffices; neither bridge need be faithful or
cyclic.

To prove this, suppose there is an arbitrary last degree `M`. Claims 6
and 24 give opposite corner tails `X,Y` of infinite projective dimension,
with `X` left and `Y` right, and

```text
Tor_i^Gamma(U,X)=Tor_i^Gamma(Y,V)=Tor_i^Gamma(Y,X)=0
                                                     for every i>0,
0 -> Y -> D_M -> ... -> D_0 -> 0,
D_i=U^(b_i) direct-sum (Gamma-projective),
b_i=dim_k Ext_A^i(S_p,S_p).                                (4)
```

These are the exact-tail constructions rechecked in the
[faithful-bridge proof](2026-09-05-121103-faithful-cyclic-bridge-forces-infinite-returns.md).
The infinite projective dimensions use the Strong No Loop Theorem for
one-dimensional simples. No zero-Euler assertion is used.

Let `T_Y` be the subcategory of `D^b(mod Gamma)` consisting of complexes
`Z` for which `Y tensor_Gamma^L Z` has bounded homology. This is a thick
subcategory. It contains `Gamma` and, by (4), `V`. Condition (3) gives
`U in T_Y`; the finite exact sequence in (4) then gives `Y in T_Y`.
Thus `Tor_i^Gamma(Y,Y)=0` for all sufficiently large `i`. Tor-persistence
contradicts the infinite projective dimension of `Y`. Exchange the
bridges and the module sides for the other inclusion.

When `U~=V`, no derived-category closure argument is needed: tensor
the finite sequence in (4) with `Y` and use the long exact Tor sequences
successively from its right end. Every displayed term is Tor-acyclic,
so `Tor_i^Gamma(Y,Y)=0` for every `i>0`.

For comparison, call a commutative local ring **Tor-friendly** if eventual
vanishing of `Tor_i^Gamma(Z,W)` forces one of `Z,W` to have finite
projective dimension. Such a complementary corner excludes (4) directly,
without any condition on the bridges, by the vanishing for `Y,X`.

## Source-checked commutative ingredients

The following ingredients are used at their exact field scope.

1. Avramov--Iyengar--Nasseh--Sather-Wagstaff, *Persistence of homology
   over commutative noetherian rings*, arXiv:2005.10808v1,
   `references/items/arxiv/2005.10808v1/source/arxiv-source.tex`,
   lines 968--992, theorem `thm:mainTor`: in particular a local ring of
   embedding codepth at most three, or a complete intersection local
   ring, is Tor-persistent. Take both maps in the theorem to be identities,
   using the empty regular sequence. For an Artinian local ring the
   codepth is its embedding dimension. These cases have no characteristic
   restriction; the characteristic restriction in case (c) is not used.
2. Lyle--Montaño--Sather-Wagstaff, *Exterior powers and Tor-persistence*,
   arXiv:2007.09174v4,
   `references/items/arxiv/2007.09174v4/source/JPAA.tex`, lines 409--427,
   theorem `cubethm`: over a commutative local ring with radical cube
   zero, vanishing of self-Tor in degrees two through five forces
   freeness. Its Tor-persistence consequence is also stated at lines
   374--376. This theorem includes characteristic two; the separate
   restriction involving `1/2` later in the paper is not its hypothesis.
3. For use below, an Artinian local ring of embedding dimension two
   which is not a complete intersection is Golod; AINS,
   `arxiv-source.tex` lines 997--1004, records this dichotomy. A Golod
   ring of codepth at least two has no embedded deformation, as proved
   at lines 1033--1050. Over an algebraically closed residue field,
   lemma `lem:friendly`, lines 1125--1131, therefore makes it
   Tor-friendly. The property descends along local flat maps by
   `prop:descent-friendly`, lines 596--602. For the explicit split
   Artinian rings below, scalar extension to the algebraic closure is
   such a map and preserves their dimensions and socles. This supplies
   Tor-friendliness over the original arbitrary field.

Products of Tor-persistent Artinian local rings are Tor-persistent:
module decompositions by the central primitive idempotents decompose
self-Tor, and finite projective dimension is checked on the finitely
many factors. Thus the criterion above applies when each local factor
of `Gamma` is a complete intersection, has embedding dimension at most
three, or has radical cube zero.

The general assertion that all commutative Noetherian rings are
Tor-persistent is not assumed. It is posed as a question in these sources.

## The complementary algebra and its two bridge lengths

Return to (2). Write

```text
U=R_l a,       V=b R_m,       ab=x^2,
R_j=k[x]/(x^j),              N-2<=l,m<=N.
```

The relation `ab=x^2` is obtained by multiplying a cyclic generator by
a unit of `R`; the inequalities follow from the nonzero powers in
`UV=(x^2)`. When `N=2`, the product is already zero and the lengths
are positive. Put `d=min(l,m)` and

```text
psi_i=b x^i a.
```

Then `psi_i=0` for `i>=d`, and (2) says that `Gamma` is spanned by
`f,psi_0,...,psi_(d-1)`. Multiplication satisfies

```text
psi_i psi_j=psi_(i+j+2).                                  (5)
```

In particular `Gamma` is commutative. It is generated by
`s=psi_0` and `t=psi_1`, with `psi_1=0` if `d=1`, since

```text
psi_(2j)=s^(j+1),       psi_(2j+1)=s^j t,       t^2=s^3.
```

Its radical is spanned by the `psi_i`, and its embedding dimension is
at most two. On both bridges `s` acts as `x^2` and `t` as `x^3`.
Thus the image of its action on `R_j`, for `j=l,m`, is exactly

```text
E_j=k+x^2R_j.                                             (6)
```

These are statements about the actual algebra and ordinary actions;
no replacement of derived tensor products over `Gamma` by those over
`E_j` is made.

If `l=m`, the actions just described identify `U` and `V` as
`Gamma`-modules. The corner is Tor-persistent by ingredient 1, so the
finite-prefix criterion proves (1), whether or not either action is
faithful.

Now assume the lengths differ. Passing to the opposite algebra if needed,
take `l=d<m`. The identity `psi_d=0`, applied to `V`, gives
`b x^(d+2)=0`, so `m<=d+2`. Since `m>=2`, (6) gives

```text
m-1=dim E_m <= dim Gamma <= d+1.                          (7)
```

If `m=d+2`, both bounds in (7) are equal, so the action on `V` is
faithful and Claim 88 proves (1).

If `m=d+1` and `dim Gamma=d`, the action is again faithful. The only
remaining case has

```text
m=d+1,       dim Gamma=d+1.
```

The spanning elements in (5) are then a basis, and (5) identifies

```text
Gamma ~= W_d=k+z^2 k[z]/(z^(d+2)),
psi_i <-> z^(i+2).                                       (8)
```

For `d>=2`, this local algebra has embedding dimension two and socle
`k z^d direct-sum k z^(d+1)`, of dimension two. It is therefore not
Gorenstein and hence not a complete intersection. Ingredient 3 proves
that `W_d` is Tor-friendly. The opposite tails `Y,X` in (4) are
impossible over this corner, proving (1).

For `d=1`, `W_1` is the dual-number algebra. Every finite module is a
sum of copies of its regular module and its residue field. Two modules
of infinite projective dimension both have a residue summand, whose
Tor is nonzero in every positive degree. Hence `W_1` is Tor-friendly
as well. This completes all length cases over every field.

## Additional complementary loops: an unbounded nonfaithful family

The criterion also covers examples beyond (2). For every integer `r>=2`,
let `A_r` have the four-arrow quiver

```text
x:p->p,       a:p->q,       b:q->p,       z:q->q
```

and relations

```text
x^2-ab,       b x^2 a,       az,       zb,       z^r-b x^3 a. (9)
```

Its corners and bridges are

```text
R=R_6,       U=R_4 a,       V=bR_4,
Gamma=k[s,t,z]/(s^2,t^2,sz,tz,z^r-st),
s=ba,       t=bxa.
```

The complementary algebra has basis `1,s,t,z,...,z^r`, dimension
`r+3`, embedding dimension three, and `z^(r+1)=0`. Both bridge actions
send `s` to `x^2`, `t` to `x^3`, and `z` to zero. Their kernels are
`(z)`, of dimension `r`, so the lack of faithfulness is unbounded.

To verify the presentation over every field, construct a Morita context
with these corners and bridges. The forward pairing is multiplication
by `x^2`, and the reverse pairing is

```text
psi(c_0+c_1x+c_2x^2+c_3x^3)=c_0s+c_1t+c_3st.
```

As in the 18-dimensional example, `psi(x^2u)=s psi(u)`,
`psi(x^3u)=t psi(u)`, and `rho(psi(u))=x^2u` in `R_4`.
Also `z psi(u)=0`, verifying the extra bilinearity condition. Thus the
context is associative. Conversely, (9) reduces all paths to the
corresponding corner and bridge bases, giving `dim A_r=r+17` and
identifying the quiver presentation with this context.

The two bridges are isomorphic as `Gamma`-modules, and ingredient 1
gives Tor-persistence since its embedding dimension is three. Therefore
the marked simple satisfies (1) for every `r>=2`, over every field.
At the other vertex `q`, the complementary corner is `R_6` and both
bridges are `R_4` as modules over it. The same criterion therefore
proves infinitely many self-extensions for `S_q`. Thus every `A_r`
satisfies the Extension Conjecture at both vertices.

The [computation manifest](../../../results/extension-conjecture-proof/nonfaithful-cyclic-bridge-classes.md)
checks six presentations on the three-arrow quiver and three members
of (9), each over `Q`, `GF(2)`, and `GF(5)`. These checks establish
their recorded finite invariants. The unrestricted conclusions follow
from the proofs above, not by extrapolation from resolution prefixes.

## The remaining short-bridge algebra has a small socle overlap

One further ordinary-algebra reduction describes part of the remaining
two-vertex case. Suppose `N>=4`, both bridge lengths are `L=N-2`,
and the common action map has image `E_L`, rather than `R_L`.
No commutativity assumption on `Gamma` is needed. Put

```text
I=VU,       Theta=kf+I,       K=ker(rho:Gamma->E_L).
```

The two action maps agree because multiplication by `x^2` identifies
`R_L` with `(x^2)` in `R_N`. For `psi(r)=bra`, associativity gives

```text
gamma psi(r)=psi(rho(gamma)r)=psi(r)gamma,
rho(psi(r))=x^2r.
```

It follows that

```text
Gamma=Theta+K,       IK=KI=0,
H=I intersect K is a two-sided socle ideal,
dim_k H<=2.                                               (10)
```

Indeed, `rho(I)=rad(E_L)` gives the first equality, and the displayed
pairing formula gives annihilation. Since `Gamma` is local here,
`rad(Gamma)=I+K`, so `H` annihilates the radical on both sides.
Finally, `I` is an image of `R_L`, and the kernel of multiplication
by `x^2` on `R_L` has dimension two; its image contains all of `H`.

Thus this branch does not require an arbitrary extension of algebras:
the extra kernel annihilates the commutative return ideal and meets it
in a socle space of dimension at most two. Nevertheless, (10) does not
make `Gamma` commutative or Tor-persistent. Controlling the actual
final tails over such sums, and handling the alternative action image
`R_L`, remain open steps.

## Canonical implications

- Add the comparable-bridge criterion as Claim 89. It uses the finite
  prefix to force self-Tor vanishing and applies beyond cyclic bridges
  and univariate marked corners.
- Add the cyclic-bridge theorem under `Gamma=kf+VU`, including the
  stated three-arrow presentation class, as Claim 90. It removes
  faithfulness in this class for every hypothetical last degree.
- Claim 88 remains useful for faithful actions with complementary
  generators outside `VU`, without comparing the other bridge.
- The 18-dimensional Tor-invisible example is now covered by the
  equal-bridge argument. Its Tor-orthogonal module cannot also be a
  final tail with the requisite finite bridge coresolution. Indeed,
  its periodic resolution gives `Tor_i^Gamma(Y,Y)=Y!=0` for every
  `i>0`, whereas that coresolution would force all those groups to vanish.
- General nonfaithful cyclic bridges remain open when the complementary
  corner has additional generators. Those can introduce noncommutativity,
  larger embedding dimension, or different bridge actions. A field
  restriction alone has not removed these obstructions. The full
  Extension Conjecture remains open in every proposed resolving field scope.
