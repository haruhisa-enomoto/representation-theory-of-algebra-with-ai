# The Euler forms of the self-embedding and the Cartan group of the ordinary algebra

Date: 2026-12-16T10:37:36+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Fix a field k. Write C_R for the ordinary Cartan matrix with columns the
composition vectors of the indecomposable projective left modules. Its
cokernel is over ℤ. We use left modules, composition order, cochain shifts
and derived operations throughout.

**Theorem.** Every finitely generated abelian group occurs as coker C_R of a
connected split basic finite-dimensional k-algebra R with

    id(_R R) < ∞,             id(R_R) = ∞.

For a finite group either sign of the determinant can be prescribed. In
particular determinant 1 is possible, and every integer occurs as a
determinant. Equivalently the group in the first assertion can be taken to
be K₀ of the ordinary left singularity category (the Verdier quotient,
without adding retracts). Indeed the two free groups in the presentation by
C_R are K₀ of the perfect and bounded finite derived categories in their
projective and simple bases.

There are two reasons. The self-embedding on the heart can be kept fixed
while its derived enhancement realizes **every invariant integral Euler
form**. The ordinary algebra sees the sum of this form and a translate of
its transpose. In the original seventeen-vertex construction this calculation
gives Cartan corank exactly fifteen. The rank of that particular Cartan
kernel is a choice in the construction.

## 1. Any invariant pairing

We use the [simplified construction](2026-12-12-gorenstein-symmetry-simplified-proof.md)
and refer also to the mathematical TeX
at blob `11404ec4e6920edeb5be5e63d2121afd02d97a41`. We specify the changes
to its existence proof. All constructions work separately over each field.

Fix q ≥ 13 line **vertices** and the four outside vertices p,o,q_out,t.
Write n=q+4. Use Part 1 of the simplified construction with q−1 steps.
The common multiplicity on the line is a=m^(2q), for any sufficiently
large integer m, which can be taken even. Write z for the column of
multiplicities away from p, in order o,q_out,t followed by the line. Let
l be the ones column of length n−1 and σ=lᵗz. Thus

    z=(1,1,1,a,…,a)ᵗ,       σ=3+qa,       T = [ 1     lᵗ    ].
                                                [ z   I+zlᵗ  ]

Here T has the images of the simples as columns. The original proof uses twelve
steps as a lower bound for fitting the polynomial comparisons. More
explicitly, give every step its own slot, with one auxiliary slot as before.
Use the same laws of lengths two and six, on every interval of the indicated
length, and the same split names and stacked coefficient tests for *all*
intervals. The normalization calculations have cost at most twelve. The
stack calculation for any longer J uses the names for its parts and at
most two cuts, independently of its length. Reading a row still reads the
whole context of the subinterval in J. Slides still compare adjacent
placements. With q fixed all the numbers of positions, intervals and row
families are fixed. The count of names is O(m) before padding, and the
count of rows per interval is at most c(q)m² + c(q,b)(m+1), with b the
number of blocks. Choose b first larger than c(q), then m. No test or
matrix equation requires an upper bound on q. These are the only changes
to the [ordinary presentation](2026-12-12-191727-one-auxiliary-slot-for-all-intervals-of-a-17-vertex-presentation.md).

Let A and F be the resulting ordinary algebra and embedding, fixed from now
on. For a smooth connective dg enhancement L with H⁰L=A, write E for the
Euler matrix on the simples in D_fd(L), the category of modules of finite
total cohomology. A lift f as in the construction must satisfy

    Tᵗ E T = E.                                                    (1)

Indeed f preserves all graded maps and acts by T on the Grothendieck group
of the bounded standard t-structure. Smoothness makes these finite objects
perfect, so the Euler sums are finite.

**Realization lemma.** Every integral matrix E satisfying (1) occurs with
this A,F and a fully faithful dg matrix substitution f on all of D(L).
One needs generators only in degrees 0,−1,−2,−3. The degree-zero arrows
are unchanged.

For a reduced diagonal write counts with rows the input and columns the
output of a projective bimodule symbol [i,j]=Ae_j ⊗ e_i A. The alternating
count is the Euler matrix. Pairing the reduced diagonal with
Hom_k(S_i,S_j) counts precisely these generators with their homological
signs, whether or not the resolution is minimal.

Keep the [comparison of diagonals](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md)
through its projective error U. Thus E₁ is the alternating count through
the relation symbols, Γ is substitution on projectives and

    counts(ΓP) = Tᵗ counts(P) T,          counts(U) = Tᵗ E₁ T − E₁.

