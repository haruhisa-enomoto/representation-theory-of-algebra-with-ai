# Modulated standardness over perfect fields and the inseparable obstruction

Date: 2026-10-12T13:00:25+09:00
Agent: OpenAI assistant in pi (constructing agent)
Status: proved/agent, using the identified classical inputs; no independent audit or owner verification; no novelty claim

## Scope and answer

The owner requested an attack on standardness of representation-finite module
categories over general fields, permitting an initial restriction to
characteristic different from two. This is a directed investigation within the
existing thread, not a manuscript assignment or new standalone campaign.

For the usual **k-linear modulated mesh** meaning of standardness, the answer
away from characteristic two is exact:

> Let k be a field of characteristic different from two. Every finite-dimensional
> representation-finite k-algebra has a modulated-standard module category if
> and only if k is perfect.

More generally, over a perfect field of any characteristic, modulated
standardness is equivalent to ordinary standardness after algebraic closure.
Thus descent creates no additional exceptions over perfect fields; in
characteristic two the geometric exceptions remain.

Over every imperfect field of characteristic p, an explicit local algebra of
dimension 2p with exactly two indecomposables obstructs even the existence of
coefficient-field lifts at vertices. In particular odd characteristic does not
remove the obstruction. This is an exact symbolic argument, not a computational
search; no QPA computations or data certificates were used or needed.

The positive proof uses BGRS over the algebraic closure, Iyama's associated
mesh theorem, and triviality of H¹ of a connected unipotent group over a perfect
field. It does not extend the BGRS local configuration proof directly.

## 1. Precise meaning of standardness

Let A be a finite-dimensional k-algebra of finite representation type. Use left
modules. Choose representatives X₁,…,Xₙ of all indecomposable finite modules,
and let C=ind A be the resulting k-linear category. Write R for its categorical
radical. Define

    D_X = End_A(X)/rad End_A(X),
    Irr(X,Y) = R(X,Y)/R²(X,Y).

The modulated AR data retain the division k-algebras D_X, the
(D_Y,D_X)-bimodules Irr(X,Y), the partial translation, and the duality/pairing
data obtained from almost split sequences. Their tensor category has D_X in
degree zero and Irr(X,Y) in degree one. Quotient by the quadratic mesh relations
coming from those pairings. Denote this mesh category by M_A.

Call A **modulated-standard over k** if M_A is k-linearly equivalent to C with
vertices identified, allowing compatible choices of the usual AR modulation.
The module category itself is the additive hull of C. This is not a claim that
C, without its additive hull, is abelian.

Iyama's Theorem 9.2 identifies the associated completely graded category with
the completed mesh category of the AR species. In finite representation type R
is nilpotent, so completion is immaterial. Thus

    M_A ≃ gr_R C.

Consequently the assertion to prove is precisely

    C ≃ gr_R C                                        (1)

as k-linear categories. Requiring the equivalence to induce the identity on the
associated graded category is no stronger: compose with the inverse of its
induced graded automorphism. This also makes the modulation and label
compatibility explicit.

Equivalently let M=⊕X_i and E=End_A(M). The categorical radical on the summands
is the Jacobson radical J of E. Equation (1) follows from a k-algebra isomorphism

    φ: gr_J E → E,       gr φ = id,

fixing the summand idempotents. Conversely (1) gives such an algebra
isomorphism, after adjusting its associated graded automorphism and labels.

A necessary condition is that every quotient End_A(X)→D_X have a k-algebra
section: in the mesh category, D_X embeds as the degree-zero endomorphisms.
This condition alone will refute the unrestricted imperfect-field assertion.

The k-linearity requirement is essential. Abstract ring-theoretic coefficient
fields which do not contain the specified copy of k do not suffice.

## 2. Descent of a radical grading over a perfect field

### Lemma

Let k be perfect, let E be a finite-dimensional k-algebra, and let K be an
algebraic closure. If E_K=K⊗_k E is isomorphic to its associated radical-graded
algebra, then E is isomorphic to gr_J E. The isomorphism can induce the identity
on the associated grading and fix any specified complete orthogonal system of
idempotents of E and its images in E/J.

### Proof

Because k is perfect, E/J is a separable semisimple k-algebra. Hence

    rad(E_K)=K⊗J,       gr(E_K)=K⊗gr(E).

Indeed K⊗J is nilpotent and the quotient K⊗(E/J) is semisimple. Put B=gr(E).
Its radical filtration is the degree filtration: B is generated over B₀=E/J
by B₁=J/J². The assumed isomorphism B_K→E_K is automatically radical-filtered.
Composing it with the inverse of its induced graded automorphism of B_K yields
an isomorphism φ with gr φ=id.

