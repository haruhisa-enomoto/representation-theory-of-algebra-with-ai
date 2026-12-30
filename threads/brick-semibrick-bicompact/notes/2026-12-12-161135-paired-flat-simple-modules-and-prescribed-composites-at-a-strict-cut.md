# Paired flat simple modules and the finite restrictions of the simple quotient

Date: 2026-12-12T16:11:35+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field k, of any cardinality. Suppose
Démonet fails and take the [minimum-rank model](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
of Claim 71. Write B for its finite algebra, K for its chosen
torsion class, t for the strict cut and f=t^⊥. The interval algebras
are S_i with R their direct limit. Put

    F = R/rad R,        C_i = im(S_i→F).

Use D for k-duality. An f-relative simple is a nonzero finite member
of f with all proper quotients in t. A t-relative simple is defined
dually. We only use relative simples inside K, of which there are
arbitrarily long ones of each kind.

**Theorem.** There is an infinite-dimensional simple left F-module
G and an infinite-dimensional simple right F-module H, both flat over
F, such that

    H ⊗_B G = H ⊗_F G ≅ k.

The tensor pairing is nondegenerate on both sides. Given in advance
any two sequences in K of unbounded lengths of f-relative simples U_i and
t-relative simples V_i, respectively, G and H can be obtained as
unions along embeddings of subsequences of U_i and D V_i as B-modules
on the respective sides. The subsequences and the maps are chosen
together. This allows simultaneous realization even when U_i and
V_i are taken from the [rank-three orthogonal chains](2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md).
The original chain maps give tensor zero since each paired stage
has tensor dual Hom_B(U_i,V_i)=0.

There is a finite consequence. For every fixed i, all sufficiently
long relative simples W on **either** side have their natural S_i
action factoring through C_i. There is c_i>0 such that for
r≤c_i dim W and arbitrary linear functionals λ_ab:C_i→k,
1≤a,b≤r, there exist embeddings of left and right C_i-modules

    C_i^r → W,       C_i^r → D W

with images of the individual units denoted by v_b and w_a such that

    w_a(x v_b) = λ_ab(x)      for every x∈C_i.                     (1)

In particular the two copies of the regular module can be prescribed
with the indicated mutual pairings. This does not say that the
embeddings split. Also, every finite-dimensional subspace of G and
every finite-dimensional subspace of H can be enlarged to finite
B-submodules and embedded together into W and D W for every
sufficiently long W, preserving their mutual pairing.

## Fullness at finite stages

Here are the inputs from the [escape theorem](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md)
and the [one-sided tests](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md).
The ring F is simple, infinite-dimensional, locally finite, and
countable-dimensional as a k-space. Neither R nor F has nonzero
finite-dimensional modules. Every f-relative simple U embeds into F
over B and every t-relative simple V has D V embedded on the right.
For any fixed i, all sufficiently long W belong to the ith interval
and so have the canonical S_i action, compatible as the interval
shrinks. For the latter assertion, a map into a t-relative simple
from the finite lower generator would be epic if nonzero, and a
map from an f-relative simple to the finite upper cogenerator would
be monic if nonzero. This excludes both for large lengths, as in
the [absorption argument](2026-12-07-062106-simple-actions-and-the-category-of-all-modules-at-a-cut.md).

The embedding U→F is S_i-linear whenever U belongs to that interval.
Indeed the obstruction map S_i⊗_B U→F, sending s⊗u to the difference
between the two evaluations, factors through (S_i/B)⊗_B U. This is
generated on the left by copies of S_i/B∈t, whereas Hom_B(t,F)=0.
The dual assertion follows on the right using that D(S_i/B) belongs
to f when S_i/B is taken on the right. These inclusions are the
[relative bimodule property](2026-12-07-055502-the-relative-bimodule-of-an-interval-algebra.md).
This proves the factorization of the actions. In particular B embeds
in F by quotient minimality in K. Indeed the kernel acts trivially
on every sufficiently long U, and no fixed nonzero ideal can kill
infinitely many distinct bricks in K.

For some ε_i>0, every nonzero x in C_i acts on every sufficiently
long W with rank at least ε_i dim W. Indeed simplicity of F writes
1 as a finite sum Σ a_j x b_j in F. All coefficients are in some
C_l, so the identity gives the asserted bound with constant the
reciprocal of the number of terms, upon taking W sufficiently long.
For uniformity over x, fix a basis of C_l. Fullness of x in C_l
means that the products a x b for basis elements a,b span C_l.
This is an open condition on x∈C_i. The increasing opens exhaust
the nonzero elements and a finite subcover suffices by Noetherianity.
One can now use (dim C_l)² terms for all x, also bounding W by the
one threshold for l.

## The two embeddings with prescribed pairings

Write C=C_i, n=dim C, m=dim W and ε=ε_i. Choose r with 2nr≤εm.
There are vectors v_1,…,v_r giving the first embedding. Indeed
the bad tuples satisfy Σ x_b v_b=0 for some nonzero (x_b)∈C^r.
Up to scalars these coefficients have dimension nr−1 and at fixed
coefficients the equation costs at least εm dimensions. The
incidence therefore misses a dense open subset of W^r.

Write L for the resulting C^r⊂W. Prescribe w_a on L by the desired
linear functionals on the summands. All possible extensions give
an affine space of tuples with translation space (L^⊥)^r. For a
fixed nonzero (x_a)∈C^r the condition Σ w_a x_a=0 has codimension
at least εm−nr when consistent, by restriction of a rank ≥εm
map in one variable to L^⊥. This is at least nr. As in the [projective case](2026-11-27-204628-prescribed-composites-and-square-zero-ideals-at-limits-of-bricks.md),
the projective incidence argument permits the simultaneous right embedding.

## Compression by idempotents

Each nonzero idempotent e of F can be shrunk to a nonzero idempotent
p≤e (that is, pe=ep=p) making p x p scalar on p for any specified
finite list of elements x∈F. For a single x choose an eigenvalue
λ of e x e in the algebraic sense inside eFe, so that a=e x e−λ e
is not invertible. Then F e/F a is nonzero. Indeed a left inverse
in the corner would be an inverse by local finiteness. This module
is finitely presented and therefore has a nonzero map to F by
the one-sided tests. Thus there is a nonzero z∈eF with az=0.

For any nonzero z∈eF there is a y∈F making zy a nonzero idempotent
p≤e. The right ideal zF cannot consist of nilpotents, since then z
would be in the Jacobson radical of F. Apply the algebraic Fitting
decomposition to a nonnilpotent element in zF to obtain a nonzero
idempotent q there. Then eq=q and p=qe satisfies p²=p and pq=q.
In the preceding paragraph this gives ap=0, so p x p=λ p.
Iterate on the finite list since scalar compressions persist.

We need a second choice of shrinking. For any finite subset T⊂F,
any nonzero idempotent e, and any sufficiently long prescribed U
on the f side one can choose p≤e nonzero so that Fp contains an
embedded copy U' of U containing T p and p. Take i with T and e
in C_i and use the nonzero action of e on U. Choose a nonzero
vector fixed by e and embed U into F as above. Its image z is
nonzero in eF. Choose y with p=zy as above. Right multiplication
by yp takes this copy of U into Fp with a nonzero value p. It is
still an embedding by relative simplicity, since every finite left
B-submodule of F belongs to f. The resulting image is C_i-stable
on the left, proving the assertion. The analogous right choice uses
D V and contains p T and p.

## Constructing the pair

Take an increasing exhaustion of F by finite-dimensional k-spaces.
Construct a decreasing sequence of nonzero idempotents e_j starting
at 1. In round n shrink first to compress a basis of the nth space
to scalars. Next shrink by the left choice, using an arbitrarily
late U from its sequence, and then by the right choice with an
arbitrarily late V. In each choice let T include a basis of the
nth space and bases of all selected copies so far in F. Use
strictly increasing indices and lengths on each side. Form

    G = colim F e_j       via x↦x e_(j+1),
    H = colim e_j F       via y↦e_(j+1) y.

These are flat as direct limits of projectives. In each module
the marked vector given by the e_j survives. The selected copies
on the corresponding side embed in the limit since they contain
that vector and the limit belongs to the core, on the appropriate
side. The choices of T make the copies nested there, and they
exhaust the limit by the exhaustion of F. Thus G and H are simple:
for instance a quotient of G by a nonzero F-submodule is a union
of finite torsion modules by relative simplicity, but every left
F-module belongs to t^⊥. The right argument is dual.

Since B→F is a ring epimorphism, the two tensors in the theorem
agree. Their common space is the direct limit of e_j F e_j under
compression by e_(j+1), by cofinality of the diagonal and the
projective tensor calculation. The units survive and every element
becomes a scalar multiple of one by construction. Normalize the
resulting pairing to have value one on the marked vectors.
Its radicals are submodules on the two sides and hence vanish.

Finally any two finite subspaces in these limits lie in selected
copies U',V' on their respective sides. Map the two copies to a
common later projective stage by the indicated transition maps.
The maps are still injective since their limit maps are. Choose
C_i containing both images and the common idempotent. The pairing
on these images is the restriction of a linear functional on
C_i applied to the product in right-then-left order: compress into
the common corner and apply the direct limit functional. Use (1)
with r=1 and restrict the two embeddings to the displayed copies.
This proves simultaneous realization for all sufficiently long W.

The distinction between the prescribed lists and the chosen arrows
matters. Even on the same unbounded lists of isomorphism types,
orthogonality of one pair of direct limits need not be preserved
under a change of subsequences and connecting maps. The pairing
constructed here is over k and its infinite-dimensional modules
are not asserted to be endofinite.

## Compositions between fixed ends

For finite B-modules X,Y such that X and D Y embed on their sides in F,
define P(X,Y)⊆Hom_B(X,Y) as the span of the maps h given by

    d(h(u)) = λ(ψ(d) φ(u))      (u∈X, d∈D Y),

where φ:X→F and ψ:D Y→F are B-linear on their respective sides and
λ:F→k is linear. These are B-maps by balancing. The following holds
in particular for X an f-relative simple and Y a t-relative simple.
There is a constant c(X,Y)>0 such that for every sufficiently long W as
above and r≤c(X,Y) dim W, **every** r-by-r matrix of maps in P(X,Y)
factors through W by an embedding X^r→W followed by a surjection
W→Y^r. The embedding may be fixed before specifying the matrix.

Indeed take finitely many pairs (φ_h,ψ_h) and functionals spanning
P(X,Y) in the formula. Add a pair of embeddings and take i containing
all the images in C_i. For each column use one copy of the family of
φ_h in a block of the first embedding in (1). For each row use one
copy of the family of ψ_h on the other side. Use zero pairings off
the h-diagonal between two blocks. On that diagonal prescribe the
restricted functionals with the required coefficients. This proves the
assertion upon dividing c_i by the size of the family. It extends the
[projective and injective case](2026-11-27-204628-prescribed-composites-and-square-zero-ideals-at-limits-of-bricks.md)
to submodules of a fixed finite stage, with the stated restriction
on the maps. In particular any linear form nonzero on P(X,Y) gives
a scalar composition pairing through W of rank at least ⌊c(X,Y) dim W⌋.

For fixed nonzero X and fixed embedding φ, P(X,Y) has dimension
at least ε dim Y for **every** sufficiently long t-relative simple
Y in K, for some ε>0 depending on the embedding. Indeed take i
containing φ(X) in C_i. For such Y, every embedding ψ of D Y
in F is right C_i-linear. Extend the functional ψ(d)↦d(v) to F
for any v∈Y. The resulting h is u↦φ(u)v. Evaluation on any
fixed nonzero u gives the rank bound above. There is a dual
conclusion with the other end fixed. No identification of P(X,Y)
with the full space of maps between arbitrary ends is needed.