In the [two-term elimination](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md)
choose W₀,H₀ with count difference E₁−E. The only use of their specified
difference in the proof is the isomorphism on complements (TeX lines
2946–2959). Its required equality still holds by (1). All paths into and
out of the common positions work for arbitrary finite lists of symbols.
In particular the choices depending on W₀,H₀ use a fixed finite number of
copies and perturbation terms before the large multiplicity N is chosen.
Take N a sufficiently large multiple of 16 and the size of I′ as there.
Put

    J = [ 0   −lᵗ ],      counts(H₊) − counts(W₊) = N J.
        [ l    0  ]

Through degree −2 the construction now has Euler matrix E+NJ. Its
comparison is a quasi-isomorphism by exactly the same elimination and
lifting.

We cancel the contribution of the auxiliary summands in the
next degree. Run **only the auxiliary block** of the elimination again,
with the same N, no other rows or columns and no error U. This gives
a complex D₊′:W₊′→H₊′ on fresh copies of the same symbols, with a
chain homotopy equivalence

    Γ(W₊′ → H₊′) → (W₊′ → H₊′).

To see this directly, use the seven identity positions and the two exchanges
with zero perturbation. Their inverse exists. The factorization through the
sixteen positions now needs at most 8N+N/16+N/|I′| terms, so the Schur
complement is D₊′ itself. All other blocks cancel by isomorphisms. In
particular this calculation needs no additional identities on the relations.

Adjoin H₊′ as closed generators of degree −2 and W₊′ in degree −3 with
differential D₊′, lifting its degree-zero coefficients to paths. Lift the
two components of the displayed projection by the same procedure, linearly
in the new letters. On W₊′ the discrepancy in the chain rule is linear in
H₊′ with degree-zero coefficients reducing to zero over A, since the
projection is a chain map. In the space of words linear in one such letter
the kernel of reducing the coefficients is generated by the old relations
on either side. Replace each such relation by its degree −1 primitive,
with the differential sign, to correct the discrepancy. These corrections
differentiate to zero after reducing the word derivative on both sides,
since each word contains two negative letters. The reduced diagonal and
its comparison thus acquire precisely the displayed direct summand in
homological degrees four and three. Its Euler contribution is −NJ.
The reduced comparison remains invertible, hence so does the counit
before reduction. The triangular word resolution, connectivity and local
finiteness are unchanged in their hypotheses. This proves the lemma.

In particular the Euler matrix can vanish identically. The extra degree
has mathematical content here. For maps between simples concentrated
through degree three, an expanding Perron eigenvector cannot be in the
Euler radical by [the degree-three bound](2026-12-12-140700-a-reciprocal-eigenvalue-for-a-fully-faithful-action-in-three-extension-degrees.md).

## 2. The Euler pairing on the other side of the gluing

For the enhancement of §1 take four layers, numbered 0 through 3, in the
[window and graph construction](2026-12-12-182911-two-localizations-of-the-same-three-layers.md).
In general take h+1 layers for maximum generator weight h≥2. The relative
word resolution at layer i keeps right terms of weight ≤i and derivative
terms of total left and generator weight ≤i. Its free cells start at 0
or at the weight of a generator, hence all are present. Folding gives the
full resolution. Use all adjacent link cones K_{v,i}, 0≤i<h. The graded
pieces of the weight filtration still have one degree each, so the sum
P of K_{v,i}[i] is tilting in the kernel. Link inversion on the heart uses
only weight zero and the boundaries at weight one. The three-term tests
for membership in the image still use layers 0,1,2, after all links have
been tested. The matrix substitution still preserves weights. The graph
correction uses only the tilting kernel, the two compact localizations and
the row description of T on layer zero. Thus it applies without change.
In particular for B the window, S its Serre functor and j repetition,
we have a perfect adjunction G₀ ⊣ F₀ with

    F₀ j ≃ j f,           G₀ F₀ j → j invertible.

Use the [arrow gluing and passage to an ordinary algebra](2026-12-12-181653-one-omitted-object-gives-strictness-through-passage-to-an-ordinary-algebra.md).
Choose G=G₀[1−d], F_B=F₀[d−1], for d sufficiently large of either parity.
Write ε=(−1)^d. In the smooth proper category C of triples

    (U,V, (u,b): S⁻¹U ⊕ GU → V)

let A₀ be the sum of the window representables, s(X)=(X,0),
L_X=(X,S⁻¹X,(1,0)), and

    𝒰=thick(L_{A₀},s(SP)),        Z_X=(jX,GjX,(0,1))  for X in D_fd(L).

