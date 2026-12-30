Date: 2026-07-11 16:55 JST
Agent: codex
Type: computation

# A cubic fold which retains asymmetry: the forced fan becomes a chain factor

## Outcome

This is the NON-DIAGRAM / C3 GALOIS FOLD route of the approved OP campaign.
It is a two-row designed test, not an automorphism census.

The mandatory `D4` triality control passes.  More importantly, an order-three
fold of a nonhereditary crossing/fan algebra gives the first certified descended
profile in this campaign which is still non-palindromic.  The exact invariant
orbit-weighted Fac and Sub profiles nevertheless agree:

```text
[1,6,20,50,101,172,254,331,386,405,
 383,326,248,167,98,49,20,6,1].                 (0.1)
```

Thus the palindromic collapse seen in all quadratic diagram folds was not a
general explanation for equivariant OP.  This cubic test retains the asymmetric
crossing sector and still matches.

The calculation also exposes a precise design obstruction.  Finite
representation type forces the new `C3` fan to be separated from the live
crossing path by three zero relations.  On invariant Horn systems this adds one
five-variable chain component and nothing more complicated.  Exactly,

```text
R_fold(q) = (1+q+q^2+q^3+q^4+q^5) R_crossing(q).       (0.2)
```

Equation (0.2) holds independently for Fac and Sub.  It is an exact scoped
factorization, not a class theorem.

## 1. The designed algebra and why the zero interface is forced

Let `K=GF(8)` and write `B=KQ/I`.  The quiver is

```text
1 --a--> 0 <--b-- 2
          |\
          c d
          |  \
          v   v
          3   4
        / | \
      e1 e2 e3
      /   |   \
     5    6    7
```

with relations

```text
a d = 0,       b c = 0,
c e1 = c e2 = c e3 = 0.                         (1.1)
```

The first two relations are the non-palindromic crossing core.  The order-three
diagram action fixes vertices `0,1,2,3,4` and arrows `a,b,c,d`, and cycles

```text
5 -> 6 -> 7 -> 5,       e1 -> e2 -> e3 -> e1.    (1.2)
```

The semilinear generator is (1.2) together with `lambda -> lambda^2` on
`GF(8)`.  It has exact order three and preserves (1.1) literally.

There is a structural reason for the last three relations.  If the paths
`c e_i` are live, the full convex subquiver on `0,3,5,6,7` is the hereditary
affine-`D4` quiver: vertex `3` has the four neighbours `0,5,6,7`.  Hence the
algebra is representation-infinite.  Since `C3` acts transitively on the three
paths and their endpoints differ, the attachment has only the all-live and
all-zero choices.  Relations (1.1) are therefore the minimal finite-type
version of this particular fan mechanism.

This does not disconnect the algebra: all three fan arrows still meet the
crossing core at vertex `3`.  It does, however, kill every path crossing from
vertex `0` into a fan leaf.  Section 5 identifies the exact Horn consequence.

## 2. Representation-finite certificate

It is important not to treat stabilization of AR knitting as a finite-type
proof.  Here finite type has an independent Tits-form certificate.

Use variables

```text
(p,a,b,r,d,u,v,w)
```

in vertex order `(0,1,2,3,4,5,6,7)`.  The five displayed monomial relations
are a minimal relation set, so the Tits form is

```text
q = p^2+a^2+b^2+r^2+d^2+u^2+v^2+w^2
    -p(a+b+r+d)-r(u+v+w)+ad+br+p(u+v+w).          (2.1)
```

This form is weakly positive on nonzero nonnegative vectors.  Put
`A=a-p/3` and `D=d-p/3`.

If `r>=p`, put `s=r-p`.  Completing squares gives

```text
q = (-p^2+3r^2+6pr)/12
    +(A^2+D^2+AD)+b^2+s b
    +(u-s/2)^2+(v-s/2)^2+(w-s/2)^2.               (2.2)
```

The first term is positive unless `p=r=0`; in that exceptional case the
remaining form is positive away from zero.

If `p>=r`, put `t=p-r`.  Then

