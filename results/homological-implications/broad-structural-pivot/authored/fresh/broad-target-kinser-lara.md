# Broad-target nomination: Kinser–Lara dense orbits

Constructing/screening author: `/root/fresh_candidates`, 2026-09-27.
This selection follows the owner's pivot away from DFI. No DFI work is
continued here. Only one new target is nominated.

## Pre-existing target and exact scope

The target was recorded before this pivot in
`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`,
zero-based entry54, arXiv:2204.02847. Its existing source is
`references/items/arxiv/2204.02847v3/source/KL-denseorbit-arxiv3.tex`.

The formally labelled Conjecture `conj:discretefinite`, lines1517–1519,
asserts that every finite-dimensional algebra of discrete general
representation type is of finite general representation type. The
standing field is algebraically closed (line419). Definitions580–584 say:

* every irreducible component of every module variety has a dense orbit;
* only finitely many of those generic orbit modules are indecomposable,
  as the dimension vector varies.

This is a structural conjecture for all finite-dimensional algebras. A
particular two-vertex algebra below is only a possible counterexample
mechanism, not a replacement family-classification goal.

Exact-source searches of the compact settled index and all canonical
thread ledgers, claim catalogs and active files found no closure or
allocation of this target. The same exact-source search of previous
homological-campaign scratch markdown found no earlier attack. These are
bounded ownership checks, not a claim that every repository string has
been read.

## Current source/status screen

The official [arXiv record](https://arxiv.org/abs/2204.02847) confirms v3,
revised20March2024, as the latest version. The local filename and text
identify that version. The [publisher record](https://link.springer.com/article/10.1007/s00031-024-09856-1)
gives online publication28March2024 and Transformation Groups30(2025),
775–801. Its abstract retains the Brauer–Thrall-style conjecture, but the
publisher body is subscription-only; no full version-of-record comparison
is claimed.

Focused exact-title and exact-statement searches found no advertised
resolution. Root subsequently acquired the versioned2204.02847v3 source
and completed the forward query, preserved in
`root/kinser-lara-citations.json` relative to the campaign directory.
Semantic Scholar and OpenAlex each returned1/1 citations with successful
pagination and correct source identity; their merged result is the single
Andonie–Lara paper discussed below. Complete provider pagination does not
certify complete literature coverage. No priority or exhaustive-open-status
claim is made.

The source itself proves finite general representation type for its
q=2 family (lines478–490), cites the same conclusion for Birkhoff algebras
(507–509), and excludes local, radical-square-zero, special-biserial and
preprojective-component algebras as negative witnesses (495–516). These
known classes must not be rediscovered as campaign results.

## Concrete attack and first symbolic obstruction

The proposed witness family has loops a,b at two vertices and one arrow c,
with relations

```
a^m=b^n=ca-bc=b^q c=0.
```

For fixed Jordan types λ,μ of a,b, its representations are linear maps
`C:J_λ→J_μ` of k[t]-modules with `t^qC=0`, modulo the two module
automorphism groups. A negative answer needs both an open orbit on every
actual irreducible component and generically indecomposable components
of unbounded dimensions. Finite orbit counts in bounded dimensions do
not establish either universal requirement.

The first unexplored range of this mechanism is
`3≤q<min(m,n)`, beginning at m=n=4,q=3. The q=2 case and the range where
the extra relation is redundant are already covered by the cited
finite-general-type results. A primary supporting followup,
[Andonie–Lara, Dense Orbits of a Two Point Algebra](https://journals.calstate.edu/pump/article/download/3490/3114/8964),
PUMP5(2022),188–198, DOI10.46787/pump.v5i0.3490, only conjectures the
dense-orbit property for q=3 after finite tests. Search indexing of its
primary PDF exposes printedp198, Conjecture4.1, and the preceding
paragraph explicitly states that arbitrary partitions remain untreated.
Direct retrieval through the web tool subsequently returned403; a full
theorem-level source screen is therefore not claimed. Root was asked to
acquire the PDF through the repository workflow. Its conjecture is not
selected as a new target, and its hoped-for positivity is not an available
theorem for the present attack.

Here is a symbolic obstruction to the simplest mixed-block attempt.
Consider A(4,4,3), with each Jordan type using only blocks of lengths3
and4. Write R=k[t]/(t³). Factoring the source by t³ and restricting the
target to the annihilator of t³ identifies the C-space with an arbitrary
rectangular matrix space over R. A block of either length gives one free
R summand under these operations.

On the source side, the image of its automorphism group contains every
matrix congruent to the identity modulo t. The only off-diagonal
restriction comes from maps from a length3 block to a length4 block;
their induced entries are divisible by t, which is compatible with this
congruence subgroup. On the target annihilator the opposite off-diagonal
block is divisible by t, and again every identity-mod-t matrix occurs.
The reductions of these automorphism groups are two parabolic groups
preserving their length3/length4 decompositions.

A generic C has maximal rank modulo t. If it has full column rank, choose
a left inverse L over R and put

```
U=I+(C_0-C)L,
```

where C_0 is its constant coefficient matrix. Then U≡I mod t and UC=C_0.
The full row rank case uses the corresponding right operation. Hence all
higher coefficients can be killed by allowed automorphisms. Parabolic
row and column operations on C_0 have finitely many rank-profile orbits,
represented by partial permutation matrices. Each generic representation
therefore splits into pairs consisting of one source Jordan block and
one target Jordan block, plus unmatched single blocks. Its generic
indecomposable summands have dimension at most8.

Thus these two-largest-block strata cannot supply the required unbounded
generic indecomposables. Any counterexample from this first family must
use blocks of size1 or2, and must prove that the corresponding stratum
closures are actual irreducible components. Neither point is resolved.
No full conjecture proof or counterexample has been obtained.

## Next discriminating step and limits

A useful next step would isolate a mixed short-block pattern whose
generic reduced matrix problem contains an infinite sequence of real-root
indecomposables, while proving that its imaginary-root parameter strata
are contained in larger component closures. Without that component
dominance argument, a matrix-pencil family only disproves the dense-orbit
hypothesis and gives no counterexample to Kinser–Lara.

A distinct general proof attempt stops at another structural boundary.
Under DOP there are only finitely many bricks of a given dimension: the
brick locus is open, all its orbits have the same dimension, and in an
irreducible component with a dense orbit any brick orbit has that maximal
dimension and is open, so it must be the unique dense orbit. There are
finitely many components. The passage from this fixed-dimension statement
to brick finiteness is already a brick Brauer–Thrall problem. Moreover,
brick finiteness alone would still not bound generic indecomposables with
nontrivial local endomorphism rings. The source itself notes the connection
to the DOP-implies-brick-finite conjecture at lines515–516. No new step
across either boundary was obtained.

The nomination is therefore eligible at the recorded source-screen level
and broad in scope, but the current attack is not close to resolution.
No extended q=3 enumeration is justified by the present mechanism. It is
retained as a fallback with this exact obstruction, rather than as a
claim of conjecture progress.

No large enumeration, algebra/module computation, QPA certificate,
canonical edit, manuscript change or data output was performed. The
symbolic reduction above is an author construction and has not been
independently audited. It is a route obstruction, not a promoted
resolution or a new narrower target.
