# Generic images in an interval, a rank formula and unobstructed extensions

Date: 2026-12-29T14:30:31+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

This records consequences of the projective presentation strip and the interval generator description. The numerical argument applies whether or not a limiting tangent vanishes.

Take a split basic finite-dimensional algebra A over an algebraically closed field, the basic generator R=A, and two integral weights u and v=u−[R] with open presentations as in [presentation strip](2026-12-29-143031-an-interval-between-open-presentations-as-a-matrix-rank-equality.md). Let H be the full subcategory strictly u-positive on quotients and strictly v-negative on submodules. If F and N are the ordinary cokernel and kernel in that note, put

    P = F / t_v(F),      I = t_u(N),

where t_v,t_u denote **strict** torsion radicals. For the first formula assume the weights in chamber interiors. More generally use the largest quotient of F in the strict v-negative class, i.e. divide by the weak v-nonnegative radical. These objects are in H by quotient and submodule closure respectively. The precise choices are characterized by

    Hom(P,X) = Hom(F,X),       Hom(X,I) = Hom(X,N)

for X∈H, via the canonical maps. All maps F→N factor through both replacements. Set

    M = Hom_A(P,I),  δ=dim M,  s=dim End_A(P),  e=dim End_A(I).

In particular δ=E(v,u). On H we have the natural exact sequence

    0 → Hom_A(P,X) → X → D Hom_A(X,I) → 0,

with vertex dimensions u[X], −v[X]. Here D is k-duality. Hence |P|=s+δ, |I|=e+δ, with ordinary length denoted by bars.

## Generic rectangular images

For positive integers a,b consider the matrix space of all maps P^a→I^b. For a k-subspace K⊂P put L=M K⊂I, the linear span of all the images. Define

    r(a,b) = min_K  a |P/K| + b |L|.                             (1)

At every sufficiently divisible amplification n the rank of a generic map f:P^{an}→I^{bn} is n r(a,b). This is the rectangular matrix blowup theorem (as used in [coefficient flags](2026-12-29-121842-coefficient-flags-and-open-orbits-of-submodule-configurations.md)). Indeed a subspace of P^a has a joint image equal to (M K)^b for the sum K of its coordinate projections and enlarging it to K^a can only improve the bound.

