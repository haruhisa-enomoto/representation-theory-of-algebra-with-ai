# Bounded silting certificates and the remaining uniform detection problem

Date: 2026-11-11T00:37:25+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Extension (2026-11-11): the [restricted controller theorem](2026-11-11-051810-open-boundary-labels-in-unbounded-witness-specializations.md)
reduces the uniform-bound test to finite-field closures and jointly
faithful semibricks of nonsimple open-orbit bricks with cross-Ext^1
vanishing. It also gives the fixed-characteristic version and preserves
any prescribed finite list of Ext dimensions along the witness sequence.

All modules are finite-dimensional left modules. Except in the formulation
of the arbitrary-field Asai conjecture, fields are algebraically closed,
with no restriction on characteristic. A torsion pair is written
(T(M),F(N)), where T and F denote closure under quotients and extensions,
respectively submodules and extensions, allowing finite direct sums.

## Results

1. Suppose A has dimension d and r simple modules, and (T(M),F(N)) is
   functorially finite. Put b=max(1,dim M,dim N). For the corresponding
   basic two-term silting complex P, every g-vector entry has absolute
   value at most (r-1)! b^(r-1). In minimal representatives, each of
   P^0 and P^{-1} has dimension at most

       L = r^2 d (r-1)! b^(r-1).

   There are modules B,C of dimension at most L such that
   T(M)=Fac B and F(N)=Sub C. The bound applies uniformly as A varies.

2. On each finite-type parameter scheme over Z of split basic algebras
   with fixed radical-block ranks and modules M,N of fixed dimension
   vectors, the locus of pairs generating a functorially finite torsion
   pair is constructible. This does not assume Asai's conjecture.

3. Using the [finite-field Asai theorem](2026-11-11-001234-finite-field-asai-by-matrix-evaluation.md),
   the following statements are equivalent:

   (A) Asai's conjecture holds for all finite-dimensional algebras over
   all fields.

   (B) For every d,m,n there is an integer h(d,m,n) such that, for every
   split basic algebra A of dimension at most d over an algebraically
   closed field, and every M,N of dimensions at most m,n with
   Hom(M,N)=0, the existence of a nonzero finite module X with

       Hom(M,X)=0=Hom(X,N)

   implies the existence of such an X with dim X <= h(d,m,n). The bound
   is uniform in the algebra, its coefficients, and the characteristic.

   (C) The bicompact-pair locus is constructible on every parameter scheme
   in result 2.

4. If Asai fails, then on one fixed such parameter scheme, for every h
   there is a point over the algebraic closure of a finite field where
   Hom(M,N)=0, a nonzero common-orthogonal module exists, but none has
   dimension at most h. Thus a counterexample would force arbitrarily
   large geometric witness dimensions with d,m,n fixed.

Results 3 and 4 are exact reformulations and consequences, not a proof
of the unproved uniform bound. The new unconditional finite bound in
result 1 is for certificates of the functorially finite case, not for
witnesses of failure of bicompactness.

## Canonical labels are bounded by the chosen generators

Let (T(M),F(N)) be bicompact, and write H=F(N)[1]*T(M) for its HRS heart.
Its simple objects are the lower labels D and the shifts U[1] of the upper
labels (Claim 74).

Every lower label D is a quotient of M. If Hom(M,D)=0, the class of
modules Y with Hom(Y,D)=0 is closed under quotients and extensions,
so it contains T(M), contradicting D in T(M). Choose a nonzero map
M -> D. It is epic in H because D is simple, and hence epic as a module
map: in the standard cohomology sequence of its kernel triangle the
ordinary cokernel is zero, since all heart objects have cohomology only
in degrees -1 and 0. Therefore dim D <= dim M.

Dually every upper label U embeds into N. Indeed Hom(U,N) cannot vanish,
since its vanishing would persist under submodules and extensions on
the second argument and contradict U in F(N). A nonzero map U[1] -> N[1]
is monic in H, hence U -> N is monic as a module map. Thus dim U <= dim N.

These statements concern every chosen finite generator M and cogenerator
N; they do not require that either is a canonical semibrick sum.

## Bounding the silting object

Now assume the torsion pair is functorially finite. There are exactly r
heart simples X_1,...,X_r, each a lower label or a shifted upper label.
Let C be the matrix of their classes in the basis of ordinary simples,
and let G be the matrix of the g-vectors of the corresponding basic
silting summands P_1,...,P_r in the basis of indecomposable projectives.
The Euler pairing gives

    G^T C = I_r.

Both matrices are integral bases. Since a composition multiplicity is
at most the vector-space dimension of a module, every entry of C has
absolute value at most b. The cofactor formula and det C=+1 or -1 give

    |G_ij| <= (r-1)! b^(r-1).

For r=1, the empty cofactor is 1.