Let U be the affine k-group scheme of filtration-preserving automorphisms of B
which induce the identity on gr B=B. In graded coordinates an element has the
form

    u(b)=b+∑_(j>i) u_(j,i)(b),         b∈B_i.

The underlying matrices are unitriangular. The multiplication-preservation and
unit equations define a closed subgroup scheme of this unitriangular group.
In particular its geometric points are unipotent.

The grading gives a k-defined action δ_t(b)=t^i b on B_i for t≠0.
Conjugation δ_t u δ_t⁻¹ multiplies the block u_(j,i) by t^(j−i). All exponents
are positive, so conjugation extends to a morphism

    A¹ × U → U

whose value at t=0 is the identity automorphism, for every u. This assertion is
scheme-theoretic: the polynomial formulas satisfy the automorphism equations
for t invertible, hence identically; multiplication by t is injective in a
polynomial ring even when its coefficient ring has nilpotents. The matrices
remain unitriangular at t=0.

Thus U is geometrically connected: over K every point is connected to the
identity by the image of an affine line. Let V=U_red. Over a perfect field the
reduced subscheme of a finite-type group scheme is a smooth subgroup and is
geometrically reduced. It has the same geometric points and connectedness as
U. Therefore V is a smooth connected unipotent k-group. One can see smoothness
by the nonempty smooth locus over a perfect field and translation of a smooth
geometric point to every other point. Perfectness also ensures that products
of reduced finite-type k-schemes are reduced, so the group operations restrict
to V.

Now apply Serre, Galois Cohomology, III §2.1 Proposition 6:

    H¹(k,V)=1.                                        (2)

There is no cohomological-dimension restriction on this proposition; the
hypothesis is that k is perfect and V smooth connected unipotent.

For σ∈Gal(K/k), set

    c_σ = φ⁻¹ σ(φ) ∈ U(K)=V(K).

This is a continuous 1-cocycle. All coefficients of φ lie in a finite separable
extension, so continuity and finite definition cause no difficulty. By (2)
there is u∈V(K) with c_σ=u σ(u)⁻¹. Then φu is Galois-invariant, hence descends
to a k-isomorphism B→E inducing the identity on the associated grading.

Finally take orthogonal idempotents e_i of E with sum one, and their degree-zero
classes in B. The images q_i of these classes under the descended map satisfy
q_i≡e_i mod J. The element w=∑e_i q_i satisfies w≡1 mod J and

    e_i w = w q_i.

Thus w is a unit and conjugation by w sends every q_i to e_i. Since w∈1+J,
this final adjustment acts trivially on gr E. This proves the lemma. ∎

**Why the group-scheme qualification matters.** Automorphism schemes can be
nonsmooth in positive characteristic. We did not assume smoothness of U.
We used its reduced subgroup over a perfect field and the equality of K-points.
Also, we did not assert that every successive automorphism-filtration quotient
is automatically a vector group. Contraction supplies connectedness, and the
standard unipotent cohomology theorem supplies descent.

## 3. Base extension of an additive generator

### Lemma

Let k be perfect, A representation-finite, M an additive generator of mod A,
and K an algebraic closure. Then M_K is an additive generator of mod A_K.
In particular A_K is representation-finite and

    End_(A_K)(M_K) ≅ K⊗_k End_A(M).

### Proof

Every finite A_K-module N is defined over a finite extension L/k: choose
matrices for a k-basis of A and adjoin their finitely many coefficients. The
extension L/k is separable because k is perfect. Write N_L for a model.

For a finite separable extension, N_L is a summand of
L⊗_k Res_(L/k) N_L as an A_L-module. Explicitly, a separability idempotent
∑a_i⊗b_i of L⊗_k L gives a section

    n ↦ ∑a_i⊗b_i n

of the action map L⊗_k Res N_L→N_L. The separability identity makes the section
L-linear, and it commutes with the A-action.

Since Res N_L belongs to add M, it follows that N_L belongs to add M_L.
Extending to K gives N∈add M_K. A finite module M_K has only finitely many
indecomposable summands, so A_K is representation-finite. The endomorphism
identity is finite-dimensional Hom base change. ∎

This avoids needing an additional representation-type base-change theorem.
It also avoids falsely assuming that indecomposable A-modules remain
indecomposable over K: they can split, with multiplicities, and the proof allows
that throughout.

## 4. The perfect-field theorem

### Theorem

