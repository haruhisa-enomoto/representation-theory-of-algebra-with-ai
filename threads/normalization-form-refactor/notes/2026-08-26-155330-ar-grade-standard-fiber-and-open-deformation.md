# The AR-grade standard fiber and the open marked deformation

Date: 2026-08-26T15:53:30+09:00
Agent: codex
Status: proved/agent; replacement for the disputed one-fold transport,
corrected during independent regression audit

## Result

Let `k` be algebraically closed of characteristic two, let `A` be a basic
connected representation-finite `k`-algebra, and put `P=ray(A)`.  Claim 29
gives a normed ray basis of `A` and, for every subset `Y` of the critical-fold
set `R(P)`, an associative marked category `kP_Y` with the same ray category.
Then every `kP_Y` is representation-finite.

The proof has two conceptual steps.

```text
AR grade on mod A
        ⇒  the projective corner of Gr(mod A) is kP
        ⇒  Iyama realization makes kP representation-finite;

orthogonal fold cochains
        ⇒  one affine family through kP
        ⇒  openness and coordinate-torus density make every kP_Y finite.
```

This replaces the false symmetric fold-toggle argument.  It gives no
dimension-vector-preserving bijection between the module categories of two
marked forms, and none is needed for the normalization and form theorem.

## 1. The AR filtration on the projective corner

Let

```text
C=mod A,                         J=rad C,
P_x=Ae_x,                       FⁿA(x,y)=Jⁿ(P_x,P_y).
```

Choose from Claim 29 the normed basis element `b_s` representing each nonzero
ray `s:x→y` of `P`.  Define its **AR grade** by

```text
g(s)=max{n : b_s∈Jⁿ(P_x,P_y)}.                              (1.1)
```

This is independent of the representative of the ray.  It is the grade
`g(x,y,q)` of Bretscher--Gabriel, where `q` is the ordinary radical level of
the ray.

### Lemma 1 (the filtration is ray-diagonal)

For all `x,y,n`,

```text
FⁿA(x,y)=span_k{b_s : s:x→y and g(s)≥n}.                    (1.2)
```

Indeed, `Jⁿ(P_x,P_y)` is stable under precomposition by `End(P_x)` and
postcomposition by `End(P_y)`.  The distributive endpoint theorem in Claim 13
says that `A(x,y)` is cyclic over at least one of its uniserial local endpoint
rings.
In the normed ray basis, multiplication by the endpoint radical moves along
the ray chain.  Every endpoint-stable subspace is therefore the span of a
terminal segment of that chain.  Applying this to `Jⁿ(P_x,P_y)` proves
`(1.2)`.  This is also the precise place where distributivity is used; the
ordinary Loewy filtration of `A` is not being identified with `F`.

### Lemma 2 (AR grade detects stable multiplication)

For composable nonzero rays `s,t`, one has

```text
g(st)=g(s)+g(t)                 if the ray product st is nonzero;      (1.3)
g(u)>g(s)+g(t)                  if st=0 but b_s b_t=b_u≠0.             (1.4)
```

To prove this, represent `s` and `t` by stable paths of irreducible arrows.
Such paths exist: take a shortest ordinary-radical factorization of the ray;
if one of its partial ray products were zero, the actual composite would lie
in a strictly deeper ordinary radical layer, contradicting minimality.

Bretscher--Gabriel, *The standard form of a representation-finite algebra*,
Lemma 1.4, published pages 26--27, proves for any path of irreducible arrows
that the following are equivalent:

```text
the grade of its composite is the sum of the arrow grades;
every choice of representatives has nonzero composite;
the path lifts to a nonzero path in the AR universal cover.
```

See the page-delimited derivative
`references/derived/text/bretscher-gabriel-standard-form.txt`, lines
301--364.  Concatenating the chosen paths for `s` and `t` is stable exactly
when the ray product is nonzero.  This gives `(1.3)`.  If the ray product is
zero, the concatenation is not stable; the proof of that lemma shows that
every nonzero chosen composite has strictly larger grade, giving `(1.4)`.

Only this grade lemma is used.  The standard-form theorem in Section 3 of
that paper is not an input.

### Proposition 3 (the standard ray algebra is the AR initial corner)

There is an object-fixing graded algebra isomorphism

```text
kP  ≅  gr_F A,                    s ↦ in_F(b_s).            (1.5)
```

Lemma 1 says that the displayed initial forms are a basis of `gr_F A`.
If `st≠0` in `P`, normed multiplication and `(1.3)` give

```text
in_F(b_s) in_F(b_t)=in_F(b_st).
```

If `st=0`, then the product in `A` is either zero or, by `(1.4)`, has grade
strictly larger than the sum of the input grades.  Its product of initial
forms is therefore zero.  Thus the basis bijection respects exactly the
multiplication table of `kP`, proving `(1.5)`.

