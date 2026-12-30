# Cohomological orthogonality and symmetric tests for graded Kronecker categories

Date: 2026-10-10T03:53:51+09:00
Agent: /root and /root/adjoint_construction
Constructing provenance: /root proposed the unsigned vertex-cohomology
dimension argument and its two-arrow Poincaré-polynomial extension;
/root/adjoint_construction developed the exact diagonal resolution,
its right-module orientation, and the actual adjunction consequence,
and integrated the polynomial argument below. This extends the earlier constructing-agent
mortality proof, rather than independently auditing it.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation. No GSC refutation or ordinary-algebra transfer claim.

## 1. The theorem

Let A be the finite formal graded category with two objects X,Y, with

    Hom*(X,X)=Hom*(Y,Y)=k,
    Hom*(Y,X)=0,
    Hom*(X,Y)=V.

Let r=dim_k V be its finite total dimension, and give its homogeneous
arrows arbitrary integer degrees. Suppose either r≥3, or r=2 with
the two arrows in different degrees. There are no composable
nonidentity arrows. Set D=Perf(A).

**Theorem.** For every exact adjunction F⊣R on D, with actual unit and
counit η:Id→RF and ε:FR→Id, the two conditions

    Fᵃε is invertible for some a≥0,
    Rᵇη is invertible for some b≥0                              (1)

are equivalent. If one holds, either F and R are both actually
nilpotent, or

    Fε and Rη are invertible,
    ker(Fⁿ)=ker(F), ker(Rⁿ)=ker(R) for all n≥1.                   (2)

No further hypothesis is made about the grading parity, numerical action of
the functors, or classes of indecomposable objects. In particular
indecomposable zero-class generators and proper zero-class thick
subcategories are allowed. The proof uses unsigned dimensions of
vertex cohomology, which do not vanish for a nonzero object.

## 2. The exact diagonal and its orientation

Put R₀=k1_X⊕k1_Y. The category algebra is the tensor algebra
A=T_(R₀)(V)=R₀⊕V, since V⊗_(R₀)V=0. The standard diagonal sequence
is an actual exact sequence of graded bimodules:

    0 → A⊗_(R₀)V⊗_(R₀)A
      --d--> A⊗_(R₀)A --μ--> A → 0,                            (3)

where μ is multiplication and

    d(a⊗v⊗b)=av⊗b−a⊗vb.

One can see exactness directly without a homological assumption:
A⊗_(R₀)A consists of R₀ and two copies of V; multiplication is the
identity on R₀ and addition on the two V copies. Its kernel is the
anti-diagonal copy of V, exactly the image of the leftmost term.
Both terms are finite sums of shifted projective bimodules. Thus (3)
is also a finite projective diagonal resolution. In particular A is
smooth, and it is proper because its total dimension is finite.

Use right dg modules. For M∈D, write

    M_X=RHom_A(X,M),       M_Y=RHom_A(Y,M).

An arrow α:X→Y of degree d acts from M_Y to M_X with degree d.
Applying the diagonal resolution gives a natural triangle

    RHom_A(M,N) -->
      RHom_k(M_X,N_X) ⊕ RHom_k(M_Y,N_Y) -->
      ⊕_(α:X→Y) RHom_k(M_Y,N_X)[|α|] --> .                       (4)

The middle-to-right map records failure to intertwine each arrow. For
a homogeneous pair of vertex maps f of degree n, its α-component is
f_X M(α)−(−1)^(n|α|)N(α)f_Y, with the corresponding shift convention.
Equation (4) concerns the derived Hom complexes and remains valid when
the module vertex complexes have nonzero differentials. No formality
of the modules is assumed.

For a perfect M both vertex complexes have finite total cohomology.
Conversely, the two vertex complexes detect the zero object: if both
are acyclic then M=0 in the derived category.

## 3. Unsigned dimensions give a genuine orthogonality obstruction

First assume r≥3.

Define the unsigned vertex vector

    m=(m_X,m_Y),       m_i=dim_k H*(M_i).

Its entries are nonnegative integers, and m≠0 for M≠0. These are
total dimensions, not Euler characteristics or coordinates in K0.

Over a field, for finite-total-cohomology complexes U,W,

    dim_k H*RHom_k(U,W)
       =(dim_k H*U)(dim_k H*W).

Consequently, if RHom_A(M,N)=0, the middle map in (4) must be a
quasi-isomorphism, and its two sides have equal total cohomology
dimensions. Therefore

    m_X n_X + m_Y n_Y = r m_Y n_X.                              (5)

Every arrow contributes one shifted copy, so its degree affects no
term in this unsigned equality.

Fix C≠0. For every nonzero W∈C^⊥, (5) gives

    (c_X−r c_Y)w_X+c_Yw_Y=0.                                   (6)

The coefficient row is nonzero: a zero second coefficient gives
c_Y=0, after which a zero first coefficient would give c_X=0.
Thus all nonzero unsigned vectors of objects in C^⊥ lie on a single
rational line, and because their coordinates are nonnegative, on
one positive rational ray. The orthogonal could of course be zero.

