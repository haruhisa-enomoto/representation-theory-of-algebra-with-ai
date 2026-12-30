Date: 2026-09-19T23:06:22+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side checks, without an independent audit

# Finite flatness and mesh normal forms

The common multiplicative-basis proof can construct its mesh deformations
inside a finite truncated path algebra. Completed path algebras, closed
relation ideals and separation arguments are unnecessary. The same finite
dimension comparison proves freeness over polynomial parameter rings;
replacing dimensions by lengths gives a version over Artinian coefficient
rings, including Z/4.

The dimension comparison itself is the one already used in
[the completed flatness proof](2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md),
Section 4. The new point is a finite cutoff whose extra relation columns
vanish before that comparison is applied. Polynomial freeness was also
proved in the existing deformation package. Here one generic fibre
suffices, over any field, and the Artinian argument handles coefficients
which are not algebras over the residue field.

We use right modules and left-to-right path composition. The only
homological hypothesis is the exactness of the indicated first-arrow
resolutions. For the full graded module category in the common proof,
these come from almost split sequences after graded realization. No such
hypothesis is asserted for its stable object-deletion quotients.

The later [direct normalization proof](2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md)
replaces the relation-row changes in Section 4 by corrections of arrows
inside the category. A final ideal-generation argument handles rigidity
without a known associated grading; when that grading is known, it too
is unnecessary. Sections 1–3 below remain the flatness input for arbitrary
mesh families and coefficient rings.

## 1. A finite flatness lemma over a field

Let k be a field, Q a finite quiver and m its arrow ideal. Suppose

```text
C=kQ/(r_1,…,r_t)
```

is finite-dimensional and graded, with each r_i homogeneous of degree
at least two and with specified endpoints. Assume its first-arrow
relation presentations are exact:

```text
0 → ⊕_(r:i→j) C(j,-) → ⊕_(a:i→j) C(j,-)
  → C(i,-) → k_i → 0.                                  (1.1)
```

Here k_i is the simple at vertex i. The arrow map multiplies by a on
the left, and the relation map uses the suffixes in the unique expression
of a relation as a sum of first arrows times paths.

Choose N with C_d=0 for d≥N. For parallel f_i of degree strictly greater
than deg r_i, put

```text
B=kQ/(m^(N+1), r_i−f_i).                                (1.2)
```

**Proposition 1.** The natural map C→gr_m B is an isomorphism. Every
chosen homogeneous path basis of C gives a filtered basis of B. The
first-arrow presentations for B are exact with zero left kernel;
in particular, gl.dim B≤2.

**Proof.** The leading terms give a graded surjection C→gr_m B.
Consequently m^N B=m^(N+1)B=0. This is established before using any
relation presentation for B.

Every truncation relation has length N+1. Its suffix after removing
the first arrow has length N and is therefore already zero in B.
Thus those additional relations contribute zero columns to the
first-arrow map. The columns of r_i−f_i alone present the kernel of
the arrow map. To see this explicitly, express a relation as a sum
of contextual defining relations p(r_i−f_i)q and truncation terms.
When p has positive length, stripping its first arrow leaves a
multiple of r_i−f_i, hence zero in B. When p is an identity, the
term gives the stated relation column multiplied by q. Truncation
terms have zero suffix. We obtain an exact sequence of the shape
(1.1), possibly with a left kernel K_i.

Let H and H_B be the matrices of dimensions of the corners of C and B.
Let M and R count arrows and defining relations, respectively, by source
and target, and put Z=I−M+R. Finally let K record the dimensions of
the corners of the K_i. The original resolutions and the new exact
sequences give

```text
ZH=I,                 ZH_B=I+K.
```

Since Z and H are square, H=Z^(-1). The leading-term bound gives H_B≤H,
entrywise, whereas

```text
H_B=H+HK≥H.
```

Hence H_B=H, K=0, and the graded surjection is an isomorphism. Lifting
a homogeneous path basis proves the basis assertion. The arrow ideal
is nilpotent and the quotient by it is the product of the vertex fields,
so it is the radical; (1.1) for B resolves all its simples. ∎

The extra one in the cutoff N+1 is useful: it makes the truncation
suffixes vanish before exactness at the arrow term is invoked.

## 2. Polynomial families and arbitrary base change

