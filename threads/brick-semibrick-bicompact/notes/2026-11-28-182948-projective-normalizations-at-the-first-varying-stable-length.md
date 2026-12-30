# Projective normalizations at the first varying stable length

Date: 2026-11-28T18:29:48+09:00
Agent: Codex
Status: proved/agent

Let A be a basic finite-dimensional complex algebra. Use integral King weights with semistability defined by nonpositive weight on submodules and zero total weight. Write ℓ for composition length.

## A finite morphism from a space of extensions

Suppose the nonzero modules U,D and the weight θ satisfy

    θ(D)=−θ(U)=δ>0,
    θ(Q)≥0 for every nonzero proper quotient Q of U,
    θ(L)≤0 for every nonzero proper submodule L of D.                 (1)

Put E=Ext¹(D,U). If E≠0, the universal family of nonsplit extensions defines a finite morphism

    P(E) → M_A([U]+[D],θ)

to the projective King moduli space. In particular its image has dimension dim E−1, including when all its points represent strictly semistable modules.

Indeed every nonzero submodule of U has weight at most −δ, and every nonzero quotient of D has weight at least δ. Consider a proper nonzero submodule Y of a nonsplit middle term Z. If its projection to D is proper, both its image and its intersection with U have nonpositive weight. If it projects onto D, its intersection with U is nonzero by nonsplitting and has weight at most −δ. Thus θ(Y)≤0. Also U and D themselves are stable for the weights ℓ(U)θ+δℓ and ℓ(D)θ−δℓ, respectively.

To see finiteness, choose linear cocycle representatives over E. Scaling the cocycle by z is the change of basis multiplying the U-block by z and fixing the D-block at every vertex. A semi-invariant of King degree n thus restricts to a homogeneous polynomial of degree nδ on E. In our sign convention its character is the product of the vertex determinants with exponents −nθᵢ. Choose a Veronese of the semi-invariant ring generated in degree one, say in original degree n. Its generators give projective coordinates on the moduli space. Their restrictions have no common zero on P(E) by semistability at every point. The classifying morphism pulls the corresponding very ample line bundle back to O(nδ). Every positive-dimensional projective fiber would contain a curve of positive O(nδ)-degree. Properness and quasi-finiteness give finiteness. [King, §§2–5, especially Theorem 4.1 and Propositions 4.2–4.3 and 5.2](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf).

**Criterion.** The algebra is E-infinite if and only if (1) is feasible for some U,D with dim Ext¹(D,U)≥2. Equivalently, given the ordinary quotient vectors of U and submodule vectors of D, one may use the closed rational inequalities in (1) with δ=1 and allow rational or real weights. A solution can be chosen rational and cleared of denominators.