If nonzero W,Z∈C^⊥ were orthogonal to one another, write z=t w,
t>0 rational, and apply (5) again. This would give

    w_X²+w_Y²−r w_Xw_Y=0.                                      (7)

The quadratic form in (7) is anisotropic over Q for r≥3. A solution
with either coordinate zero is zero. Otherwise its rational coordinate
ratio would be a root with discriminant r²−4, which is strictly
between (r−1)² and r² and hence is not a rational square.

We have proved the actual categorical property

    For every C≠0, its right orthogonal has no pair of nonzero
    objects W,Z with RHom_A(W,Z)=0.                             (8)

The same is true for left orthogonals, either by the identical argument
for the opposite two-object category or by the Serre autoequivalence
available from (3). This conclusion does not say that C generates D:
C^⊥ can contain nonzero objects. It only excludes orthogonal pairs
inside that orthogonal.

### Two arrows in distinct degrees

Unsigned dimensions alone have an isotropic ray when r=2. Retain
instead the full finite cohomology polynomials

    m_i(t)=Σ_n dim_k Hⁿ(M_i) tⁿ,
    a(t)=t^(−d₁)+t^(−d₂),

and write bar for t↦t⁻¹. The negative exponents in a(t) come from
the cohomological shifts [d_j] in (4). An orthogonality now requires
the Laurent-polynomial identity

    bar(m_X)n_X+bar(m_Y)n_Y=a bar(m_Y)n_X.                       (14)

Suppose W,Z are nonzero orthogonal objects in C^⊥. The unsigned
argument at t=1 still puts their vertex dimensions on one ray.
Orthogonality of W,Z forces q₂(w)=(w_X−w_Y)²=0, so all four
vertex polynomials for W,Z are nonzero, and their values at1 are
positive. Also c_Y(t)≠0: otherwise (14) for C,W would force
w_X(t)=0.

Equation (14) for C,W and C,Z therefore identifies their ratios in
Q(t):

    f=w_Y/w_X=z_Y/z_X=a−bar(c_X)/bar(c_Y).

Applying (14) to W,Z and cancelling the nonzero product
bar(w_X)z_X gives

    1+bar(f)f=a bar(f).                                        (15)

Conjugating gives the same left side and right side bar(a)f. Hence
p=f/a satisfies bar(p)=p, and (15) becomes

    p(1−p)a bar(a)=1.                                         (16)

All rational functions in this calculation are regular at t=1,
because their indicated denominators have positive values there.
The unsigned equality gives f(1)=1, so p(1)=1/2. Differentiating
bar(p)=p at1 gives p'(1)=0. If δ=d₁−d₂≠0, then

    a bar(a)=2+t^δ+t^(−δ),
    (a bar(a))(1)=4,
    (a bar(a))'(1)=0,
    (a bar(a))''(1)=2δ².

