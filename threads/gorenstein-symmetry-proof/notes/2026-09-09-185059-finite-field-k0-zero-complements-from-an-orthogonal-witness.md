# Finite-field rank-zero complements via a finite orthogonal witness

Date: 2026-09-09T18:50:59+09:00
Agent: /root/fresh_gsc_route; checked by /root and independently audited by /root/fresh_arc_route
Status: proved/agent for the transfer theorem; independent full-text audit passed by /root/fresh_arc_route

This is a bounded diagnostic for the finite-field Gorenstein-symmetry
attack. It disproves a possible rank-based closing lemma over finite
fields. It neither proves nor refutes Gorenstein symmetry, and does
not assume that failure of generation specializes.

Here a **K0-zero admissible subcategory** means a nonzero admissible
triangulated subcategory whose integral Grothendieck group is zero.
Some literature calls this a phantom. No Hochschild-homology
vanishing is included or asserted in this note.

## 1. The precise theorem

There exist a finite field k and a finite-dimensional split basic
k-algebra B of finite global dimension, with r=13 simple modules,
such that D^b(mod-B) contains:

1. an exceptional sequence E_1,...,E_r of length r;
2. a nonzero perfect object X with
   Hom(E_i,X[j])=0 for every i and every integer j;
3. a nonzero admissible right perpendicular P to that exceptional
   sequence, with K0(P)=0.

Consequently there is a presilting object with r nonisomorphic
indecomposable summands which is not silting and cannot be
completed to a silting object, even over a finite field.

The proof gives existence; it does not identify a numerical value
of |k| or a presentation of B. The field is not asserted to be F_2
or any other specified finite field.

## 2. Exact complex-field input

Martin Kalck, *A finite dimensional algebra with a phantom
(a corollary of an example by J. Krah)*, arXiv:2304.08417v1,
supplies the complex-field input. The exact local source is

    references/items/arxiv/2304.08417v1/source/arxiv-source.tex.

