Date: 2026-12-31T19:46:31+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check. The symmetric
module input is proved/literature with a registered Lean verification.
No new computation or novelty claim.

# Exact Boundedness and ARC can hold while Wakamatsu tilting and counting fail

Over every field there are opposite Hom-finite idempotent-complete exact
categories E and F with finite projective generators and injective
cogenerators as in the [exact-category comparison](2026-09-17-161628-exact-wakamatsu-rank-and-finitistic-dimension-transfer.md).
For some integer n their properties are as follows. Write P and I for
the respective projective generator and injective cogenerator. All
dimensions and Ext are intrinsic.

| Property | E | F |
|---|---:|---:|
| Numbers of projective and injective types | n, n+1 | n+1, n |
| id P, pd I | 0, ∞ | ∞, 0 |
| Little finitistic dimension | 0 | ∞ |
| Every object of finite projective dimension | no | yes |
| WTC, requiring finite-pd Wakamatsu objects to be tilting | true | false |
| BC, the bound by the number of projective types | false | true |
| ARC | false | true |
| Structural PIC and object PIC | both false | both false |

In F the non-tilting Wakamatsu object can be chosen projective. The
tilting objects have every nonnegative projective dimension, with
exactly one additive closure at each dimension. Thus even with both
finite generators, the fixed-category implications from BC to either
form of PIC fail, as does the implication from object WTC and finite
findim together to either form of PIC. In particular one cannot drop
the opposite-side BC hypothesis in the two-sided count argument.
These are fixed-category statements throughout.

## 1. Input and the exact categories

Take a finite-dimensional symmetric k-algebra A with an indecomposable
nonprojective X such that

    End_A(X)=k,      Ext_A^i(X,X)=0 for all i>0.