Fix a homogeneous path basis of C. Put independent variables on the
coefficients of any chosen higher parallel paths of length less than
N+1, let R=k[t_1,…,t_s], and form

```text
B_R=RQ/(m^(N+1), r_i−f_i(t)).                            (2.1)
```

**Proposition 2.** The fixed path list is an R-basis of B_R. It remains
a basis after every base change R→T to a commutative k-algebra T.

**Proof.** Homogeneous reduction modulo the r_i expresses each path as
a combination of the chosen basis paths of the same degree plus
contextual relations. Replacing r_i by f_i(t) increases the degree.
Repeating terminates at the cutoff. Hence the path list spans B_R,
without dividing by any polynomial parameter.

Over the fraction field k(t_1,…,t_s), Proposition 1 makes this list a
basis. An R-linear relation among the paths therefore has all its
coefficients zero in that field, and hence zero in R. This proves
freeness. Tensoring the presentation and its free basis with T proves
the base-change assertion. ∎

Taking T=k[ε]/(ε²) gives first-order mesh deformations immediately.
The argument applies over finite fields as well as infinite fields;
no density of k-rational parameter values is used. It is a
same-characteristic base-change argument. The ring Z/4 is covered by
the following separate statement, not by regarding it as an F₂-algebra.

## 3. Artinian coefficients and mixed characteristic

Let S be a commutative Artinian local ring, n its maximal ideal,
k=S/n, and choose e with n^e=0. Suppose C over k satisfies (1.1).
Choose relations ρ_i∈m²(SQ) with the prescribed endpoints such that

```text
ρ_i modulo n = r_i + terms of degree greater than deg r_i.
```

No free homogeneous lift over S is assumed. Set T=eN+1 and

```text
B=SQ/(m^T, ρ_1,…,ρ_t).                                 (3.1)
```

**Proposition 3.** Every homogeneous path basis of C lifts to an
S-basis of B, corner by corner. The reduction B/nB has associated
grading C. The first-arrow presentations over B, ending in the
vertex modules S_i≅S, are exact with zero left kernel.

**Proof.** Write B̄=B/nB. It is already truncated, so the leading-term
surjection C→gr_m B̄ gives m^N B̄=0: all graded pieces from degree N
on vanish, and the filtration ends at T. Thus

```text
m^N B ⊆ nB,       m^(eN)B ⊆ n^e B=0.
```

The suffix of every truncation relation of length T=eN+1 is therefore
zero in B. The contextual-relation argument of Proposition 1 supplies
the first-arrow exact sequences, with possible left kernels K_i.

Let ℓ=length_S S, and now let H_B and K record S-lengths. The same
matrix Z as before satisfies

```text
ZH=I,                 ZH_B=ℓI+K.
```

Every corner of B̄ has dimension at most the corresponding entry of H.
Lifts of a basis of that corner generate the corner of B by Nakayama's
lemma. Consequently H_B≤ℓH. On the other hand,

```text
H_B=ℓH+HK≥ℓH.
```

Equality follows, with K=0. The bounds
H_B≤ℓ dim_k B̄≤ℓH also force dim_k B̄=H cornerwise. Thus
C→gr_m B̄ is an isomorphism. Any chosen homogeneous path basis
spans B̄ and, by Nakayama, B. The resulting surjection from a free
S-module onto each corner has equal lengths on both sides; it is
an isomorphism. ∎

The modules S_i in this proposition need not be simple. In particular,
the proposition does not assert global dimension at most two over
Z/4.

For the positive filtered version, choose homogeneous coefficient
lifts r_i^S of the r_i. First apply Proposition 3 with ρ_i=r_i^S.
The resulting graded algebra C_S is free with the chosen path basis;
its graded pieces of degree at least N vanish by Nakayama. The
untruncated homogeneous quotient SQ/(r_i^S) has the same property:
each degree is a finite S-module whose reduction is C in that degree.
Thus it is the same finite algebra C_S.

Next take ρ_i=r_i^S−f_i with f_i strictly higher in degree over S.
There is a graded surjection C_S→gr_m B. Both sides have total
S-length ℓ dim_k C, by Proposition 3, so this map is an isomorphism.
In particular m^N B=0, and the larger initial cutoff can afterwards
be replaced by N+1. This proves the filtered flatness statement
without assuming the freeness of the homogeneous lift in advance.