In particular, at a marked fold the nonzero algebra product
`δβ=δrβ` disappears in the initial category: it has larger AR grade than the
sum of the grades of `δ` and `β`.  The AR filtration erases the mark without
any local change of presentation.

## 2. The AR initial corner is representation-finite

The following realization argument is independent of normalization and form
theory.

The finite Krull--Schmidt category `C=mod A` is a strict τ-category.  Osamu
Iyama, *τ-Categories I: Ladders*, Theorem 5.2, proves that its associated
graded category

```text
G=Gr(C),              G(X,Y)=⊕_n Jⁿ(X,Y)/Jⁿ⁺¹(X,Y),        (2.1)
```

is again a strict τ-category and that its right and left τ-sequences have the
same objects and the initial forms of the old maps.  See published pages
309--310 and
`references/derived/text/iyama-tau-categories-i.txt`, lines 971--1052.  His
Theorem 9.2 identifies `G` with the mesh category of the AR τ-species of `C`;
see published pages 318--319 and derivative lines 1722--1803.

Consequently `G` has:

```text
the same finite indecomposable-object set as C;
the same τ, middle terms, projective boundary, and injective boundary;
the same positive additive function ℓ(X)=dim_k X.           (2.2)
```

Let `M` be the sum of its indecomposable objects and choose the side convention
so that

```text
G ≃ proj Γ,                       Γ=End_G(M)^op.             (2.3)
```

The ring `Γ` is an artin algebra.  Since the numerical τ-data in `(2.2)` are
unchanged, `ℓ` is additive on `G`, and its negative boundary is precisely the
set of injective objects.

Iyama, *The relationship between homological properties and representation
theoretic realization of artin algebras*, arXiv:math/0307392v1, lines
677--699 of
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, proves that for an
artin algebra `Γ` the following are equivalent:

```text
proj Γ is equivalent to mod Λ for some artin algebra Λ;
proj Γ is a τ-category with an additive function whose negative boundary
is the full injective boundary.                              (2.4)
```

Thus `G≃mod Λ` for some `Λ`.  Because `G` has only finitely many
indecomposables, `Λ` is representation-finite.

The projective objects of `G` are the same objects `P_x` as the projective
objects of `C`.  Their full endomorphism category is the left side of `(1.5)`:

```text
G|_{(P_x)} = gr_F A ≅ kP.                                  (2.5)
```

Under `G≃mod Λ`, this is the category of projective `Λ`-modules.  Hence `kP`
is Morita equivalent to the representation-finite algebra `Λ`, and therefore

```text
kP is representation-finite.                               (2.6)
```

This proves `(2.6)` from the grade lemma, the radical-layers/mesh theorem,
and the general τ-realization criterion.  It does not invoke the
Bretscher--Gabriel standard-form theorem or any BGRS conclusion.

## 3. All marked forms lie in one affine family

For each critical fold `R`, let `η_R` be the isolated stem cocycle of Claim
29.  On the fixed vector space `kP`, put

```text
m_t=m+Σ_(R∈R(P)) t_R η_R,             t∈k^{R(P)}.           (3.1)
```

The cocycles are normalized and strongly orthogonal.  Expanding the
associator shows directly that every `m_t` is associative: the linear terms
are the Hochschild coboundaries `dη_R=0`, and all quadratic self- and
cross-nestings vanish.  The unit is fixed.  Thus `(3.1)` is a morphism from
affine parameter space into the variety of unital associative algebra
structures on a fixed `d=dim_k kP` dimensional vector space.

If the support of `t` is `Y`, then

```text
(kP,m_t) ≅ kP_Y.                                            (3.2)
```

This is a global scalar-exactness statement, not merely a check of the two
primitive fold relations.  For `t_R≠0`, the tables of `(kP,m_t)` and `kP_Y`
have the same zero products and the same output ray for every nonzero
product.  The ratios of their nonzero structure constants therefore form a
normalized multiplicative scalar `2`-cocycle on `P_Y`.

Apply the protected-loop scalar-exactness argument proved in Section 5 of
Claim 29.  First choose independently the basis weight of each marked private
loop `r_R` so that the primitive seam coefficient `t_R` becomes one.  Restrict
the remaining scalar contour function to the ordinary comparisons of `P`.
Claim 29, Section 3 proves that no `r_R` is an essential scalar selector, so
Claim 8's contour-exactness induction can choose its correcting arrow weights
away from every marked loop.  It therefore kills the ordinary scalar
function without recreating any normalized seam coefficient.  Ordinary
comparisons together with the terminating marked-seam rewrites generate all
path comparisons in `P_Y`; hence the corrected scalar cocycle is trivial on
all of `P_Y`.