Use finite right modules, taking the opposite if necessary. Such a pair
over every field is supplied by
[auslander-reiten-counterexample:1](../../auslander-reiten-counterexample/CLAIMS.md#1-an-integral-scalar-arc-witness-over-every-field),
[hexagon:2612.03817v1](https://hexagonmath.org/2612.03817v1), Theorem C,
with Lean registration PALOMAR-2026-12-24-000158. See also the
[symmetric transfer](../../auslander-reiten-counterexample/notes/2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md).
Only self-injectivity, positive Ext vanishing and stable End equal to k
are needed below. The stable endomorphism ring equals k because the
identity does not factor through a projective.

Let E be the resolving closure of A⊕X in mod-A, using the inherited
exact structure, and let F=E^op. Write n for the number of indecomposable
projective A-module types and put X_j=Ω^j X for j≥0, using minimal
projective covers. These syzygies are indecomposable and nonprojective.
Indeed syzygy is an autoequivalence on the stable category and minimal
syzygies here have no projective summands, since such summands would be
injective and split off their covers. Two different shifts cannot agree
stably by positive Ext vanishing.

The projectives of E are add A and its injectives are add(A⊕X), with
enough of both. This also follows directly from
[enomoto-questions:15](../../enomoto-questions/notes/2026-10-08-230244-eno004-resolving-realization-and-finiteness.md),
§2. We give the description needed for the stronger assertions.

In the stable category of A write [1] for inverse syzygy, X also for
the stable object and * for extension of subcategories by triangles.
For a≤b put

    C[a,b]=add X[a] * add X[a+1] * ... * add X[b].

An empty interval denotes the zero subcategory. This is the category
of finite extensions of the indicated shifts, in any order. In fact *
is associative by the octahedral axiom, and any two consecutive factors
out of order split as a direct sum, since

    Hom(X[i],X[j+1])=0 for i≤j.

This also combines repeated equal shifts. In particular each interval
is extension closed. Maps from an interval to another interval strictly
to its right vanish by the same positive-degree condition and exactness.

Each interval is closed under direct summands. Here are details that
will also be used for the multiplicity bound. Proceed by induction on
length, the one-shift assertion following from End(X)=k and
Krull–Schmidt. For Y in C[a,b], choose a triangle

    L → Y → X[b]^t → L[1],        L in C[a,b−1].

The displayed map from Y generates Hom(Y,X[b]) componentwise by
vanishing from L. After a scalar change of coordinates its components
are a basis followed by zeros. The triangle of just the basis map
q:Y→X[b]^r has left term a summand of L, by splitting off the zero
components in the cone. Thus this left term belongs to C[a,b−1] by
induction. If Y=Y₁⊕Y₂ take the basis as a union of bases for the two
summands. Then q is the sum of their basis maps, and the left terms for
the two summands again belong to C[a,b−1] by induction. This proves
the assertion.

The stable images of E are exactly the union of the C[a,0] for a≤0.
Indeed the inverse image of this union is summand closed, extension
closed and closed under kernels of epimorphisms by rotating triangles
and using closure under [−1]. It contains the projectives and X.
Conversely the shifts X[−j] occur as the X_j. Extensions by triangles
are realized by ordinary extensions since mod-A is Frobenius.
Passing to a stably isomorphic representative only changes projective
summands, so the claimed equality follows.

The ambient projective covers give enough projectives in E and compute
its Ext, hence also show that all its projectives lie in add A. For
injectives, positive stable maps from every C[a,0] to X vanish, so A⊕X
is injective in E. Rotating a triangle with the final X[0] term gives

    Y → X^r → L[1] → Y[1],       L in C[a,−1].

Represent the first arrow by a module map and adjoin an embedding of Y
into an injective A-module as an extra component. This is a monomorphism
into add(A⊕X) and its cokernel has stable image L[1], hence belongs to
E. Thus E has enough injectives and any injective belongs to add(A⊕X).
In particular every object in E has finite injective dimension, also
seen from the finite filtration and

    id_E X_j = j.

For this formula use Ext_E^i(Z,X_j)=Hom_st(Z,X[i−j]) for i>0.
It vanishes for i>j and is nonzero for Z=X and i=j>0. For j=0 the
object is injective. On the projective side a module of finite projective
dimension over the self-injective A is projective by splitting a finite
resolution from the last term. Hence findim E=0 and findim F=∞, even
though every object of F has finite projective dimension.

## 2. The bound for all self-orthogonal objects of F

We show more generally that if a nonzero stable Y belongs to some
C[a,b] and has no positive self-maps, then it is a sum of copies of one
shift X[i]. Choose an interval of smallest length. Suppose a<b and use
the basis map above in a triangle

    L → Y → X[b]^r → L[1],       L in C[a,b−1].

Here r>0 by minimality. Likewise Hom(X[a],Y)≠0, since a triangle

    X[a]^s → Y → H → X[a]^s[1],       H in C[a+1,b],

with zero first map would make Y a summand of H.

Put t=b−a>0. Every map L[1]→Y[t] factors through X[b]^s by the
second triangle shifted by t, because L[1] lies in C[a+1,b] and H[t]
is in C[b+1,b+t]. Every composite

    X[b]^r → L[1] → X[b]

vanishes, since its composite with q is zero and precomposition with
q identifies Hom(X[b]^r,X[b]) with Hom(Y,X[b]). Hence the entire map

    Hom(X[b]^r,Y[t]) → Hom(Y,Y[t])

given by precomposition with q is injective by the first triangle.
Its source is nonzero by Hom(X[a],Y)≠0. This gives a positive
self-map and proves the assertion.

Consequently every self-orthogonal object in E or F has at most one
nonprojective A-module type, necessarily X_j for some j≥0. Conversely
each A⊕X_j is self-orthogonal, since positive Ext between its terms
vanishes by self-injectivity and the stable shift. These objects have
exactly n+1 summand types. This proves BC in F and refutes it in E.
It also proves ARC in F by the finite-pd property: if pd_F Z=t>0,
a finite projective resolution has a nonsplit last conflation in a
minimal-length resolution. Dimension shifting gives nonzero Ext_F^t
into some projective, hence into the projective generator. In E the
object X refutes ARC.

## 3. Wakamatsu objects and the two counts

A Wakamatsu object is self-orthogonal and has a proper coresolution of
the projective generator by its additive closure, with successive
cokernels in its positive left Ext-perpendicular. Tilting additionally
requires finite pd and such a finite coresolution.

In either category every Wakamatsu object contains all the types in
A. Indeed A is projective-injective in both categories, and the first
inflation of the projective generator splits on this injective summand.
By §2 the only possible additive closures are therefore

    add A        and        add(A⊕X_j) for j≥0.

Every one of these occurs in E by the trivial coresolution of A. The only
finite-pd case is add A and it is tilting. In F the same closures all
occur. A projective resolution of X over A gives an infinite coresolution
in F by add A, adjoining the split part for A. It is proper since A is
injective in F. No finite such coresolution is possible, since X has
infinite projective dimension over A. Thus A is projective Wakamatsu
in F and fails tilting. It is also the injective cogenerator of F.

For A⊕X_j, truncate that same projective resolution at X_j. In F this
is a finite coresolution of length j. It is proper, since for 0≤s≤j
and i>0 the mixed group to check is

    Ext_F^i(X_s,X_j) = Ext_E^i(X_j,X_s)
                     = Hom_st(X,X[i+j−s]) = 0,

and the terms involving A give zero. Hence A⊕X_j is tilting of pd j
in F. This proves all the Wakamatsu and tilting assertions. The counts
of P and I differ in both categories. Taking the respective injective
cogenerator, itself Wakamatsu, refutes object PIC in both.

For further orientation, F also has a projective-injective coresolution
of P by add A but is not Frobenius. Thus exact NC fails in this example
with exact ARC and BC. The example obeys the finiteness assumptions of
the exact comparison and has a finite injective cogenerator on each
side.

## 4. Two fixed-algebra consequences to distinguish from the exact examples

Over every field the original symmetric A has findim zero and satisfies
ordinary WTC. A finite-pd Wakamatsu module is projective and its first
coresolution map splits on A. Yet A⊕X is Wakamatsu and has one more
type than A. Thus ordinary object PIC and BC fail on this same algebra.
On the other hand at finite global dimension all Wakamatsu modules are
tilting by the finite-findim splitting, so ordinary PIC holds. It does
not imply BC there, by the every-field finite-global-dimension examples
of [boundedness-counterexample:84](../../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field)
([characteristic zero](../../boundedness-counterexample/notes/2026-12-02-212456-finite-interval-counterexample.md),
[positive characteristic](../../boundedness-counterexample/notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md),
proved/agent). Passing to opposites switches module conventions.

## Canonical implications

At fixed exact categories with finite P and I, either direction between BC
and either counting predicate fails. F separates BC from both counts,
and a module category in §4 separates both counts from BC. The fixed
ordinary FDC and WTC implications to unrestricted ordinary PIC or BC
also fail over each field. No implication between universal schemata is
inferred from these fixed examples. In particular a one-sided BC test on
an exact category differs from the ordinary *universal* BC transfer.