For S=Z/4 one may take e=2, so the initial cutoff is 2N+1.

## 4. All mesh normal forms are finite

Return to the full graded mesh category C in the common proof. Its
relations r_Y are quadratic. If E is a finite category with radical J
and gr_J E=C, then J^N=0. Lifting its arrows gives a presentation

```text
E ≅ kQ/(m^(N+1), r_Y+u_Y),       u_Y∈m³.                (4.1)
```

Indeed, express every mesh error using higher paths. The resulting
finite quotient surjects onto E. Its associated grading is a quotient
of C, so the dimension bound makes the surjection an isomorphism.
This is also the presentation lemma in
[the rigid-quotient proof](2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md),
Section 1, with a harmless larger cutoff.

Work in the single finite path algebra F=kQ/m^(N+1). At degree n≥3,
an arrow change of degree n−1 removes the image of the mesh derivative.
Keep the chosen residual path representatives p_i for its cokernel.
The remaining literal error in row Y is a sum

```text
h_Y=Σ c_(Y,Z,p,q) p r_Z q,       |p|+|q|=n−2.
```

Subtract the corresponding multiples of the current relation rows
R_Z from R_Y. These simultaneous row changes preserve the generated
ideal: their operator is 1−U, where U raises path degree by n−2≥1,
and its inverse is the finite sum 1+U+U²+⋯. Arrow substitutions also
have finite inverses because they are the identity in degree one and
strictly increase the degree of every correction.

Previously retained words have degree d≥3. Substituting an arrow
correction changes them only in degrees at least n+d−2>n; using
them in the row changes has the same bound. Thus the induction
continues without altering earlier residual coefficients. It ends
at degree N, with the presentation

```text
C(λ)=kQ/(m^(N+1), r_Y−Σ_i λ_i(p_i)_Y).                 (4.2)
```

Propositions 1 and 2 give the same path basis for every fibre and for
the universal parameter family. Diagonal arrow rescalings preserve
m^(N+1), so the existing same-support comparison applies unchanged.
Fixed linear splittings of the derivatives and the finite inverses
above also make all normal-form operations polynomial in parameters.

Thus the common proof uses finite module lifting, finite relation
normalization, and finite free coefficient families throughout. Its
first-order mesh construction is a base change of (2.1).

For comparison with older statements, completed presentations give
the same algebras. For every cutoff L≥N+1, Proposition 1 applies to
the truncated formal higher terms and yields m^N=0 and the same
dimension. The surjective transition maps between these finite
quotients are isomorphisms. Their inverse limit, namely the quotient
by the closed relation ideal, is therefore already the quotient with
cutoff N+1. In the mesh case it has normal form (4.2). This
observation is unnecessary for the finite proof.

## 5. Scope of the simplification

The non-two route already normalized finite presentations without
assuming flatness of arbitrary mesh perturbations. It does not need
a new detour through Proposition 1. The main saving is in the common
deformation argument: Sections 4.3 and 5.1 of the research assembly
now use the finite construction, which also supplies its first-order
and polynomial flatness statements.

The Artinian theorem gives a free scalar mesh lift directly. The
modulo-four Hochschild comparison additionally needs compatible
selected modules and identification of their projective corner with
the specified algebra SP. Freeness alone does not supply those
identifications. The existing selected-module argument remains.

The common proof also retains the graded realization theorem, the
initial mesh-walk cover, the periodic mesh calculations, and the
characteristic-two local restrictions and Bockstein comparison. No
short complete replacement for graded realization is established
here. Replacing it by a general recognition theorem for Auslander
algebras would not yet demonstrate a simplification.

The author-side checks cover the order of the truncation and
exactness arguments, the cornerwise matrix comparison, Nakayama's
lemma and equality of lengths, base change through the generic
fibre, and the finite relation-row corrections. No new algebra
computation or independent audit was performed.

## Canonical implications

Claim 13 now includes the finite coefficient-ring statements; its
earlier completed assertion follows as a consequence. The common
research assembly uses the finite proof in Sections 4.3 and 5.1.
The mathematical status remains proved/agent. The live manuscript
and the scope of the earlier direct correctness audit are unchanged.