The resulting diagonal rescaling of the ray basis is the isomorphism `(3.2)`.
This proof allows different nonzero values at different folds and uses no
representation-finiteness assumption on `(kP,m_t)`.  In particular, it is
not circular with the openness step below.  A tempting primitive arrow
scaling `r_R↦t_Rr_R`, `β_R↦t_R²β_R` checks the local return and seam but is
not used, because that local check alone would not control an external
contour through `β_R`.

## 4. Openness reaches every coordinate support

Gabriel's openness theorem says that the representation-finite locus

```text
fin_d ⊂ alg_d                                                   (4.1)
```

is Zariski open for every fixed dimension `d` over an algebraically closed
field.  A precise source statement and proof summary are in Klaus Bongartz,
*On representation-finite algebras and beyond*, arXiv:1301.4088v2, lines
1378--1400; the primary source is P. Gabriel, *Finite representation type is
open*, Lecture Notes in Mathematics 488 (1975), 132--155.

Let `U` be the inverse image of `fin_d` under `(3.1)`.  By `(2.6)`, the
origin represents `kP` and lies in `U`; hence `U` is a nonempty open
neighborhood of the origin in `k^{R(P)}`.

Fix `Y⊆R(P)` and restrict `U` to the coordinate subspace `k^Y`.  This is a
nonempty open subset containing the origin.  The torus `(k×)^Y` is dense in
`k^Y` because `k` is algebraically closed and therefore infinite.  Hence

```text
U∩(k×)^Y ≠ ∅.                                                (4.2)
```

Choose `t` in `(4.2)`, extended by zero outside `Y`.  The algebra `(kP,m_t)`
is representation-finite and isomorphic to `kP_Y` by `(3.2)`.  Therefore

```text
every kP_Y is representation-finite.                         (4.3)
```

Notice that openness is used once for the whole orthogonal family.  There is
no case-by-case fold transport and no claim that two fibers have the same
indecomposable dimension vectors.

## 5. Form classification and Morita transport

Let `(B,i)` be a representation-finite marked form of `P`.  Claim 29 applied
to `B` gives a relative isomorphism to one `kP_Y`.  The subset is recovered
intrinsically by

```text
Y={R : the primitive seam-arrow product at R is nonzero}.    (5.1)
```

Endpoint units and relative isomorphisms preserve this zero/nonzero test, so
`Y` is unique.  Equation `(4.3)` supplies existence for every subset, and
`Y=∅` is literally `kP`.  An unmarked isomorphism induces an automorphism of
`P` and carries `(5.1)` to its image; conversely an automorphism carrying
`Y` to `Z` linearizes on the normed ray bases to `kP_Y≅kP_Z`.  Thus the
unmarked basic forms are the `Aut(P)`-orbits on `2^{R(P)}`.

For a nonbasic algebra with projective multiplicities `n_i`, decorate the
rectangular matrix units by the basic normed basis.  Multiplication is

```text
(E_pq⊗b_s)(E_rs⊗b_t)=δ_(q,r)E_ps⊗(b_s b_t),                 (5.2)
```

and the `m`-th radical power consists entrywise of matrices over
`rad^m(kP_Y)`.  Hence the decorated basis is normed and intersects each
radical power in a basis.  Morita classes retain the basic classification;
literal isomorphism with a fixed multiplicity vector uses its stabilizer
`Aut(P,n)`.

## 6. Dependency and exclusion audit

The load-bearing inputs are:

```text
Claim 13: cyclic uniserial endpoint control of each projective Hom-space;
Claim 29: normed basis of the given characteristic-two algebra,
          isolated orthogonal fold cocycles, all associative fibers, and
          protected-loop scalar exactness;
Bretscher--Gabriel Lemma 1.4: additive AR grade ⇔ stable path;
Iyama τ-Categories I, Theorems 5.2 and 9.2: graded mesh τ-category;
Iyama realization theorem: the additive-boundary criterion for mod Λ;
Gabriel openness: fin_d is open.
```

No BGRS theorem, no Bretscher--Gabriel standard-form conclusion, and no
result asserting representation-finiteness of marked forms is used.  The
disputed Bautista--Salmerón presentation comparison is absent.  Claims 15--17
and the exploratory `normalization-form-theory` thread are not dependencies.

## Canonical implications

- The finite-type part of Claim 30 is repaired by `(1.5)`, `(2.6)`, and
  `(4.3)`.
- The stronger old assertion of a dimension-vector-preserving bijection for
  a one-fold toggle is withdrawn; it is unnecessary and remains unproved.
- Together with the already audited invariant, automorphism, and matrix-unit
  arguments, Claim 30 and the final Claim 31 now have complete agent proofs,
  pending the required independent regression audit of this replacement.
