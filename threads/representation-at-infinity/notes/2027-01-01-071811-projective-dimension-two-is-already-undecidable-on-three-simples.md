# Projective dimension two is already undecidable on three simples

Date: 2027-01-01T07:18:11+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let k be any field. Denote the little and big left finitistic
dimensions by f and B.

**Theorem.** For every finitely presented unital k-algebra R
there is a connected split basic finite-dimensional algebra A
with three simples and radical cube zero such that

    1 ≤ f(A) ≤ B(A) ≤ 2,

    f(A)=2     iff R has a nonzero finite-dimensional module,
    B(A)=2     iff R has a nonzero module.

Both right dimensions are zero and
Dᵇ(A-mod)=thick(A⊕DA). The table construction is effective
on prime-field data and uniform over polynomial rings as
specified in §1.

Thus on prime-field tables interpreted over **any** fixed
field the following hold even with the stated promises.

* The test f=2 is Σ⁰₁-complete even with B=2.
* The test B=2 is Π⁰₁-complete even with f=1.
* Equality f=B is Σ⁰₁-complete and f<B is Π⁰₁-complete.
* There is no computable bound in the table length on the
  least size of a finite module of pd two when there is one.

This gives the least possible undecidable threshold on
either side. Indeed for any finite-dimensional algebra

    f≥1   iff   B≥1   iff   some right simple is absent
                                from the right socle of A.

If all right simples occur, a nonzero entry from a suitable
right socle kills a radical map out of each indecomposable
left projective in the final nonzero term of a minimal
resolution. The same argument works for arbitrary direct
sums. Here more explicitly, for a primitive idempotent e
one uses a nonzero a∈Ae killed on the right by rad A.
If there is an e with no such element then the map out of
Ae given by right multiplication by a basis of e rad A,
into finitely many copies of A, is an injective radical
map and its cokernel has pd one. This is an effective
test on prime-field tables, for example by extending to
an algebraic closure and using matrix equations for a
radical and primitive idempotents.

