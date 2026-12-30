# Terminal mono--epi balance and finite degree strands

Date: 2026-08-29T18:39:18+09:00
Agent: Codex (GPT-5.6)

## Scope

Let `A` be a basic representation-finite algebra over an algebraically closed
field, after all nonsimple projective--injectives have been removed by
Drozd--Kirichenko rejection.  By Claim 2 and Krause's four-terms theorem,
every almost-split sequence has at most three indecomposable middle summands,
counted with multiplicity.  Write

```text
0 -> A_X --u--> direct_sum_(i=1)^alpha(X) B_i --v--> X -> 0,   A_X=tau X,
```

and let `E_j` be the number of meshes with `alpha(X)=j`.  Let `ell` be the
number of Auslander--Reiten arrow occurrences ending at indecomposable
projectives.  The terminal magnitude surplus is

```text
S=chi(A-mod)-rank(A)=E_1-ell-E_3.                         (1)
```

This note gives an exact cover-free signed formula for `(1)` and a finite
strand structure on all mono and epi arms.  It does not prove that the signed
sum is nonnegative.

## 1. Mono--epi types in one mesh

An irreducible map between modules is either a monomorphism or an
epimorphism.  Indeed, factor it through its image; irreducibility makes either
the epimorphism onto the image a section, hence an isomorphism, or the image
inclusion a retraction, hence an isomorphism.

For a mesh ending at `X`, put

```text
p_X=#{i | u_i:A_X->B_i is mono},
q_X=#{i | v_i:B_i->X is mono}.                            (2)
```

The possible local differences are elementary.

- If `alpha(X)=1`, exactness gives `(p_X,q_X)=(1,0)`.
- If `alpha(X)=2`, then `p_X=q_X`.  More precisely, with
  `a=length(A_X)`, `c=length(X)`, and `b_i=length(B_i)`, additivity gives

  ```text
  b_1-a=c-b_2,                    b_2-a=c-b_1.            (3)
  ```

  Thus each left arm has the same mono--epi type as the opposite right arm.
- If `alpha(X)=3`, then `q_X>=p_X`.  If the left arm with index `i` is
  mono and `{i,j,k}={1,2,3}`, then

  ```text
  c-b_j=b_i+b_k-a>0,
  c-b_k=b_i+b_j-a>0,                                     (4)
  ```

  so both opposite right arms are mono.  Consequently the complete list of
  possible pairs is

  ```text
  (0,0),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(3,3).       (5)
  ```

  Equality `p_X=q_X` occurs only for `(0,0)` and `(3,3)`: respectively all
  six component maps are epi or all six are mono.  Call these the
  monochromatic three-arm meshes.

The arguments count summands and component maps with multiplicity, so they
do not assume that the middle summands are pairwise nonisomorphic or that the
AR quiver has no parallel arrows.

## 2. The exact signed terminal identity

Every mono arrow occurs once among the left arms counted by the `p_X`.  A mono
cannot start at an injective, since it would split.  The `q_X` count the same
mono arrows except those ending at projectives.  Conversely, every
irreducible arrow ending at a projective is mono, since an epimorphism onto a
projective would split.  Hence

```text
sum_X (p_X-q_X)=ell.                                     (6)
```

Using the local calculations above in `(6)` gives

```text
ell=E_1+sum_(alpha(X)=3)(p_X-q_X).
```

Substitution in `(1)` yields the cover-free identity

```text
S=sum_(alpha(X)=3)(q_X-p_X-1).                           (7)
```

At a three-arm mesh the summand in `(7)` is `-1` precisely at a
monochromatic mesh, is zero when `q_X-p_X=1`, and is positive when
`q_X-p_X>=2`.  Therefore the remaining inequality is exactly

```text
# monochromatic three-arm meshes
  <= sum_(alpha(X)=3, q_X-p_X>=2)(q_X-p_X-1).            (8)
```

Thus the general terminal problem has been reduced to compensation between
two explicit kinds of three-arm meshes; no one-socle quotient or virtual
Euler class remains in this formulation.

## 3. Finite degree strands through two-arm meshes

All irreducible epis in this finite representation-type category have finite
left degree.  If `f:Y->Z` is such an epi, choose a nonzero indecomposable
component `r:K->Y` of its kernel inclusion.  The category radical is
nilpotent, so `r` lies in `rad^m` but not `rad^(m+1)` for some `m`, while
its composite with `f` is zero; this witnesses finite left degree.  Dually, a
nonzero indecomposable
component of a cokernel projection shows that every irreducible mono has
finite right degree.