A minimal two-term presilting complex has disjoint projective supports
in its two degrees. Otherwise a map with an identity component between
common indecomposable projective summands cannot lie in
d End(P^{-1}) + End(P^0)d, because d is radical. It would give a nonzero
class in Hom_K(P,P[1]). Thus positive and negative g-vector entries give
the term multiplicities in a minimal representative of each P_i.

There are r^2 entries, and every indecomposable projective has dimension
at most d. This proves the stated bound L on each term of P. Let nu be
the Nakayama equivalence from projectives to injectives. Set

    B = H^0(P),       C_0 = H^{-1}(nu P).

The two-term silting torsion pair is (Fac B,Sub C_0). Each corresponding
indecomposable injective also has dimension at most d, so the same bound
L applies to C_0 as to B. Taking C=C_0 proves result 1.

Checked local primary inputs:

- Asai, *Semibricks*, arXiv:1610.05860v5, source/arxiv-source.tex,
  lines 3380--3484, especially Theorem P_X_dual_Gro: the integral bases
  and their Euler duality. Over an algebraically closed field both
  division-endomorphism diagonal matrices in that statement are identity.
- Adachi--Iyama--Reiten, *tau-tilting theory*, arXiv:1210.1036v4,
  source/TAUTILTING5.tex, lines 970--1001: the torsion-free class is
  Sub(tau B plus nu Q), which is Sub H^{-1}(nu P). Proposition silt2.28,
  lines 1779--1796, supplies presilting completion and the r-summand test.

These right-module source statements apply to left modules by passing to
the opposite algebra. No finite global-dimension hypothesis is used.

## A constructible locus of bounded certificates

Use the parameter schemes from
[brick-conjectures:6](../../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md).
Fix a free module with basis consisting of r orthogonal idempotents and
radical blocks J_ij. Impose the unit, associativity, prescribed idempotent
actions, and J^d=0. The resulting affine scheme over Z parametrizes split
basic algebras with the chosen block ranks. Adjoin matrices for M,N with
fixed vertex dimensions and the module-action equations. Denote the total
finite-type scheme by S. For fixed bounds on d,m,n there are finitely many
choices of all these discrete data.

There are finitely many possible term multiplicities for the r silting
summands in result 1. For each tuple whose g-vector matrix has determinant
plus or minus one, parametrize its differentials. The relative Hom spaces
between these projective bundles have fixed ranks. Presilting of their
direct sum is the open rank condition that

    End(P^{-1}) plus End(P^0) -> Hom(P^{-1},P^0),
                 (u,v) |-> du-vd

is surjective. Every such presilting sum is silting: the r independent
g-vectors force at least r distinct indecomposable summands, while
presilting completion bounds their number by r. This argument does not
assume that the displayed individual complexes remain indecomposable.

Stratify by ranks so that B=H^0(P) and C_0=H^{-1}(nu P) are module
families. Impose the four conditions

    M in Fac B,       B in T(M),
    N in Sub C_0,     C_0 in F(N).                         (1)

Each is constructible using bounded flags and maps. An object Y of
dimension s belongs to T(M)=Filt(Fac M) precisely when it has a filtration
of length at most s with factors quotients of at most s copies of M.
For a quotient generated by M, at most s maps from M are enough: add
images until their sum is the quotient, increasing dimension at each step.
The submodule statement is dual, intersecting kernels of at most s maps
to N. All flag lengths, dimensions and multiplicities in (1) are bounded
by L, m and n. They are therefore expressed by finitely many module-map
equations and rank conditions, with existential auxiliary flags and maps.

