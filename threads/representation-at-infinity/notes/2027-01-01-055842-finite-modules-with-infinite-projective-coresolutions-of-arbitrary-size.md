# Finite modules with infinite projective coresolutions of arbitrary size

Date: 2027-01-01T05:58:42+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over k. Take left
modules when measuring projective dimensions. For n≥1 put

    d_n(A) = min { |M| : M finite, pd M=n, M admits
                        0→M→P¹→P²→⋯ exact with projective P^j }.

The projectives here may be arbitrary. Write |−| for
k-dimension and take the minimum to be ∞ for an empty set.
Thus d_n concerns finite-pd modules that admit compatible
syzygy predecessors if arbitrarily large modules are allowed.
There need not be one chosen sequence of finite modules
witnessing all n.

**Theorem.** Let F:T_A→T_B be a k-linear triangle functor
on ordinary singularity categories of finite **right**
modules with thickly generating image. There are constants
C,h such that

    d_n(A) ≤ C d_{n+h}(B)                         for every n≥1.         (1)

Thus unboundedness of the finite projective dimensions in
this class is an ordinary singular equivalence invariant
on the opposite side. If B has that unboundedness, A has
infinite little left finitistic dimension. Moreover the same
numbers d_n are obtained using countably generated projectives
in the infinite coresolution. The statements apply also to
k-linear functors commuting with shift, preserving weak kernel
pairs of triangles and having thickly generating image.

The result refines the distinction between
[finite compatible strings](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md)
and the big finitistic dimension criterion there. We use
the [countable realization theorem](2027-01-01-055719-countable-acyclic-complexes-from-the-ordinary-opposite-singularity-category.md).
No two-layer hypothesis or bound on the representation
dimension is needed.

## 1. A small realization of prescribed values on the simples

Let H:T_A→k-Vect be covariant homological, with arbitrary
values. Denote A/rad A by S. On each qS[j] prescribe any
countable set of elements of its value. There is a natural
map H'→H from a pointwise countable-dimensional homological
functor such that on every qS[j] it is injective and its
image contains the prescribed elements.

Indeed use the filtered category of elements for a covariant
homological functor. A transition from (X,x) to (Y,y)
uses an arrow Y→X carrying y to x. Sums give common targets
and any arrow X→Z killing x is killed by such a transition,
using a triangle on that arrow and exactness.

Take a sequence (X_i,x_i) including the prescribed elements
in its representable images successively. For each i,j
enumerate a k-basis of the kernel of

    Hom_{T_A}(X_i,qS[j])→H(qS[j]).

This is at most countable by the stable Hom colimit in
the singularity category. At stage r pass to a successor
also killing the first r such basis vectors for i≤r and
|j|≤r, transporting them to the current stage first.
Only finitely many conditions occur at each step. The
colimit of Hom(X_i,−) with its tautological map to H
is the required H'. All its values have at most countable
dimension by the same Hom bound.

## 2. Testing for a finite prefix

For n≥1 consider a homological H with

    H(qS[j])=0 for j<0,      H(qS)≠0,       |H(qS[n])|<∞.              (2)

Existence is equivalent to d_n(A)<∞. In one direction take
a module M in the definition, splice its length-n minimal
resolution to the given coresolution, and number the
resulting acyclic complex of projectives in cohomological
degrees starting at zero. Pass to a minimal complex Q
as in §1 of the countable realization theorem, which works
for arbitrary term sizes. In degree zero the term remains
nonzero since the first differential into degree one is
radical by n≥1 and minimality of the original resolution.
The complex through degree n was finite, and the minimal
term in degree n has top of size at most |M|. Thus
H(qX)=H⁰(X⊗_A Q) has (2).

Conversely apply §1 prescribing a nonzero vector in degree
zero. The resulting H' still satisfies (2). Realize it by
a minimal countable acyclic complex Q of projectives by
the countable theorem. Its individual terms are measured
by H'(qS[j])=S⊗_A Q^j. Hence it vanishes in negative
degrees, with Q⁰≠0 and Q^n finite. Its cokernel

    M=coker(Q^{n−1}→Q^n)

is finite, has projective dimension exactly n by minimality
and has the desired countable coresolution by the remaining
terms. We get

    |M| ≤ |A| |H(qS[n])|.                                              (3)

For the equality of minima one can preserve the initial
module M itself by a direct extraction. Decompose all
projectives of a witnessing coresolution into sums of
finite projectives. Select finitely many summands in the
first term containing the image of M. Given countably many
selected summands in all terms, include also summands
supporting their images under the differentials and
summands supporting chosen preimages of a k-basis for
the kernels on the current sums in degrees ≥2. Each step
adds at most countably many summands. Iterating countably
many times gives a countable projective subcomplex exact
at every position with the same M.

## 3. Comparing the sizes

For a functor H as in §2 formed over B, put

    u_i=|H(q S_B[i])|,               v_i=|H(F(q S_A)[i])|.

These can be arbitrary cardinal dimensions. There are
fixed integers t,c≥0, independent of H, with

    v_i ≤ c ∑_{|a|≤t} u_{i+a},       u_i ≤ c ∑_{|a|≤t} v_{i+a}.

Indeed q S_B and F(q S_A) thickly generate T_B. In the
weak kernel variant, the second bound still follows by
first building q S_B from finitely many images, then
bounding each of those images using a construction in
T_A from q S_A. In both steps use only the dimension
inequalities from exactness on the middle of consecutive
arrows. As in the countable theorem every homological
functor is exact in the middle on weak kernel pairs.

Set h=2t. When d_{n+h}(B)<∞ take a minimizing M of pd
n+h and use its coresolution for H. Then u_i=0 for i<0,
u₀≠0 and for 0≤i≤n+h

    u_i ≤ |B|^{n+h−i} |M|,

by taking the minimal resolution of M and the usual
one-step syzygy bound. The v_i are zero for i<−t, with
some nonzero v_i for −t≤i≤t. For the first nonzero
index a we have v_{a+n}≤c(2t+1)|B|^{4t}|M| by the
first inequality. Apply §2 to H F with the index shifted
by a. Formula (3) proves (1).

## 4. The big dimension

Dropping just the last requirement in (2) gives the
known infinite big left finitistic dimension test. See
the Kostas and Dey–Šťovíček attribution and conventions
in [§1 of the compatible strings note](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md#1-what-finiteness-adds).
Here too one can require only countably generated
projectives and at most countable-dimensional values,
by §1 and the countable realization theorem.

For a direct construction, from arbitrary modules of
finite projective dimensions t_i→∞ take tensor homology
in degrees t_i on bounded representatives and a nonprincipal
ultraproduct. It factors through T_A since perfect complexes
contribute zero eventually even for arbitrary modules.
Its values in the negative degrees on S vanish by the
projective dimension bound and the value at S is nonzero
by minimality. Conversely a nonzero bounded-below minimal
acyclic projective complex gives arbitrarily large finite
projective dimensions by successive cokernels, with the
countable choice available as just proved.

These arguments require no relation between the rate of
growth of the first n terms and the dimensions of any
later, possibly infinite, terms.