The proof refines the [three-vertex construction](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md),
§§2,5, and the [disk tests](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#2-tests-by-simple-summands),
§§2–3, both by Codex /root and proved/agent. We make
the square-zero ideal semisimple on the left and control
all columns beginning with degree zero. This also supplies
the column calculation needed for longer resolutions.

## 1. The three vertices

Over k or C=ℤ[t₁,…,t_d] use a presentation of R with
letters x₁,…,x_m and relations of degree at most two,
naming intermediate products, with m≥1. In polynomial
families we use the following uniform version of the
[choice of presentation](2027-01-01-064530-one-projective-resolution-construction-over-every-specialization.md#2-the-presentation-and-the-modules-in-the-formulas).
For each relation g use fresh p,q and replace g=0 by
g+pq=0, p=0, q=0. Put x₀=1. Let E consist of the span
of the arrays of coefficients of x_i x_j for the
relations, padded to length two, and the slides
x_i x₀−x₀ x_i. Use p x₀ and q x₀ for the two extra
linear relations. These arrays are a basis of a direct
summand, using the fresh pair entries first, the p0
and q0 entries next, and 0i for the slides. Thus all
tables below are free of fixed finite rank and specialize
over every field. Over a field one can instead choose
any basis for E.

Use the directed algebra Γ with vertices 0,1,2 and
arrows a_i:0→1 and b_i:1→2, 0≤i≤m. The paths of
length two span E* with b_j a_i given by evaluation
of position (i,j). Write P_i=Γe_i. For an R-module Z
the following complex, in degrees 2,1,0, resolves its
cokernel N(Z) minimally.

    P₂⊗Z ─∑ b_i⊗x_i→ P₁⊗Z ─∑ a_i⊗x_i→ P₀⊗Z.                           (1)

Here tensor with a space is over k. Indeed x₀=1 handles
exactness at vertex 1 and injectivity of the first map.
At vertex 2 the kernel of the second map consists of
tuples (z_j) satisfying ∑ f_{ij} x_i z_j=0 for f∈E.
The slides give z_j=x_j z₀, and the other equations
then hold by the relations. In particular N(Z) is
generated at 0 with spaces Z and Z^m at 0 and 1, so
it cannot be semisimple for Z≠0.

The functor N is exact and fully faithful, and its image
is closed under extensions. For exactness use (1) or
the coordinate eliminations just given. At vertex 1
the relations between the arrows on the generators
are exactly the graph of all x_i. This gives fullness
and faithfulness. A horseshoe resolution for an extension
has the displayed pattern of vertices with invertible
constant-arrow coefficients, which are triangular with
identity diagonal. Identify the three spaces by these
coefficients. The slides in the zero composite make
the two arrow tuples agree. The other equations make
them an R-action. This also shows that exact sequences
in this image are read back exactly at vertex 0.

Let D_a be the right Γ-module with one-dimensional spaces
at 1,0 and only a₀ acting by the identity. Use D_b at
2,1 with b₀ in the same fashion. With S_i the left
vertex simples, set

    I = ⨁_{i=0}² (S_i⊗D_a)² ⊕ (S₁⊗D_b),
    A = Γ⋉I,                  I²=0.

Thus Γ acts on each side of I, and I is semisimple
on the left. This proves the radical bound. All simples
are in the left socle, giving the two opposite dimension
assertions by the initial socle test. The projective
cover of DA uses Ae₁ because of the right socle at 1
from D_b. The degree-one copies in D_a yield at least
two direct summands of every simple type in rad(Ae₁)
that are independent modulo (rad A)²e₁. Each simple
occurs only once in the socle of DA, so one copy of
each type lies in Ω DA and splits off there. This
proves the thick generation statement. These arguments
still work with additional bimodule summands of I.

## 2. Low degrees in a general square-zero extension

For later use allow additional finite bimodule summands
of I and keep A=Γ⋉I. Let F be a minimal finite-length
projective resolution of a left module Y, allowing
arbitrary multiplicities, and use

    C=Γ⊗_A F,        0 → I⊗_Γ C → F|_Γ → C → 0.                        (2)

For a direct summand S₁⊗D of I one has

    H_n(D⊗_Γ C)=0                       (n≥1).                         (3)

Indeed S₁ has infinite pd since it splits off its own
first syzygy by D_a. A simple submodule arising from
a cycle in the indicated summand of I⊗_Γ C_n therefore
lies in the radical of the kernel of the differential
on F_n. Otherwise projecting to the top splits it off
that kernel, which has finite pd. This radical is the
image of (rad A) F_{n+1}. On projecting to the indicated
summand in F_n, the old radical acting on ideal entries
of the differential contributes zero, since the summand
is direct and S₁ is simple. Two ideal factors give zero.
The result is exactly the image of the differential on
S₁⊗D⊗_Γ C. This proves (3).

Write the terms of the minimal complex C as

    C_n=P₀⊗U_n ⊕ P₁⊗V_n ⊕ P₂⊗W_n.

Its differential has components α_{n,i}:V_n→U_{n−1}
on a_i, β_{n,i}:W_n→V_{n−1} on b_i and components
W_n→U_{n−1} along length-two paths. By (3) for D_a,D_b
the maps α_{n,0},β_{n,0} are injective for n≥1 and
bijective for n≥2.

For each j≥1 use the spaces U_j,V_{j+1},W_{j+2}
as a column identified by those bijections. Use also
a column j=0 with **im α_{1,0}** in place of U₀ and
with V₁,W₂. The slides in the zero composite give

    α_{j+1,i} β_{j+2,0} = α_{j+1,0} β_{j+2,i}.

In particular even at j=0 every α_{1,i} has image in
the indicated space. The remaining equations give an
R-module Z_j on each column as for (1), with exactly
the complex (1) inside the column.

The terms of length two from W_{j+2} go only to U_{j+1}
in the next column. Thus columns indexed at least j form
a subcomplex C^{≥j}. The quotient C/C^{≥0} has just
degree zero and the term P₂⊗W₁ in degree one. Its
differential is injective by β_{1,0}. Adding columns
in descending order now gives

    H_j C ≃ N(Z_j)                      (j≥1).                          (4)

Indeed each added quotient is a resolution with homology
only in its starting degree, below those of the preceding
subcomplex. The final quotient similarly has only
degree-zero homology. This accounts for every term of
C, in particular for all possible degree-two terms
when the higher columns vanish.

## 3. The exact threshold

Return to the displayed I in §1. By (2) and the vanishing
of H_j F for j≥1, the module H_j C embeds in
H_{j−1}(I⊗_Γ C) for j≥1. The latter is semisimple.
Consequently (4) forces all Z_j for j≥1 to vanish.
Now C, and hence F, ends by degree two. It reaches
degree two exactly when W₂ is nonzero, giving a nonzero
Z₀. Finite Y gives finite Z₀.

Conversely, for each nonzero R-module Z lift (1) by
inducing the terms to A. Tensoring (1) with I gives
only exact disks, since the constant coefficients are
identities. Therefore the induced complex is a minimal
resolution of the inflated N(Z), of length two. For
the unconditional lower bound, multiplication by b₀
gives a radical injection Ae₂→Ae₁, since on the ideal
parts it uses the identity from D_b. Its cokernel has
pd one. This proves the theorem.

For the effectiveness assertions, use the two input
presentations and reductions of [the pd-three calculation](2027-01-01-062035-projective-dimension-three-is-undecidable-with-radical-cube-zero.md#6-computational-consequences),
§6, at proved/agent status. There the nonzero finite-module
test realizes halting with nonzero arbitrary modules
always, and the nonzero arbitrary-module test realizes
nonhalting with no nonzero finite modules. The upper
bounds follow from [finite certificates](2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md#1-a-finite-test-and-its-quantitative-consequence)
and [finite-module descent](2027-01-01-064729-prescribing-both-infinite-finitistic-dimension-loci-over-every-field.md#2-necessity-and-field-extensions).
For the size assertion a finite Y of pd two has
|Z₀|=|V₁|≤|ΩY|≤|A| |Y|, using dimensions over k.
Thus the unbounded-time lower bound in that reduction
applies as well.