```text
q = (5p^2+9r^2-6pr)/12
    +(A^2+D^2+AD)+(b-t/2)^2
    +(u^2+t u)+(v^2+t v)+(w^2+t w).                (2.3)
```

The binary form in the first line is positive definite, and the same zero-case
check finishes weak positivity.

For a positive root `q=1`, these bounds force

```text
(p,r) in {(0,0),(0,1),(0,2),(1,1)}    if r>=p,
(p,r) in {(0,0),(1,0),(1,1)}          if p>=r.
```

The nonnegative terms in (2.2)-(2.3) then force every coordinate to be at most
two.  Exhaustive enumeration of `[0,2]^8` gives exactly `24` positive roots.

The underlying unoriented quiver is a tree.  Bongartz--Ringel prove that every
tree algebra has a preprojective component; see K. Bongartz and C. M. Ringel,
*Representation-finite tree algebras*, LNM 903 (1981), 39--54, local extraction
`references/derived/text/bongartz-ringel-representation-finite-tree-algebras.txt`,
lines 213--255.  Bongartz proves that, in the presence of a preprojective
component, weak positivity is equivalent to finite representation type and the
positive roots classify indecomposables; see K. Bongartz, *Algebras and
Quadratic Forms*, J. London Math. Soc. (2) 28 (1983), 461--469, local extraction
`references/derived/text/bongartz-algebras-and-quadratic-forms.txt`, lines
369--402.

Those statements are written for left modules over an algebraically closed
field.  Passing to the opposite does not change (2.1), and base-changing this
tree presentation to an algebraic closure of `GF(2)` satisfies their hypotheses.
Consequently the algebraic-closure indecomposables are exactly the 24 roots.

QPA independently enumerates `24` modules over each of `GF(2)` and `GF(8)`.
Their pairwise-distinct dimension vectors equal the complete positive-root list
exactly, in the same order over both fields.  Every one has one-dimensional
endomorphism algebra.  Hence these modules are absolutely indecomposable,
realize every algebraic-closure indecomposable over the finite fields, and give
the required representation-finite Brick-split certificate.

## 3. Exact order-three descent

The finite-field brick-orbit theorem in
`2026-07-11-1553-galois-orbit-descent-control.md` was stated for an arbitrary
finite Galois group, so no cyclic-order-two argument is being extrapolated.
For `GF(8)/GF(2)` it gives

```text
ind A  <->  C3\ind B,
L_Q(A)  = L_Q(B)^C3,       L_S(A) = L_S(B)^C3,      (3.1)
```

where rank is the number of selected split-module orbits.  The finite-field
Brauer group kills the stabilizer `H^2` obstruction and Lang/Hilbert 90 kills
the form ambiguity for every stabilizer (`1` or `C3`).

The implementation constructs the twist of each module from all of its QPA
arrow matrices, applies `x -> x^2` entrywise, and identifies the result with
`IsomorphicModules`.  It never infers the action from dimension vectors.  For
the crossing fan the 24 split indecomposables form 18 orbits: the three
nontrivial cycles are

```text
(5 7 6),       (11 13 12),       (18 20 19),        (3.2)
```

in zero-based QPA indexing; the other 15 modules are fixed.  The permutation
has exact order three over both fields and preserves the complete Fac and Sub
closed families.

The Horn systems are the exact direct-sum systems:

- Fac uses the span of all Hom images from all selected sources;
- Sub uses the joint kernel of all maps to all selected targets.

Hom base change transports these rules from `GF(2)` to `GF(8)` because the
module lists align by the exhaustive root certificate.  Thus neither
single-source quotient closure nor pairwise-kernel closure is being substituted.

## 4. Mandatory triality control and exact profiles

For center-source hereditary `D4`, cycle all three leaves and compose with
Frobenius on `GF(8)`.  The 12 split indecomposables form six orbits, with three
nontrivial three-cycles.  Both descended profiles are

```text
[1,2,2,2,2,2,1],                                  (4.1)
```

and have 12 closed sets.  The script freezes (4.1) as a mandatory regression
check.

For the crossing fan, the ordinary split Fac and Sub profiles already agree
and are