Write Λ for inverse Serre in C. We have Λ𝒰⊂𝒰, and Z_X is left
orthogonal to 𝒰. For a simple X it is outside the right orthogonal,
since f misses X. These give the required strict inclusion and hence
the two asserted regular dimensions after passage to an ordinary algebra.

The important calculation is for *two* such objects. In the mapping
fibre the second component of the arrow is invertible. Eliminating it
leaves a zero map from RHom_B(jX,jY) to RHom_B(S⁻¹jX,GjY). Serre duality
and adjunction give

    RHom_C(Z_X,Z_Y) ≃ RHom_L(X,Y) ⊕ D RHom_L(Y,fX)[−d].           (2)

Consequently the pairing on the classes of Z_{S_i} is

    C_ε = E + ε (E T)ᵗ.                                           (3)

We prove that the ordinary algebra R can be taken connected split basic,
with

    coker C_R ≅ coker C_ε,                det C_R = det C_ε.       (4)

Here R is the opposite endomorphism algebra of the final tilting generator,
as in the simplified proof. We give the lattice and generator details
because (4) retains torsion and sign.

### The lattices before the universal extensions

Let b=(h+1)n. On K₀(C) the Euler pairing is unimodular of determinant
one. Indeed the two vertex inclusions (X,0) and (0,X) give a triangular
pairing with the directed window on its two diagonals. The vertex
representables of the window give triangular matrices with ones on the
diagonal. In these coordinates the source and target determine the class
of a triple.

The classes of the summands of L_{A₀} and s(SP) span a primitive lattice
U of rank b+hn in K₀(C). Modulo the graph (x,S⁻¹x) one has a copy of
K₀(B), by taking the difference between the target and S⁻¹ of the source.
The additional generators there are up to sign exactly the adjacent
differences of the representable basis vectors. These are independent
and have free quotient of rank n. The classes of Z_{S_i} also span a
primitive lattice V of rank n, since source evaluation followed by the
vertex Euler vector on layer zero sends them to the standard basis.

For clarity these generators of U are the classes of the indecomposable
summands of a basic silting object. Each link cone K_{v,i} has local
endomorphism algebra with residue k. On the copy of the representable
P_{v,i} mapping to the cone, an endomorphism acts by a scalar since
Hom(P_{v,i},K_{v,i})=k. A map acting by zero factors through the
connecting map to P_{v,i+1}[1]. Any map from the latter back to the cone
has zero composite to P_{v,i+1}[1], since the next map, the shifted
link, induces an injection on its scalar endomorphisms. The kernel
therefore squares to zero. Distinct classes above are independent. Choose
the shift r of s(SP) and then d large enough that the extra term in the
endomorphisms of L_{A₀} and the crossings vanish also in degree zero.
The other diagonal consists of the window endomorphisms. This gives the
assertion about summands. Their classes generate K₀(𝒰) by the ordered
extensions of shifts of a silting object (Part 4 of the simplified proof),
and independence in K₀(C) gives injectivity.

In particular the ambient Λ preserves U in both directions, since it
is integral invertible and sends U into U. For example apply
Cayley–Hamilton with constant coefficient ±1. Left orthogonality and
Serre duality now give orthogonality on both sides for U and V. By the
ranks and primitivity each is the full lattice annihilating the other.
This is where equality on the level of classes coexists with strict
containment of the categories.

For a unimodular lattice W with these two primitive sublattices the
cokernels of their restricted pairings are both W/(U+V). In fact the map
from W to U* given by pairing is onto, with kernel V, and likewise in the
other direction. If one pairing is singular both are. Otherwise the index
of U+V is the absolute determinant of each restriction. The product of
the two determinants equals the square of that index since det W=1, so
their signs agree too.

### Passage to an ordinary algebra

At every amplitude reduction a single exceptional v is added with
RHom(old,v)=0. Thus the Euler matrix on 𝒰 gains a triangular unit
block, leaving both its determinant and its cokernel unchanged. To see
that the indicated bases stay integral and split, write the old basic
generator as ⊕u_i and w for the prescribed shift of v. Take bases of
Hom(w,u_i[1]) separately. The new tilting or silting summands occur in
triangles

    u_i → W_i → w^{m_i} → u_i[1],

together with w itself. This is a unimodular basis change. Indeed
Hom(u_i,W_j)=Hom(u_i,u_j) in degree zero, and every map u_i→u_j
extends to W_i→W_j by the basis property. Restriction gives a surjective
endomorphism map End(W_i)→End(u_i). Its kernel factors through the
displayed map to w^{m_i} and squares to zero since all maps w→W_i have
zero composite to w^{m_i}, again by the basis property. Thus the new
summands are split indecomposable, and class independence distinguishes
them. The old classes together with v remain independent by the
semiorthogonal gluing. They generate by the same silting argument.