The first row of (1) is equivalent to T(M)=Fac B, because Fac B is a
torsion class. The second is equivalent to F(N)=Sub C_0. Thus (1) says
exactly that the chosen silting complex certifies the generated torsion
pair. Every functorially finite pair has such a bounded certificate by
result 1. Taking the finite union of the certificate images gives a
constructible subset E of S, by
[Chevalley's theorem](https://stacks.math.columbia.edu/tag/00FE).
This proves result 2, uniformly over all geometric points of S.

## Uniform detection is equivalent to the full conjecture

Let H_0 be the open subset of S where Hom(M,N)=0. For each positive
integer s let O_s consist of the points admitting a nonzero module X of
total dimension s with Hom(M,X)=Hom(X,N)=0. It is constructible:
parametrize X, impose the two open Hom-vanishing conditions, and project
using Chevalley's theorem. There are finitely many vertex dimension
vectors of total dimension s. All pointwise interpretations are over
algebraic closures of residue fields; they are unchanged by further
algebraically closed extension.

The common-orthogonal criterion from Claim 90 identifies the bicompact
locus as the set

    B = H_0 minus union_{s>=1} O_s.                       (2)

This equality does not assert constructibility of B.

Assume (A). Then B=E on every S, by result 2, so (C) follows.
Conversely assume (C). If B minus E were nonempty, this constructible
subset of a finite-type Z-scheme would contain a closed point with
finite residue field. Indeed Z is Jacobson, finite-type algebras over
a Jacobson ring are Jacobson, and residue fields of their closed points
are finite extensions of the corresponding base residue fields; see
[Stacks, Section 10.35](https://stacks.math.columbia.edu/tag/00FZ).
Its geometric point would give a non-functorially-finite bicompact pair
over an algebraic closure of a finite field, contradicting Claim 83.
Thus (C) implies Asai for all split basic algebras over algebraically
closed fields. Morita equivalence and Claim 88 extend this to all fields,
giving (A).

Under (B), equation (2) is a finite union complement for each S, hence
constructible; therefore (B) implies (C). Finally, under (C), the set
H_0 minus B is constructible. It is compact in the constructible
topology, in which each constructible set is open and closed; use
[Stacks, Lemma 5.23.2](https://stacks.math.columbia.edu/tag/0901).
The constructible sets H_0 intersect O_s cover it, so finitely many
s suffice. Taking the maximum across the finitely many schemes with
the prescribed d,m,n bounds proves (B). This proves result 3.

## What failure would force over finite fields

Suppose a counterexample supplies a geometric point x of some S in
B minus E. For every h the constructible set

    V_h = H_0 minus (E union O_1 union ... union O_h)

contains x. Therefore it has a closed point y_h with finite residue
field. Its geometric fibre has no common-orthogonal module of dimension
at most h. It cannot be bicompact: Claim 83 would then make it
functorially finite, placing y_h in E. Consequently it has a witness of
some dimension greater than h. The dimensions of A,M,N and their
discrete parameter data are fixed throughout. This proves result 4.

The use of geometric witness dimensions is essential. Growth of degrees
of closed points over a fixed finite base field is not the same condition.
Nor does a finite computation of V_h establish the existence of the
entire sequence or of a counterexample.

## Two restrictions on a large minimum witness

Let Hom(M,N)=0, with no assumption that the generated classes form a
torsion pair. Put T_-=T(M), F_-=M^perp, T_+=^perp N, and F_+=F(N).
Then T_- is contained in T_+, and F_+ is contained in F_-.

If X is a common-orthogonal module of smallest positive dimension, every
proper quotient of X belongs to T_- and every proper submodule belongs
to F_+. For a proper quotient Q, its F_- quotient in the T_-/F_-
torsion sequence still belongs to T_+, since T_+ is quotient-closed.
It would be a smaller common-orthogonal object, so it is zero.
The submodule argument is dual, using the T_+ submodule in the
T_+/F_+ torsion sequence. In particular X is a brick: the nonzero image
of a noninvertible endomorphism would be both a proper quotient and a
proper submodule, hence lie in T_- intersect F_+=0.

Let D be the finite lower canonical semibrick of T_- and U the finite
upper canonical semibrick of T_+. Each D_i is a quotient of M and
each U_j embeds in N, by the same label argument as above, which only
requires compactness on the first side and cocompactness on the second.
In fact the direct sum of the D_i is a quotient of M: take one nonzero
map to each of these pairwise nonisomorphic simple objects of the
T_-/F_- heart. Their joint map is epic in that heart and hence as a
module map. Dually the sum of the U_j embeds in N. Consequently

    sum_i dim D_i <= dim M,       sum_j dim U_j <= dim N.

If Ext^1(D_i,U_j) != 0, every nonsplit extension

    0 -> U_j -> E -> D_i -> 0

is already a common-orthogonal witness of dimension at most dim M+dim N.
Indeed the minimal-coextending property of D_i relative to F_- puts E
in F_-, since U_j is in F_-. The minimal-extending property of U_j
relative to T_+ puts E in T_+, since D_i is in T_+. These are the same
label properties used in Claim 76, applied to the two ends of the
torsion interval rather than to a single torsion pair.

Therefore, if there is no witness of dimension at most dim M+dim N,
D together with U[1] is a semibrick pair: its cross-Hom and cross-Ext^1
both vanish. Replacing M,N by these semibrick sums preserves their two
generated classes and the entire common-orthogonal class, without
increasing either input dimension. Thus any unbounded-witness
construction required by result 4 can be sought among bounded finite
semibrick pairs. The remaining case is not merely a missed nonsplit
extension between the two boundary labels.

## Canonical implications

The bounded-certificate theorem makes the functorially finite locus
constructible even when the algebra varies. The missing uniform bound
for common-orthogonal witnesses is exactly as strong as the full Asai
conjecture, given Claim 83. It cannot be imported from Claim 90, which
fixes the algebra, or from the false openness statement tested by the
[flat-family example](2026-11-11-002604-flat-algebra-family-and-failure-of-open-witness-projection.md).
No full network target is settled here.
