# Finite weighted zero-kernel degenerations force adjunction nilpotence

Date: 2026-10-10T07:34:40+09:00
Agent: /root; constructing agent /root/cotilting_construction
Constructing agent: /root/cotilting_construction.
Status: proved/agent; not independently audited or owner-checked.
Scope: finite direct sums of mutually thick-dependent perfect kernels,
and diagonal weight degenerations of a finite compressed-zero complex.
No new module computation or data file.

## 1. The direct-summand theorem

Let D be an enhanced k-linear triangulated category. Work in an
idempotent-complete triangulated category K of enhanced endofunctor
kernels, with exact composition and the required compact adjoints.
The category of perfect bimodules of a smooth proper dg category is
one example. All zero and thick-closure assertions below are assertions
about kernels, not merely about their values on a selected list.

Let F_i, 1≤i≤m, be finitely many kernels, with actual right adjoints
G_i. Assume

    F_i ∈ thick_K(F_j : j≠i)    for every i.             (1)

Set F=⊕_i F_i and G=⊕_i G_i, with their actual direct-sum adjunction
F⊣G. If epsilon:FG→Id is its counit, then

    F^a epsilon is an isomorphism  ⇒  F^a=0              (2)

for every a≥0. Consequently an eventual counit exists if and only if
F is composition-nilpotent.

To prove this, identify

    FG=⊕_(i,j) F_i G_j.

The actual counit is the sum of epsilon_i on the diagonal terms
F_i G_i; its restriction to every off-diagonal term F_i G_j, i≠j,
is zero. This follows directly from the inclusions and projections
defining the finite biproduct adjunction. Thus its cone splits as

    Cone(epsilon)
      ≅ Cone(⊕_i F_i G_i --Σ epsilon_i--> Id)
        ⊕ ⊕_(i≠j) (F_i G_j)[1].                        (3)

If F^a epsilon is invertible, exactness and the direct summands in
(3) give

    F^a F_i G_j=0  whenever i≠j.                        (4)

Fix j. Apply the exact composition functor F^a(-)G_j to (1) for
i=j. Every other generator is zero by (4), so

    F^a F_j G_j=0.

This holds for every j, hence F^a FG=0. The assumed isomorphism
F^a epsilon:F^a FG→F^a now gives F^a=0, proving (2).
Conversely, F^a=0 makes F^a epsilon the isomorphism 0→0.

When D is nonzero, (2) at a=0 simply says that the counit itself
cannot be invertible under (1). For a positive exponent it gives
the asserted nilpotence statement. Zero summands may be omitted.

## 2. The actual opposite unit, with its orientation

Let eta:Id→GF be the unit of the SAME adjunction F⊣G. Taking right
adjoint kernels is an exact contravariant operation. Therefore (1)
implies

    G_i ∈ thick(G_j : j≠i).                             (5)

The actual unit has components eta_i:Id→G_i F_i on the diagonal,
and zero components into G_i F_j for i≠j. Its cone splits as

    Cone(eta)
      ≅ Cone(Id --(eta_i)_i--> ⊕_i G_i F_i)
        ⊕ ⊕_(i≠j) G_i F_j.                             (6)

If G^b eta is invertible, (6) gives G^b G_i F_j=0 for i≠j.
For each fixed j, applying G^b(-)F_j to (5) kills the diagonal
G^b G_j F_j as well. Thus G^b GF=0, and the assumed unit
isomorphism G^b→G^b GF forces G^b=0.

Consequently

    an eventual F^a epsilon exists
      ⇔ F is nilpotent
      ⇔ G is nilpotent
      ⇔ an eventual G^b eta exists.                    (7)

The middle equivalence uses (F^n)^R=G^n and the elementary fact that
an adjoint of the zero functor is zero. This proof concerns the
actual unit of F⊣G. It does not replace F by a supposed right
adjoint of G; in a Serre category those are generally different.

## 3. Why a filtration of zero supplies hypothesis (1)

Suppose a zero kernel admits a finite filtration by exact triangles,
whose associated graded pieces are T_1,...,T_m. Then

    T_i ∈ thick(T_j : j≠i)  for every i.                 (8)

Here is a short precise proof. Fix i and pass to the Verdier quotient
by thick(T_j:j≠i). The induced filtration has only one possibly
nonzero graded piece, namely the image of T_i. Its total is still
zero, so that image is zero. The kernel of this Verdier quotient is
the indicated thick subcategory. This proves (8).

Equivalently, one may successively rotate the finitely many filtration
triangles after all the other factors have been killed. No equality
of K0 classes substitutes for the zero-total hypothesis.