These categories stay connected. The L_X on individual representables
are connected by the degree-zero arrows and links of the window, as seen
by source evaluation and the functor X↦L_X. The matrix units connect the
levels and survive, since the prescribed diagrams on simple inputs see
them. Every additional summand s(SP_i)[r] has a nonzero graded map from
the L_X, detected by RHom_B(A₀,SP_i). Each subsequent exceptional v has
a nonzero map to the preceding category by its defining duality. An
orthogonal product decomposition would therefore place the whole
generating collection in one factor. At amplitude zero the Euler matrix
in the tilting basis is the Cartan matrix with the chosen convention
(or its transpose with the other convention). This proves (4).

## 3. Original parameters

Without the changes in §1 the count in the proof gives E=NJ, where N
is the number of auxiliary copies in the two-term elimination. On the two
coordinates x_p and the sum of the other coordinates the matrix in (3)
is N times

    [ −εσ           −1+ε ]
    [ 1−ε(1+σ)       ε   ].

The coordinate map is split surjective over ℤ. The last entry is a unit
before multiplication by N. Thus for q=13 the ordinary Cartan cokernel is

    ℤ^15 ⊕ ℤ/N ⊕ ℤ/(Nδ),      δ = σ if d is even, σ+4 if d is odd.

In particular the auxiliary multiplicity has a visible effect on torsion.

## 4. Arbitrary Cartan group

Take any even symmetric integral matrix X, allowing degeneracy and size
zero. Even means all diagonal entries are even. We arrange coker C_R ≅
coker X and det C_R = (−1)^u det X, for any sufficiently large integer u.
For a prescribed group, take X to be a sum of zero lines and the
tridiagonal matrices with 2 on the diagonal and −1 adjacent to it, of
size t−1 for cyclic factors of order t>1. The consecutive relations express
the generators as successive multiples of the first, with last relation
t times the first. The determinant is t by the two-term recurrence.

Choose q by n−1=q+3=5+size X+2u and take m even and sufficiently large.
In particular 8 divides qa. Write H for the hyperbolic plane with diagonal
zero and off-diagonal entries 1. Put

    Q₀ = (−I₃) ⊕ H ⊕ X ⊕ H^⊕u,
    w  = (1,1,1,2,−qa/4,0,…,0)ᵗ,               η = −wᵗ Q₀.

Then wᵗQ₀w=−σ and w is characteristic, meaning
yᵗQ₀y ≡ wᵗQ₀y modulo two for every y. Also ηw=σ. There is an integral
basis change P with Pz=w and ηP=lᵗ. Indeed split off the first unit
vector e on both sides since both functionals take it to 1. In the two
kernels z−σe and w−σe are primitive, since their second coordinate
is 1. Send one to the other by an isomorphism of the kernels and fix e.
Consequently Q=PᵗQ₀P satisfies

    Qz=−l,                         Q_ii odd for every i.

Now take d even in §2. Put c=(1−σ)/2 and choose D with

    D+Dᵗ=Q+llᵗ,                Dz=Dᵗz=−c l.

For existence first split the symmetric matrix as D₀+D₀ᵗ using its even
diagonal. Then y=−c l−D₀z satisfies yᵗz=0. Add yeᵗ−eyᵗ to D₀, where
eᵗz=1, to give the required D. Define

    E = [ c         lᵗ ],        ET = [ c+σ    (c+1+σ)lᵗ ].
        [ (c−1)l    D  ]              [ −l        D−llᵗ   ]

Multiplication by Tᵗ on the left of the second matrix recovers E. Hence
§1 realizes this E, and (3) gives

    E + (ET)ᵗ = [ 1     0 ].
                [ l     Q ]

The unit can be eliminated over ℤ. Since Q₀ has the same cokernel as X
and determinant (−1)^u det X, formula (4) proves the theorem.

## Canonical implications

The Cartan group and even its triviality impose no restriction on
existence of a counterexample in the stated fieldwise sense. The proof
uses the existing [full faithfulness mechanism](../CLAIMS.md#251-a-proper-self-embedding-of-the-full-derived-category-of-a-smooth-connective-algebra),
but the Euler form is a freely variable invariant subject to (1) when a
fourth homological degree is allowed. No bound on the size of R or the
finite injective dimension is inferred.