Let k be perfect and A a finite-dimensional representation-finite k-algebra.
Then A is modulated-standard over k if and only if A_K is standard over an
algebraic closure K. In particular, if char k≠2, A is modulated-standard.

### Proof

Choose M=⊕X_i, and set E=End_A(M). By Section 3, M_K is an additive generator
of mod A_K. It need not be basic.

Suppose A_K is standard. Its indecomposable category is a mesh category, graded
by path length. The radical is its positive-degree part and its powers are the
parts of degree at least the corresponding power. Taking the endomorphism
algebra of the sum of all summands of M_K, with their multiplicities, preserves
this radical grading: repeated indecomposables simply introduce matrix blocks
in degree zero. Thus E_K≅gr(E_K).

Section 2 gives E≅gr(E), inducing the identity on the associated grading and
fixing the idempotents belonging to the X_i. Passing to their corners yields
C≃gr_R C. Section 1 identifies this with modulated standardness.

Conversely if C is modulated-standard, E≅gr(E). Over perfect k radical formation
commutes with K-extension, so E_K≅gr(E_K). Select a full basic idempotent in the
semisimple degree-zero part of this grading. Its corner is radical-graded and
is the endomorphism algebra of a basic additive generator of mod A_K, up to
isomorphism. Applying the same mesh/associated-grading characterization over
K proves ordinary standardness of A_K.

Finally BGRS gives ordinary standardness of representation-finite algebras over
algebraically closed fields of characteristic different from two. Apply this
to A_K. ∎

The theorem covers nonsplit algebras: residue division algebras can be
noncommutative and arrow bimodules need not be one-dimensional over k. Those
data are retained in B₀ and B₁, rather than normalized away.

In characteristic two the equivalence remains valid, but BGRS no longer makes
its right-hand side automatic. This note does not classify descent forms of
all characteristic-two exceptions.

## 5. An obstruction over every imperfect field

Let char k=p>0 and choose a∈k\k^p. Put

    f=x^p−a,
    L=k[x]/(f),
    A=k[x]/(f²),
    u=f mod f².

Then f is irreducible, [L:k]=p, dim_k A=2p, u≠0 and u²=0.

### Finite representation type and its complete module list

Finite A-modules are finite-dimensional k[x]-modules annihilated by f².
The structure theorem over the PID k[x] says that every such module is a direct
sum of k[x]/(f) and k[x]/(f²). Thus the only indecomposables are

    S=L,          P=A.

They have k-dimensions p and 2p, and composition lengths one and two.
The algebra is local, uniserial and commutative, hence the endomorphism ring of
its indecomposable projective P is A itself. Its residue division algebra is L.

### The residue field has no k-algebra lift

There is no unital k-algebra embedding L→A. If y were the image of the class
of x in L, it would satisfy y^p=a. Modulo u the polynomial T^p−a has the unique
root x mod f in L, so y=x+uz for some z∈A. But in characteristic p,

    y^p = x^p + u^p z^p = a+u ≠ a,

because u²=0 and p≥2. Contradiction.

Any k-linear equivalence from an ordinary modulated mesh category would embed
the degree-zero division algebra L at the vertex corresponding to P into
End_A(P)=A. This is impossible. Therefore A is not modulated-standard.
This argument rules out any compatible choice of ordinary division-ring
modulation, not merely a selected choice of arrow representatives.

### Explicit species and what it loses

The almost split sequence is

    0 → S --i→ P --q→ S → 0,

where q is the residue map and i sends a residue class z to uz. It is almost
split directly from the complete module list: every map P→S is a scalar
multiple of q, noninvertible endomorphisms of S are zero, and the dual
factorization is analogous. We have

    qi=0,          iq=multiplication by u.

The AR species has vertices S,P, both division algebras equal to L, one regular
L–L bimodule in each arrow direction, τS=S with the identity residue-field
identification, and the mesh relation qi=0 at S. The AR pairing is the one
represented by i⊗q. It has no additional nontrivial scalar twist.

The categorical radical satisfies R³=0. Its square is nonzero only at (P,P),
where it is uA. Consequently its mesh category is the same as the indecomposable
category of

    A₀=L[ε]/(ε²),

viewed as a k-algebra. Both A and A₀ have exactly two indecomposables and the
same complete modulated AR data, but their module categories are not k-linearly
equivalent. The endomorphism ring of the nonsimple indecomposable in the second
category contains L, whereas that of the first does not.

This explicitly identifies information that ordinary species forget:
**the inseparable, nonsplit extension of a residue division algebra by the
endomorphism radical.** Even perfect knowledge of division rings, arrow
bimodules and quadratic mesh pairings does not restore it.