For sufficiency the finite morphism produces infinitely many semistable Jordan–Hölder multisets in bounded length. There must be infinitely many stable bricks of one vector. For necessity use the existence of infinitely many stable modules of one vector at one integral weight in E-infinite type. Minimize the total length d of such a vector, allowing the weight to vary. In each stable module B of the chosen vector, take a nonzero proper submodule U of greatest θ-weight and put D=B/U. The extremal property gives (1). The possible vectors, weights for the stability of the two shorter modules, and their isomorphism classes are finite by minimality of d. Some ordered pair of ends therefore yields infinitely many middle terms, forcing dim E≥2. [Mousavand–Paquette](https://arxiv.org/abs/2609.31417v1) and [the extremal-submodule construction](2026-11-27-222404-unique-extensions-at-the-greatest-proper-weight-of-a-stable-brick.md).

## The normalization and its stable open

Let d again be the least varying stable length over all integral weights. Let C be the reduced projective closure of a positive-dimensional irreducible component of a stable moduli space of length d. Then for some U,D as in (1) its normalization is P Ext¹(D,U). The normalization morphism is an isomorphism over the stable part of C. The inverse image of the strictly semistable boundary is finite. In particular the stable part of this component is isomorphic to projective space with finitely many points removed, allowing the empty set of removed points.

The [extension chart at the first varying stable length](2026-11-28-001138-stable-moduli-at-the-first-varying-length-and-auslander-defects.md) gives U,D from the greatest-weight construction and a birational map from P(E) to C via the middle terms. By (1) the finite morphism just proved extends this same chart on all of P(E). Its projective image is C. Normality of projective space gives the normalization claim. There are only finitely many strictly semistable values at this vector, since all their stable factors have length less than d and there are finitely many possible multisets. Their inverse image under the finite morphism is finite as well.

We verify the assertion over the whole stable open. Fix a stable Z in the image. In P Hom(U,Z) consider the nonempty open of injections whose quotient is stable for the displayed weight of D. Its quotients all have vector [D] and length less than d. There are finitely many possible stable isoclasses. Each isoclass is closed within this open by semicontinuity of Hom from the corresponding stable module, so irreducibility makes all quotients isomorphic to D. Distinct points of this open give distinct projective extension classes, since Aut(Z) consists of scalars and End(U)=End(D)=ℂ. Finiteness of the fiber forces dim Hom(U,Z)=1. Applying the argument to epimorphisms gives dim Hom(Z,D)=1.

These two lines give a regular inverse on the reduced stable part. On the variety of representations over that part they are kernels of constant-rank matrices. Locally choose generators, the inclusion and quotient of the sequence. Vertexwise splittings of the quotient and inversion on the image of the inclusion recover a cocycle by regular functions on smaller opens. Different splittings change a coboundary and different generators only rescale its class. The projective class therefore glues and descends by the stable geometric quotient. Over ℂ a closed invariant reduced subvariety over the stable locus has its reduced image as good quotient, by exactness of invariants. The two composites agree with the identities on closed points, hence on these reduced varieties. The statement concerns each component with its reduced structure.

## Which classes give the boundary

For (1) a nonzero ξ has a strictly semistable middle exactly when one of the following maps fails to be injective for a θ-stable module:

    Hom(S,D) → Ext¹(S,U),     j ↦ j*ξ,       ℓ(S)<ℓ(D),
    Hom(U,T) → Ext¹(D,T),     p ↦ p₍*₎ξ,      ℓ(T)<ℓ(U).

In the first case every nonzero j is monic, since a proper quotient of S has positive weight and its image would be proper in D. In the second every nonzero p is epic by the dual argument. A lift or extension of such a map gives a proper weight-zero submodule or quotient of the middle. Conversely take a proper weight-zero submodule Y. If its projection to D is proper, Y∩U must vanish, and Y is a zero-weight semistable submodule lifted from D. Take a stable submodule of Y. If its projection is onto D, the quotient Z/Y is a nonzero semistable proper quotient of U. Take a stable quotient of Z/Y. These give the indicated shorter tests.

At the first varying length there are only finitely many tests and their degeneracy loci together form the finite boundary in P(E). In particular if e=dim E≥2 and a=dim Hom(S,D)>0 in such a chart, then dim Ext¹(S,U)≥a+e−2. Dually, dim Ext¹(D,T)≥dim Hom(U,T)+e−2 when this Hom is nonzero. Indeed a projective hyperplane avoiding the finite boundary restricts the bilinear map in the test to one with no nonzero decomposable tensor in its kernel. The projective dimension formula for the Segre variety gives the bound. If the test never degenerates one may use the whole projective space and gain one more. For e≥3 this also gives complete projective lines of pairwise nonisomorphic stable middle terms on that component.

## An intervening stable submodule or quotient

Fix any real slope μ=η/ℓ and μ-stable modules U,D of slopes a<b. Put c=μ(U⊕D). In E-finite type, dim Ext¹(D,U)≥2 forces either a stable proper quotient of U of slope strictly between a and c, or a stable proper submodule of D of slope strictly between c and b. To see this, try θ=η−cℓ in (1). Its values on U,D are opposite with the required strict signs. If it fails, there is a proper quotient of U of slope below c or a proper submodule of D of slope above c. Use a stable quotient of the lowest Harder–Narasimhan factor in the first case or a stable submodule of the highest factor in the second. Stability of the original ends makes the other inequality strict. If (1) holds for this real weight it has a rational solution after normalization, and the criterion applies.

In particular, for adjacent distinct slopes among stable modules of length at most N, every ordered pair D,U realizing the upper and lower endpoints at those lengths has dim Ext¹(D,U)≤1 in E-finite type. When the extension space is nonzero the unique nonsplit middle is stable of length ℓ(U)+ℓ(D)>N at the slope c. Indeed a proper quotient of U has its least stable quotient of slope at least b, and a proper submodule of D has its greatest stable submodule of slope at most a. These strict inequalities around c give stability of the middle by the [equal-weight case](2026-11-28-182519-stability-of-kronecker-extensions-across-a-torsion-cut.md).

## Canonical implications

The missing implication for Démonet can now be posed entirely in terms of two finite modules, one ordinary extension dimension and a finite system of linear inequalities on ordinary submodule vectors. Unbounded extensions across a torsion cut alone do not establish feasibility of that system. The projective normalization strengthens the earlier birational classification at the first varying length.