Lines 262--273 give the non-full length-13 exceptional sequence
and its nonzero K0-zero perpendicular on the rational surface.
Lines 278--290 transfer these to a finite-dimensional complex
algebra of finite global dimension. Lines 326--355 give the
presilting shift and non-completion consequences.
The public source is [Kalck, arXiv:2304.08417v1](https://arxiv.org/abs/2304.08417v1).

Thus there are a finite-dimensional complex algebra A of finite
global dimension, r=rank K0(A)=13, an exceptional r-tuple E_i,
and a nonzero object X in its total right perpendicular. Passing
to the basic algebra by Morita equivalence makes
A/J(A)=C^r and preserves all these statements.

Since A has finite global dimension, each E_i and X is represented
by a bounded complex of finite projective right A-modules. Every
such projective is a finite direct sum of e_j A for a fixed
complete set of primitive orthogonal idempotents e_1,...,e_r.
This supplies the required finite data.

In particular the non-fullness witness is X itself. We do not
spread out the assertion 'the collection is not full' as if that
assertion were automatically open. We spread out finitely many
bounded Hom complexes and a nonzero cohomology space of X.

## 3. The algebra and projective complexes spread out

Choose a C-basis of A consisting of e_1,...,e_r together with a
basis of J(A) compatible with every Peirce component e_i J(A)e_j.
Include its multiplication coefficients in a finitely generated
Z-subalgebra R of C. After adjoining further finitely many
coefficients and inverting finitely many nonzero elements when
needed, there is a finite free R-algebra A_R with

    A_R = (direct_sum_i R e_i) direct_sum J_R,
    A_R/J_R = R^r,
    J_R^L=0

for a fixed integer L. All these identities hold inside the
original C-algebra; enlarging or localizing the coefficient ring
does not change them. Because the radical basis respects the
Peirce decomposition, each e_i A_R e_j is also finite free over R.

For every field-valued point R->K, the ideal J_R tensor_R K is
nilpotent and its quotient is K^r. Hence it is exactly rad A_K.
The e_i remain primitive and A_K remains split basic with exactly
r simples. This is stronger than merely keeping a Cartan matrix
constant: the actual split semisimple quotient has been retained.

Represent each E_i and X by its fixed bounded sums of e_j A.
Adjoin the entries of their differentials to R. The differentials
square to zero over R because their matrix identities already hold
over C. Their terms are finite projective over A_R and finite free
over R. Hom complexes between any two of them are bounded complexes
of finite free R-modules: their matrix blocks are the Peirce
components just fixed. After any field base change these are the
actual Hom complexes of the specialized projective complexes,
so they compute every derived Hom group without an unbounded
resolution or an additional base-change theorem.

## 4. All needed exactness and nonvanishing can be preserved finitely

For each simple right A-module S_j, choose a finite projective
resolution of length at most d=gl.dim A. Its terms are fixed
finite sums of e_i A, and S_j has the evident R-model on the
single vertex j, with J_R acting by zero. Adjoin all differential
entries for these finitely many resolutions to R.

Every augmented resolution is a bounded exact complex of finite
dimensional C-vector spaces, so it admits a C-linear contracting
homotopy. Adjoin the finitely many entries of these homotopies as
well. Their identities then hold over R. Thus the augmented
resolutions are split exact as R-complexes and remain exact after
every field base change. Each fiber A_K therefore has all its
simple right modules of projective dimension at most d. Since
A_K is finite-dimensional, gl.dim A_K<=d.

Apply the same finite procedure to the following Hom complexes:

    Hom_A(E_i,E_i),
    Hom_A(E_j,E_i) for j>i,
    Hom_A(E_i,X) for all i.

For the first type choose a deformation retraction onto C in
degree zero, with inclusion sending 1 to the identity of E_i.
For the other two types choose contractions to zero. These
choices exist by exceptionality and orthogonality. After
enlarging/localizing R once more, all the finitely many chosen
maps and homotopy identities are defined over R. Hence every
field fiber has an exceptional r-tuple and satisfies

    Hom_(D^b(A_K))(E_(i,K),X_K[j])=0

for every i and every j. These are all-degree vanishings, but
they have finite certificates because the displayed Hom
complexes are bounded complexes of projectives.

Finally X is nonzero, so its underlying bounded C-complex has
some nonzero cohomology. Choose a deformation retraction, as a
complex of vector spaces, onto the finite direct sum of all
its cohomology spaces with zero differential. Adjoin the
entries of its inclusion, projection and homotopy. This retains
a deformation retraction over R onto a graded finite free
R-module with at least one positive rank. Thus X_K is nonzero
for every field fiber, not just generically.

Only finitely many bounded complexes, maps and homotopies have
been used. The final R is still a nonzero finitely generated
Z-domain contained in C. It has a closed point m, and its residue
field k=R/m is finite: closed-point residue fields of finite-type
Z-algebras are finite. This standard finite-type/Zariski-lemma
step is also the arithmetic input in canonical GSC claim 72.

Set B=A_R tensor_R k. The algebra B, the E_(i,k) and X_k prove
the first two parts of the theorem. They have finite global
dimension, the unchanged number r of simple types, and a
nonzero total right-perpendicular witness.

## 5. The complement has integral K0 zero

Let E be the thick subcategory generated by E_(1,k),...,E_(r,k).
An exceptional object in this finite-global-dimension category
generates an admissible copy of D^b(k): its right adjoint is
RHom(E_i,-), and its left adjoint is D RHom(-,E_i). These Hom
complexes are bounded and finite-dimensional. Iterating along
the exceptional sequence makes E admissible and provides a
semiorthogonal decomposition with right perpendicular P.

By construction X_k belongs to P and is nonzero. The exceptional
sequence gives K0(E)=Z^r. The ambient category has
K0(D^b(mod-B))=Z^r because B has exactly r simple modules.
The semiorthogonal decomposition splits these groups integrally:

    Z^r = K0(D^b(mod-B))
        ~= K0(E) direct_sum K0(P)
        ~= Z^r direct_sum K0(P).

Therefore K0(P)=0. In particular this is not merely a rational
rank-zero or finite-index argument: K0(P) is an actual direct
summand of a finitely generated free group, and its rank is zero.
No conclusion about its Hochschild homology is being drawn.

For the presilting conclusion, choose shifts of the E_i so all
forward positive Hom groups vanish; this is possible because
there are only finitely many bounded Hom complexes, while all
backward Hom groups already vanish. Their direct sum P0 has r
nonisomorphic indecomposable summands and is presilting. The
same X_k remains in its total right perpendicular, so P0 is
not silting. The standard fixed summand count for silting
objects in K^b(proj-B) then rules out completing P0 by another
summand, exactly as in the cited Kalck source.

## 6. Relation to the existing specialization obstruction

The boundedness-counterexample records already contain a flat
diamond degeneration whose generic self-orthogonal module has
no self-orthogonal specialization at a specified special fiber
(claim 75 and its note dated 2026-09-08-204123). There is no
conflict here. We are free to localize the coefficient ring
and then choose a closed point in the surviving nonempty locus.
We do not require that any particular bad fiber survive.

Nor is the infinite intersection problem for arbitrary
semi-Gorenstein-projective modules being ignored. All the Hom
vanishings here are between bounded projective complexes, so
only finitely many degrees and homotopy identities occur. That
finite perfectness is the load-bearing distinction.

## 7. What this decides in the GSC attack

Under id(_A A)<infinity, the canonical right module DA is perfect
and gives a fully faithful derived Nakayama endofunctor. The
already-recorded question is whether its image generates. The
argument tested here would try to finish using the rank of that
image together with finiteness of the base field.

The theorem disproves the corresponding general finite-field
closing lemma: full-rank presilting data can still have a
nonzero admissible K0-zero complement. Thus arithmetic finiteness
does not repair the previously known complex-field rank
obstruction. It also does not supply a finite collection of
objects merely from the finiteness of each Hom set.

These finite-field algebras themselves have finite global
dimension, so Gorenstein symmetry holds for them. The transferred
presilting complex is not claimed to be the canonical projective
resolution of DA. In particular, its homology is not established
to be the injective cogenerator. Its negative self-Hom groups
are not asserted to vanish, nor is its endomorphism algebra
asserted to be B itself. Thus the theorem does not construct
a proper right-Serre self-embedding or reproduce every property
of the canonical object. The actual injective homology and
canonical bimodule structure remain unconsumed inputs. No
one-sided finite-id counterexample has been constructed.

No publication-novelty claim is made for the arithmetic transfer.
The result is an agent proof built from Kalck's source-checked
complex example and a finite-data argument; it is not a
literature assertion that Kalck states the finite-field case.

## Canonical implications

GSC claim 101 records the finite-field existence theorem. Full rank and
a finite base field do not force generation, even when the complement
is admissible. The canonical DA object has additional properties that
this construction does not reproduce. Gorenstein symmetry and the
classical campaign remain open; no computation or data artifact is
needed for this existence proof.
