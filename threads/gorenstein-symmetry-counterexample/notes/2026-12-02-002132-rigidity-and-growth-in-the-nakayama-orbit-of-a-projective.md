# Rigidity and growth in the Nakayama orbit of a projective

Date: 2026-12-02T00:21:32+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check pending.

Let A be a finite-dimensional algebra, of finite left regular injective dimension, over ℚ or an algebraically closed field. Work with right modules. Let S(P)=P⊗ᴸ_A DA be the derived Nakayama functor on perfect complexes. For a nonzero bounded complex X put

    hr(X) = (1+max supp H*(X)−min supp H*(X)) · maxⱼ dim Hʲ(X).

For each indecomposable projective P, either SᵖP≅P[h] for some p≥1 and integer h, or hr(SⁿP) tends to infinity. In particular any projective of infinite injective dimension must satisfy this growth criterion. This applies to any algebra in the stated orientation, independently of a square-zero or endomorphism presentation.

Finite left dimension says that the right module DA has finite projective dimension. Thus S maps perfect complexes to perfect complexes. For perfect T,U the identity D Hom(T,U)=Hom(U,ST) gives right Serre duality and makes S fully faithful. The identity follows first on projectives and then on bounded complexes. All SⁿP are rigid, meaning Hom(SⁿP,SⁿP[1])=0. For any perfect Q, SQ is a bounded complex of injectives since the ordinary Nakayama functor takes projectives to injectives.

For fixed A and b the finite projective dimensions of modules of k-dimension at most b have a uniform bound. On the varieties of such modules the condition pd M≤e is open: it is the vanishing of Tor_{e+1}(M,A/rad A), which detects the (e+1)-st minimal projective term. A fixed free resolution of the left semisimple module computes this Tor by a complex with algebraic differentials. The ascending sequence of open loci stabilizes by Noetherianity. The dimension bound on modules is essential here.

After a shift, perfect complexes with hr≤b have cohomology in [0,b−1], bounded in dimension by b. Resolve these cohomology modules by bounded-above projective resolutions and form the truncation triangles. All terms in degrees 0 through b−1 of the resulting projective model are uniformly bounded: only the first b steps of each resolution enter there and every free cover and its kernel admit bounds in terms of the preceding dimension and dim A. Good truncation at zero replaces the bottom by a single module of bounded dimension. This module has finite projective dimension, by the triangle separating it from the bounded complex of higher projectives and the perfect total object. The module bound from the previous paragraph gives projective models of uniform size and amplitude for the entire family. Only finitely many lists of projective terms can occur.

Over an algebraically closed field each rigid complex has open orbit in the variety of complexes with its fixed projective terms. There can be only finitely many such orbits since the variety has finitely many irreducible components. [Jensen, Su and Zimmermann, Degenerations for derived categories, Lemma 5](https://arxiv.org/pdf/math/0409570#page=9). Over ℚ the same finiteness holds for the given complexes after scalar extension: when two bounded projective complexes become isomorphic, the open set of quasi-isomorphisms in their space of chain maps is nonempty over the algebraic closure and hence has a rational point.

If hr stays bounded on a subsequence of SⁿP, two terms must therefore coincide up to shift. Full faithfulness cancels the common power of S, giving SᵖP≅P[h]. Since the left side is represented by a bounded injective complex, P has finite injective dimension. Conversely, periodicity up to shift makes hr bounded. Growth of the orbit by itself does not certify that P has infinite injective dimension.