```text
[1,8,35,112,288,624,1174,1955,2921,3954,4882,5524,
 5743,5491,4825,3887,2859,1908,1145,610,283,111,35,8,1].    (4.2)
```

This is non-palindromic: the degree-three and degree-21 coefficients are 112
and 111.  Restricting to invariant closed sets and grading by the 18 module
orbits gives (0.1) on both sides, with 3024 closed sets.  The asymmetry survives:

```text
[q^3] R_fold = 50,             [q^15] R_fold = 49.  (4.3)
```

Therefore the match is not inherited from a palindromic fixed sector.

## 5. The forced chain-factor obstruction

Compress each exact Horn rule to the 18 module-orbit variables.  The undirected
dependency hypergraph then separates into components.  For both Fac and Sub,
the multiset `(component size; component rank profile)` is

```text
(4; [1,1,2,1,1]),
(7; [1,2,3,5,4,3,2,1]),
(5; [1,1,1,1,1,1]),
(1; [1,1]),
(1; [1,1]).                                      (5.1)
```

The order of the components differs between Fac and Sub, but the multiset is
identical.  The first, second, and two singleton components are exactly the
component-profile multiset of the fixed crossing algebra.  The new size-five
component has six closed sets, one in each rank, and the machine certificate
checks that those six sets are totally ordered by inclusion.  It is therefore
a five-step chain.

Since disconnected Horn dependency components give Cartesian products of
closed families, (5.1) proves (0.2).  Explicitly the fixed crossing profile is

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1],          (5.2)
```

and convolution of (5.2) with `[1,1,1,1,1,1]` is exactly (0.1).

This is the promised substantive obstruction.  A live `C3` fan would retain a
genuine coupled interface but is representation-infinite because of affine
`D4`; the minimal finite-type repair kills the crossing paths, and equivariant
Horn compression records that repair as a common chain factor.  The asymmetric
crossing mechanism survives untouched, but the new piece cannot distinguish
Fac from Sub.

## 6. Reproduction and artifacts

Run from the repository root:

```text
bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py --mode c3
```

Artifacts:

- script: `experiments/op-invariance/galois_orbit_profile_probe.py`;
- machine certificate: `data/op-invariance/galois_c3_fold_probe.json`;
- readable result: `results/op-invariance/galois_c3_fold_probe.md`.

The command regenerates the `D4`, crossing-core, and crossing-fan Horn systems,
runs QPA over both fields, constructs every full matrix twist, checks exact
order three and relation preservation, proves the root-set match, verifies the
mandatory control, and checks the component factorization before writing the
paired artifacts.

## 7. Verdict

No counterexample was found.  The result nevertheless changes the search
picture in two ways:

1. equivariant folds need not collapse to palindromic sectors;
2. in the first finite-type `C3` design which retains a known asymmetric core,
   the representation-type boundary itself forces a separable chain factor.

A renewed Galois-form hunt should not add further ordinary fans.  It must find a
finite-type order-three relation which mixes the new orbit variables with the
asymmetric core without creating an affine convex subcategory.  That requires a
genuine mesh relation or species-valued interaction, not more symmetric leaves.

## Proposed ledger changes

1. Record the first certified `GF(8)/GF(2)` order-three descent tests: hereditary
   `D4` triality and the nonhereditary crossing `C3`-fan, both with exact
   orbit-weighted Fac/Sub equality.
2. Record that the crossing-fan descended profile (0.1) is non-palindromic, so
   the earlier palindromic-collapse obstruction is not universal.
3. Record the scoped exact factorization (0.2), supported by the invariant Horn
   dependency-component certificate and the five-variable chain check.
4. Record the finite-type certificate as `proved/agent`: weak positivity of
   (2.1), the checked Bongartz--Ringel/Bongartz theorems, 24 exhaustive positive
   roots, and exact agreement with all-brick QPA lists over `GF(2)` and `GF(8)`.
5. Do not claim an equivariant OP theorem.  Park ordinary symmetric-fan folds;
   a future form must retain a coupled asymmetric interface without an affine
   convex subcategory.