For p=3 and k=F₃(t), take a=t. The example is the six-dimensional algebra

    F₃(t)[x]/((x³−t)²).

It is in odd characteristic. Its scalar extension to an algebraic closure is
K[z]/(z^(2p)), itself representation-finite and standard for odd p. Thus even
geometric standardness does not descend over arbitrary imperfect fields.
Here radical formation does not commute with this inseparable scalar extension.

## 6. Exact field boundary away from two

For a field k with char k≠2, the following are equivalent:

1. k is perfect.
2. Every finite-dimensional representation-finite k-algebra is k-linearly
   equivalent, on indecomposables, to the mesh category of its AR species.

The forward implication is Section 4. In characteristic zero k is already
perfect. In positive characteristic the counterexample of Section 5 proves
the reverse implication for every imperfect k.

This answers the proposed universal statement in the ordinary k-linear species
sense. A broader theory allowing nonsplit local coefficient extensions or
higher structural data at vertices is not refuted, but would be a genuinely
richer notion than a mesh category built from division rings and irreducible
bimodules. Merely retaining both arrow valuations is not enough.

## 7. Sources, provenance, and verification boundary

The constructing argument above was developed in this session. The original
BGRS normalization proof was not independently rechecked, and no claim is made
that the perfect-field conclusion or its descent mechanism is new.

1. **Algebraically closed standardness.** Bautista–Gabriel–Roiter–Salmerón,
   Representation-finite algebras and multiplicative bases, Invent. Math. 81
   (1985), 217–285, p. 218 and §9. Readable local statements and the ray/mesh
   comparison are Bongartz, arXiv:1301.4088v2,
   `references/items/arxiv/1301.4088v2/source/arxiv-source.tex`,
   lines 319–334 and 974–1084. See also arXiv:2305.17418v1, §13.2.
2. **Associated mesh species.** O. Iyama, τ-Categories I: Ladders,
   Algebras and Representation Theory 8 (2005), 297–321,
   DOI 10.1007/s10468-005-0968-5. Definitions 5.1 and 9.1, Theorems 5.2
   and 9.2, and the proof in §9.2.2. Local text:
   `references/derived/text/iyama-tau-categories-i.txt`, lines 970–1070 and
   1722–1804. Theorem 9.2 and modulation formulas visually checked at
   `references/derived/pages/iyama-tau-categories-i/tau-categories-I_p22.png`,
   printed p. 318. The construction and proof use k-linear operations when
   applied to a k-linear module category; no separability assumption is
   needed to identify the associated graded category itself.
3. **Unipotent descent.** J.-P. Serre, Galois Cohomology, English translation,
   Springer 1997, Chapter III §2.1 Proposition 6, printed p. 128. Its standing
   perfect-field and smoothness conventions and its statement were visually
   checked at `references/derived/pages/Galois-cohomology_p139.png`.
   Reusable text:
   `references/derived/text/serre-galois-cohomology-unipotent-main.txt`.
   Original book is in
   `[local literature archive: sa/serre_jp/Galois-cohomology.pdf]`.
   The source explicitly warns that its vanishing theorem does not extend
   without perfectness. No hypothesis dim(k)≤1 was imported from the section
   title: Proposition 6 has none.
4. Standard finite-dimensional algebra and group facts used explicitly:
   semisimple algebras over perfect fields are separable; Hom commutes with
   field extension; separability idempotents split induction–restriction;
   reduced finite-type group schemes over perfect fields are smooth subgroups;
   idempotent systems congruent modulo a nilpotent ideal are simultaneously
   conjugate. The latter conjugation and the induction splitting were written
   out above; the reduction/smoothness reason is supplied in Section 2.

The source lookup found and prepared Borel's Linear Algebraic Groups in
`maths-papers/bi/borel_a/`, but only its front matter was read; it is not being
used as a checked theorem source. No external novelty search was completed.
The evidence is proved/agent, not proved/literature for the assembled theorem,
and not independently audited or owner-checked.

## Canonical implications

- Record the exact perfect-field characterization away from two, with the
  k-linear modulated definition and the inseparable family, at proved/agent.
- Record the characteristic-independent geometric descent criterion over
  perfect fields and the general radical-grading descent lemma.
- The arbitrary-field affirmative statement in ordinary species form is
  refuted, including in every odd positive characteristic over imperfect
  fields. This does not refute a richer theory that retains nonsplit local
  coefficient extensions.
- No manuscript is changed. No other thread's field scope is automatically
  upgraded; applications require their own hypotheses and transport checks.