Shiping Liu's Lemma 1.2 and its corollary say the following.  If an incoming
arm `B_i->X` has finite left degree and there is another middle summand
`B_j`, the opposite arm `tau X->B_j` has strictly smaller left degree.  The
dual corollary to Lemma 1.3 gives strict decrease of right degree from a left
arm `tau X->B_i` to every specified opposite right arm `B_j->X`.

At a two-arm mesh, pair each arm with the opposite arm.  By `(3)` the pair has
one mono--epi type.  Smooth each such pair, and cut the resulting curves at
one-arm and three-arm meshes and at the injective and projective boundaries.
Every component is a finite path, not a cycle:

- orient an epi smoothing from the incoming epi to the opposite left epi;
  Liu's left degree strictly decreases;
- orient a mono smoothing from the left mono to the opposite incoming mono;
  Liu's right degree strictly decreases.

Thus every mono or epi arrow lies on a strand with exactly two critical
endpoints.  This remains valid in cyclic terminal AR components: it uses
nilpotence of the radical and strict degree descent, not directedness of the
AR quiver.

The strand also carries a fixed nonzero module.  In a two-arm mesh the square

```text
A_X  -> B_1
 |        |
 v        v
B_2  ->  X
```

with the appropriate sign is both a pullback and a pushout.  Therefore
opposite mono arms have isomorphic cokernels, and opposite epi arms have
isomorphic kernels.  Along a mono strand the cokernel is constant; along an
epi strand the kernel is constant.  This is the exact cover-free replacement
for the formerly heuristic arrow-orbit charge.

The oriented mono-strand source--sink count is another proof of `(6)`: a
one-arm mesh supplies one source, a projective boundary supplies one sink,
and a three-arm mesh supplies `p_X` sources and `q_X` sinks.  The dual epi
count gives the same identity.

## 4. What the strand lemma does not yet supply

Degree descent rules out a strand cycle, but it does not bound how many
distinct fixed-charge strands can enter and leave a monochromatic three-arm
mesh.  Consequently it proves the signed identity `(7)`, not the
compensation inequality `(8)`.

The next exact target is a capacity lemma for the fixed kernel/cokernel
charges.  A sufficient form would inject each monochromatic three-arm mesh
into one of the excess sink units `q_X-p_X-1` at a nonmonochromatic mesh.
Equivalently, one can seek a bound on the number of three-arm critical
endpoints carrying one fixed charge, together with the projective, injective,
and one-arm endpoints of that charge.  Bounded computations suggest such a
bound, but no uniform proof is asserted here.

Even after `(8)`, equality still requires a separate rejection-lifting
argument: a removed four-middle mesh can hide a three-branch obstruction
while preserving the numerical surplus.

## 5. Source audit and recent Auslander-regular input

- Shiping Liu, *Degrees of irreducible maps and the shapes of
  Auslander--Reiten quivers*, J. London Math. Soc. (2) 45 (1992), 32--54,
  printed pages 33--34: Definition 1.1, Lemma 1.2 and its corollary, and the
  dual Lemma 1.3 and corollary.  The strict degree comparisons and their
  hypotheses were checked against rendered images of the source.  Local
  derivative:
  `references/derived/text/liu-degrees-irreducible-maps-1992.txt`, PDF pages
  2--3.  Liu's proof is a direct radical-factorization argument and uses no
  covering theory.
- Klász--Kleinau--Marczinzik--Marquardt,
  *A new characterisation of Auslander-Gorenstein algebras*,
  arXiv:2608.03856v2, `mainfileversion2.tex` lines 180--233 and 440--466.
  The revised version proves the equivalence with the grade and
  Auslander--Reiten bijections and proves multiplicity one for the last
  projective term.  That multiplicity-one result is already used in Claim 27.
- Klász--Marczinzik, *Auslander-Gorenstein algebras: an overview*,
  arXiv:2508.19079v1, `main.tex` lines 513--618 and 1081--1180, and
  Klász--Marczinzik--Thomas, *Auslander regular algebras and Coxeter
  matrices*, arXiv:2501.09447v2, `main_4_.tex` lines 540--593.  These give
  the grade/Coxeter permutation and upper-triangular Bruhat structure used in
  Claims 27--28.  They do not give a sign for `(7)` or for the virtual Euler
  class of Claim 28.  The survey's Koszul-duality discussion assumes
  characteristic different from two and explicitly defers the advertised
  general proof to future work, so it is not a uniform load-bearing route for
  this campaign.

The recent Auslander-regular literature has therefore supplied genuine
endpoint and recurrence structure, but no currently source-checked theorem
closes the additive compensation inequality `(8)`.

## Canonical implications

- The signed identity `(7)` and the finite fixed-charge strand theorem are
  Claim 30.
- The current cover-free inequality frontier is `(8)`.
- The recent Auslander-regular literature remains structural input, not a
  proof of the required sign.
