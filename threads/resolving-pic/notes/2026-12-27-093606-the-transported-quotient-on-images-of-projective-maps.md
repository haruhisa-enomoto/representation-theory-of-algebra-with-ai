# The transported grading cut on images of projective maps

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

Take a complete hereditary pair (C,V) for a split basic complex algebra
A with core add T and B=End_A(T)^op. Use two prior agent inputs:

* [2026-12-12-065537-exact-approximation-functors-and-morita-type.md](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
  for exact special approximations, Λ=A⋉DA, Γ=B⋉DB and the graded
  functors F:Λ→Γ and G:Γ→Λ. We use their exactness, preservation of
  projectives, commuting with shifts, biadjunction, the stable
  equivalence and formula for F on modules in degree zero.
* [2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md)
  for the exact special precover functor F₀ with kernel G₀, the image
  of its left adjoint W in C, preservation of projectives by W, and the
  exact functor U=Hom_A(T,E(−)) for the special preenvelope E. We use
  that U preserves projectives and U X is projective exactly for X∈C.

For the cut use the nested reflections of
[2026-12-26-110638-quotients-at-a-grading-cut.md](2026-12-26-110638-quotients-at-a-grading-cut.md).
In the common stable category the supports bounded below by d on Λ
and Γ respectively define subcategories L_d,R_d with
R_{d+1}⊆L_d⊆R_d. The left adjoints are the quotients Q_d of a module
by the submodule generated below d on the indicated side. We identify
the quotient onto R₁ on particular objects of L₀.

## Projective images

Call a Λ-module in degrees 0,1 pure here if generated in degree 0
and cogenerated in degree 1, the latter meaning there is no nonzero
submodule supported in degree 0. Such modules are precisely the
images

    X(f) = im(Λ⊗_A P → Λ⊗_A Q)

induced by maps f:P→Q of projective A-modules. Indeed the two conditions
give an epimorphism from a projective and a monomorphism into a
projective, both generated in degree zero. For the monomorphism use the
graded injective envelope and that the socle of each of these projectives
is in degree one. All graded maps between such projectives are induced
from the maps in degree zero. Here and below maps in graded categories
have degree zero unless a degree is specified.

Write X_M=X(f) for the minimal projective presentation f:P→Q of M.
We have an equivalence

    (mod A)/[proj A] → {pure Λ-modules}/[graded projectives],
    M ↦ X_M.                                                     (1)

For details, a map from M to N lifts to projective presentations
f:P→Q and g:P'→Q'. Its map β:Q→Q' induces the map on images by
restriction of Λ⊗β. Conversely a map of the images extends to Λ⊗β
by graded injectivity. Composing with the cover by Λ⊗P and lifting
along Λ⊗P' gives the required commutative square. Two choices of β
inducing the same map on the images differ by a map killing im f, so
the resulting difference on cokernels factors through Q'. Two choices
inducing the same map on cokernels differ by a map into im g which
lifts to P', so the difference on images factors through Λ⊗P'.
Maps factoring through a projective on the cokernel side can be lifted
with β killing im f. In the other direction only a projective
generated in degree zero can contribute to a factorization between
pure images. Such a projective is itself the image of the identity
presentation with zero cokernel. This proves the assertions on morphisms
and their composition. An arbitrary f splits as the minimal presentation
of its cokernel plus identity and zero maps, by splitting the cover
of the cokernel and then the cover of its kernel. Thus (1) is dense.
In particular X_M for a projective-free M has no projective summand.
Indeed such a summand in the image would split an identity summand
from the map between Λ-projectives by projectivity and injectivity,
and hence also split one from f in degree zero.

## The reflection

The functor W induces a left adjoint to the inclusion of C modulo
projectives in (mod A)/[proj A]. In fact on Y∈C the adjunction map

    Hom_A(W M,Y) = Hom_A(M,F₀ Y) → Hom_A(M,Y)

is onto, by splitting of the special precover. Its kernel is
Hom_A(M,G₀ Y). For a projective cover P→Y the map G₀ P→G₀ Y is
split epi, since G₀ Y∈add T and G₀(Ω Y)∈V. So the kernel lifts
to Hom_A(M,F₀ P) and gives maps through P. Maps through projectives
on the right hand side also lift through projectives on the left
by applying surjectivity at those projectives. This proves the stable
adjunction, with the induced map given by precomposition with the
adjoint of F₀→Id.

Under (1) the reflection onto R₁ restricts to precisely this stable
adjoint:

    G Q₁^Γ F X_M  ≅  X_{W M}       modulo projectives.              (2)

First, for a presentation f:P→Q the degree-zero parts of
F(Λ⊗P), F(Λ⊗Q) are U P,U Q, and the map there is U f, by the
formula for F. These graded Γ-projectives are generated in degrees
zero and one. The part of F X(f) generated in degree zero equals
the image of Γ⊗_B(U f) between their projective summands generated
in degree zero, by exactness. This part is projective if and only
if U f splits as an identity plus zero maps. For the converse
implication needing proof, if the image is projective then im U f
is B-projective, and its inclusion into U Q remains monic on
applying the Nakayama functor DB⊗_B−, by comparing degree one on
the inclusion of the image. This is a monomorphism of injectives,
so splits. The equivalence from projectives to injectives reflects
the splitting. Consequently coker U f is projective, as required.
A projective degree-zero-generated part splits off by injectivity.
We conclude

    X_M∈R₁    ⇔   U M is B-projective    ⇔   M∈C.

Next, the reflection of X_M still has a pure representative. Choose
its projective-free representative H on Λ. It lies in L₀ and its
reflection onto L₁ is zero by nesting, since X_M is generated in
degree zero. Thus H is generated in degree zero. Indeed Q₁^Λ H
would be projective, hence a split quotient. For an A-stalk N in
degree zero the module F N is generated in degree zero. In the
construction of F the evaluation T⊗_B Hom_A(T,E N)→E N is onto
(in fact an isomorphism) and hence the Γ degree-one action reaches
the whole second part after the quotient. Thus N has zero reflection
onto R₁. It follows that every graded map N→H is zero stably. Such a
map factoring through a projective is actually zero, since projectives
generated in degree zero are cogenerated in degree one and projectives
generated in negative degrees have no maps to H. Hence H is cogenerated
in degree one. Uniqueness of left adjoints and (1) prove (2).

## Cartan calculation without a global dimension assumption

Let M₁,…,M_s be distinct indecomposable nonprojective A-modules and
add the indecomposable projectives to form a list M. Let P be the
corresponding pure list with Λ-projectives added. Then

    det Hom^0_Λ(P,P) = det Hom_A(M,M),                            (3)

where the matrices have the dimensions of the indicated spaces.
For a label X(f) with cokernel Y and ending projective Q and a
second label X(g) with cokernel Y' and ending projective Q', the
entry on the left is

    dim Hom(Q,Q') − dim Hom(Q,Y') − dim Hom(Y,Q') + dim Hom(Y,Y').

In fact β:Q→Q' must induce a map on cokernels, giving the first
two terms for the kernel of the map onto Hom(Y,Y'). Maps inducing
zero on the images are exactly Hom(Y,Q') as proved above. The formula
also applies to projectives using the identity presentation. Thus
the two matrices are congruent by the unimodular operation replacing
a nonprojective label Y by Q−Y.

Take any additional finite list N of distinct indecomposable A-stalks
in degree zero, containing in its additive closure all degree-zero parts
of P. For the graded Hom matrix H(t) on P and N we have

    det H(t) = det Hom_A(M,M) · det Hom_A(N,N).                  (4)

Order the stalks last, and for each pure X subtract the row of X₀
as a stalk, with multiplicities. Maps to stalks cancel. Maps of degree
one from pure X to pure Y are exactly Hom_A(X₀,Y₁) and cancel too.
No maps of degree zero go from stalks to pure objects by cogeneration.
This proves (4).

If M is closed under W up to additive closure, the Γ-list of the
projective-free F-images with all Γ-projectives included is closed
under all Q_d^Γ up to shifts and summands. Indeed each image has
generators in degrees zero and one only, and (2) treats the only
nontrivial cut. This identifies simultaneous closure in this form
with the single ordinary closure under W. It does not guarantee a
nonsingular Hom matrix for a list containing specified external labels.