The largest minimizing K exists and is both an ordinary submodule and stable under Γ=End_A(P). Indeed the objective is submodular by the inclusion M(K∩K')⊂M K∩M K'. Replacing K by Γ K does not change L. For every unit of A the translated subspace is again a minimizer since every map is A-linear. The units span A over this field. Thus K and L are ordinary submodules. The same statements follow by taking the largest minimizer on the dual side, interchanging K and the annihilator of L. Alternatively L is visibly A-invariant once K is and End_A(I) L⊂L follows directly.

Fix this minimizing pair, put Q=P/K and J=I/L, and abbreviate r=r(a,b). Every f of rank nr sends K^{an} onto L^{bn} and induces an injection Q^{an}→J^{bn}, by equality in the rank bound. Its image X belongs to H and satisfies

    0 → L^{bn} → X → Q^{an} → 0.

The extension class depends linearly on f. It is pushout by the restriction to K^{an}, equally pullback by the induced map to J^{bn}. For the unamplified single block M→Ext¹_A(Q,L) the kernel is

    Hom_A(P,L) + Hom_A(Q,I)    inside M.

Indeed the pushout is split precisely when the restriction to K extends to P→L. The intersection of the two displayed spaces is Hom_A(Q,L). All rectangular arrays of extension coefficients from this fixed image space occur. In particular general f yield general extension coefficients there, while the stated image description concerns the open rank locus.

## Tangent spaces

For two such maximal maps f,g of the same format write X_f,X_g for their images. Every extra block z:P^{an}→I^{bn} gives an extension by taking the image of

    ( g  z )
    ( 0  f ).

Indeed triangularity gives rank at least 2nr, and (1) gives rank at most 2nr. Equivalently z sends ker f into X_g. The resulting extension of X_f by X_g is the pushout of 0→ker f→P^{an}→X_f→0 by the restriction of z into X_g, up to sign. Its kernel as a functional of z is exactly

    Hom_A(P^{an},X_g) + Hom_A(X_f,I^{bn}).

The same pushout criterion proves this, with intersection Hom_A(X_f,X_g). Thus the resulting subspace of Ext¹_A(X_f,X_g) has dimension

    hom_A(X_f,X_g) + n² ζ(a,b),

    ζ(a,b) = δ a b − a u[aQ+bL] + b v[aQ+bL].

Here the bracket notation means evaluation on the sum of the composition classes. Both X_f and X_g have class n[aQ+bL]. In particular ζ(1,1)=δ−r(1,1), by the basic-generator hypothesis. Expanded in the two variables the formula is

    ζ(a,b) = −u[Q] a² + (δ−u[L]+v[Q]) ab + v[L] b².

The coefficients u[Q] and −v[L] are positive when the respective ordinary modules are nonzero, since Q is a quotient of P and L a submodule of I. They also bound dim End(Q), dim End(L) from below. For example u[Q]=hom_A(F,Q) since Q is in the upper torsion class, and End(Q) injects there by precomposition.

Every pair of composable classes furnished by these subspaces has zero Yoneda product. In fact arbitrary triangular block arrays with such fixed maximal-rank diagonal blocks have rank equal to the sum on the diagonal by the same argument. Their images are iterated extensions, with each adjacent extension prescribed by the block immediately above the diagonal. To check the product assertion use a three-by-three array. It gives an extension by the first object of the extension of the third by the second, whose restriction to the second is the prescribed extension by the first. The Yoneda product therefore vanishes. For a single f all the first-order directions just constructed are simultaneously realized by the affine family of images at f on its open rank locus.

There is also a direct mixed-Hom description. View both Hom_A(X_f,I^{bn}) and Hom_A(P^{an},X_g) as linear subspaces of the rectangular matrix space by precomposition and postcomposition. Then

    Hom_A(X_f,X_g) = Hom_A(X_f,I^{bn}) ∩ Hom_A(P^{an},X_g).

For a=b=1 the two subspace dimensions add up to n² r. Thus whenever δ≥r the equal-class Hom conclusion requires a nontransverse intersection even at every sufficiently divisible amplification. The preceding formula then gives at least as many unobstructed first extensions as ordinary endomorphisms at every such generic image.

## A form using the endomorphism algebra

Here assume P is an Ext-progenerator for H in its inherited exact structure, with every object admitting an epimorphism from a sum of copies of P with kernel in H. This holds for upper chamber interiors by the interval generator description. Put Γ=End_A(P), V the left Γ-module P, and C=D M as a left Γ-module, where M has the right action by precomposition. The earlier exact sequence evaluated at P gives

    0 → Γ → V → C → 0.

We have M⊗_Γ V≅I by evaluation. Indeed taking epimorphisms with H-kernels successively gives an ordinary presentation by sums of P which stays exact after applying Hom_A(P,−). Right exactness of tensor gives the claim. Hence for a Γ-stable K with L=M K, one has D(I/L)=Hom_Γ(V/K,C). In particular (1) is equivalently

    r(a,b) = b |I| + min_{V↠Z} (a dim Z − b hom_Γ(Z,C)).

One may require the quotients Z in this minimum to be cogenerated by C. Removing the common kernel of the maps Z→C does not change the Hom value and decreases dimension. Since every minimizer K of largest dimension is Γ-stable, the restriction to Γ-quotients loses nothing. For a=b=1 the obstruction δ≥r can now be read as existence of a quotient Z of V with hom_Γ(Z,C)≥dim Z+e.

These conclusions alone do not show that the mixed Hom intersection is zero. Large families of nonbricks can have nonzero mixed maps and many unobstructed extension directions.