Thus the direct sum of the graded pieces of any such finite filtered
zero kernel satisfies (7). With two pieces the filtration triangle
already gives T_2≅T_1[1], up to interchanging the labels, so the
associated graded is an odd double. With three or more pieces it
need not be an odd double; the thick-dependence argument still applies.

## 4. Exact matrix recipe for every allowed weight choice

Use the finite double complex R=P⊗_k Q from
[the coherent family](2026-10-10-072535-coherent-varying-phantom-kernels-and-their-counit-boundary.md).
Its terms are projective A–A bimodules, its differential D resolves
E⊗DE, and its compressed kernel

    L(R)=l(R⊗_A^L -)j

is zero because lE=0. The enhancement makes L an exact functor from
perfect A-bimodules to perfect P-bimodules.

Choose a finite direct-sum decomposition of its cochain terms into
A-bimodule summands R_v. This may be the nine cells P^p⊗Q^q, or
a finer splitting into primitive exterior projectives and their
multiplicity spaces. Assign integers w_v such that

    D_uv != 0  ⇒  w_u≥w_v,

where u is the target and v the source of a differential block.
Define the polynomial matrix

    D(z)_uv=z^(w_u-w_v) D_uv.                            (9)

Over k[z,z^-1], this is g(z)Dg(z)^-1, where
g(z)|R_v=z^w_v Id. Hence D(z)^2=0 already over k[z], and g(z)
is an actual generic isomorphism of complexes. No new relation or
unverified comparison map is required.

At z=0 precisely the equal-weight blocks survive. Thus

    L(R(0))=⊕_lambda L(R_lambda,D_equal-weight).         (10)

The original complex R is filtered by the upper weight sets
F^lambda R=⊕_(w_v≥lambda) R_v. These are actual subcomplexes
because D does not decrease weight. Their quotient differentials
are exactly the blocks in (10). Compressing the finite exact
filtration gives a filtration of L(R)=0 with the pieces in (10).
Sections 1–3 apply to their actual adjoints and evaluations.

Therefore EVERY weight choice allowed by (9), with any finite
number of levels and any such finer bimodule splitting, satisfies

    eventual counit for L(R(0))
      ⇔ L(R(0)) is nilpotent
      ⇔ eventual opposite unit.                        (11)

Nonsplit differentials inside a weight block do not evade (11).
The theorem retains them as part of the kernel T_lambda; it uses
only the literal direct sum between weight blocks and their finite
filtration relation. It does not assert that each T_lambda itself
is split rank or conservative.

## 5. A nonnilpotent special fiber retaining differentials

There is an explicit two-weight example in which many differentials
survive. Order the rows by p=-2,-1,0 and columns by q=-2,-1,0, and
take the weight matrix

    0 0 0
    0 0 0
    1 1 1.

All Q differentials and P^-2→P^-1 survive. Only P^-1→P^0 is
multiplied by z. Put O=lP^0=K1^3⊕K2^2⊕K3. Since lP=0, the
actual truncation triangle identifies l(P^{≤-1})≅O[1]. Hence
the special fiber is

    V⊕V[1],    V(X)=O⊗_k(DE⊗_A^L jX).                 (12)

This retained-differential example is not nilpotent. Indeed
DE⊗_A^L jX=D RHom_P(X,rE), where r=j^R. The already recorded
phantom object rE is nonzero. Since O generates P,

    K=DE⊗_A^L jO=D RHom_P(O,rE) != 0.

The actual exterior composition is V²=V⊗_k K. Both V and K are
nonzero, so all V^n are nonzero by Künneth over the field. Thus
all powers of (12) are nonzero, and (11) excludes its eventual
counit and unit.

Its killed objects would be exactly the objects X with
RHom_P(X,rE)=0. No nonzero object in that orthogonal is established
here. In particular this calculation does not relabel a nonzero
kernel object as a successfully constructed mortal witness.

## 6. Boundary of the result

The closed family consists of finite diagonal weight rescalings of
the specified compressed-zero complex, and more generally associated
graded direct sums of any finite filtered zero kernel. It is larger
than the all-differentials-zero specialization, but it does not cover
an arbitrary perfect k[z]-linear family with zero generic fiber:
such a family need not have the special fiber displayed as a direct
sum satisfying (1).

The proposed broader torsion/derived-self-intersection obstruction
remains unproved here. Nor does (11) classify every special-fiber
kernel, establish an ordinary realization with its complete regular
seeds, or resolve GSC. It shows that this finite weight-degeneration
mechanism cannot supply a nonnilpotent return with an actual finite
adjunction side, even if a nonsplit weight block has killed objects.