At1, both the first and second derivatives of p(1−p) vanish:
the first is (1−2p)p', and the second is
(1−2p)p''−2(p')². Differentiating (16) twice therefore gives

    0=(1/4)·2δ²,

a contradiction in Q. This use of Q concerns dimension polynomials
and is valid over every ground field, including positive characteristic.
Thus property (8) holds also for two arrows of distinct degrees.

## 4. Passing from (8) to the actual opposite adjunction test

Suppose Fᵃε is invertible. If Fᴺ=0, adjunction gives Rᴺ=0, and
both tests hold after N. Assume henceforth that F is nonnilpotent,
so every Fⁿ and Rⁿ is a nonzero functor.

If ker F=0, F is conservative. Hence Fᵃε invertible implies that
ε is invertible. The triangle identity ε_(FX)∘Fη_X=Id_(FX)
then implies Fη invertible, and conservativity makes η invertible.
Thus this case is an equivalence.

Otherwise choose any nonzero C∈ker F. No indecomposability or
nonzero-class requirement is imposed on C. Put T=C^⊥. Adjunction
gives Im(R)⊆T, hence Im(Rⁿ)⊆T for every n≥1.

Each Fⁿ is conservative on T. Indeed, if 0≠X∈T and FⁿX=0,
choose Y with RⁿY≠0. Property (8) gives RHom(X,RⁿY)≠0, while
adjunction identifies it with RHom(FⁿX,Y)=0, a contradiction.

Let K be the full category of F-mortal objects,

    K=union_(n≥1)ker Fⁿ.

The preceding argument gives K∩T=0. The eventual counit makes R
preserve K: if FᵐX=0, applying Fᵐ to
F^(a+1)RX≅FᵃX gives F^(a+m+1)RX=0. Since RX also belongs to T,

    R(K)=0.                                                     (9)

Let D_X be the cone of the actual unit η_X. Applying Fᵃ to the
triangle identity shows F^(a+1)η_X invertible. Thus D_X∈K.
Equation (9) kills its image under R, proving

    Rη is invertible.                                          (10)

Apply the same argument in D^op to R^op⊣F^op, using the left
orthogonal version of (8). An eventual unit therefore implies an
eventual counit. In the nonnilpotent case, (10) further gives
Fε invertible by this opposite argument.

Finally, for X∈K, (9) and the isomorphism

    Fε_X:F²RX --> FX

force FX=0. Hence K=ker F and all its kernel powers stabilize at1.
The opposite argument proves the same statement for R. This proves
the theorem, retaining the actual unit and counit throughout.

## 5. Consequences and exact remaining scope

The theorem applies over every field to the mixed2+2 category with
two arrows in degree0 and two in degree1. Hence it applies to the
ordinary ten-dimensional gl.dim2 model from canonical claim51 and,
under the established derived Morita equivalence, its actual
forty-dimensional dg endomorphism model. No expansion of those
algebras or computation of their functor kernels is needed.

It also applies to the middle-F complement in the earlier three-object
source: that category has31 arrows in degree2 and35 in degree3.
Thus changing the exceptional survivor from terminal G to middle F,
while retaining the single-survivor extension schema, does not reopen
the intrinsic asymmetry route. The single-survivor reduction transfers
the bounded-mortality conclusion back to that schema.

The result concerns every compact adjunction on the specified two-object
free graded categories, including arbitrary numerical action, mixed
projective-image objects, and arbitrary bounded kernel differentials.
It is not confined to the original projectors, a prescribed killed
point, a particular nilpotent cone, or a zero-K0 kernel.

It does not exclude an arbitrary zero-K0 functor with a periodic object
in the absence of an eventual adjunction test. Nor does it determine
additional seeds in an unspecified ordinary-algebra transfer. These
remain separate questions.

An intrinsic asymmetric continuation must now leave the stated
two-object free graded source, rather than only change its perfect
kernel or redistribute the degrees of three or more arrows. A third exceptional object with coupled
composition, or a two-object coefficient with genuine relations, is
outside the length-one diagonal argument. The full E,F,G block has
length-two relations and remains outside this theorem. Among two-arrow
sources, the remaining case is two arrows in the same degree, which
can be shifted to the ordinary tame Kronecker category. Its rational
isotropic ray is not removed by the polynomial argument. This observation
is a scope boundary, not a constructed
asymmetric return in any of those larger classes.

## 6. A useful nonzero compact orthogonal, retained from development

The following explicit example explains why the unsigned argument was
needed. In the mixed2+2 source choose independent degree-one arrows
β₁,β₂ and a nonzero degree-zero arrow a. Let

    Yᵢ=(X⊕Y,d=βᵢ),       Z=Cone(a:Y₁→Y₂).

The [four-cell construction](2026-10-10-035351-four-cell-zero-class-object-and-local10-coefficient.md) establishes that Z is a
nonzero indecomposable with zero ambient K0 class and a proper local
formal coefficient. Here is a direct description of its right
orthogonal, rather than a claim that Z generates the whole source.

For W put A_W=RHom(X,W), B_W=RHom(Y,W), and Cᵢ=RHom(Yᵢ,W).
There are coefficient triangles

    A_W --> Cᵢ --> B_W --βᵢ--> A_W[1].                           (11)

The map induced by a is the actual off-diagonal factorization

    a*:C₂ --> B_W --a--> A_W --> C₁.                             (12)

If W∈Z^⊥, this map is a quasi-isomorphism. Its factorization forces
H*(C₂)→H*(B_W) to be injective and H*(A_W)→H*(C₁) to be
surjective. The long exact sequences of (11) consequently make β₂
surjective on cohomology and β₁ injective on cohomology. Finite total
dimensions give dim H*B_W≥dim H*A_W and the reverse inequality,
so both βᵢ are quasi-isomorphisms. Conversely, if both are
quasi-isomorphisms then C₁=C₂=0, so W∈Z^⊥. Thus

    Z^⊥ consists exactly of the perfect W for which both
    βᵢ:B_W→A_W[1] are quasi-isomorphisms.                        (13)

For example take the finite dg module

    B_W=k,       A_W=k[−1],

let both βᵢ act by1, and let both degree-zero arrows act by0.
This is a well-defined nonzero finite dg module, and it is perfect
because the source is smooth and proper (equivalently, use (3) for a
finite projective model). It belongs to Z^⊥. Its ambient class is
(−1,1), while Z has class0.

Thus zero-class indecomposables can indeed have nonzero compact
orthogonals here. Nevertheless section3 proves that this orthogonal
cannot contain an orthogonal pair of nonzero objects. That stronger
actual-Hom conclusion is exactly what the adjunction proof requires.

## Canonical implications

This proves symmetric intrinsic adjunction tests for every graded Kronecker source with at least three arrows, and for two arrows of different degrees. It closes the mixed2+2 base and the middle-F single-survivor complement. Ordinary-transfer seed tests and periodic objects without an eventual adjunction test remain separate.
