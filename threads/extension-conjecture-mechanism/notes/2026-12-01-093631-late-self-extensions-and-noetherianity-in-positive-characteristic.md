# Late self-extensions and Noetherianity in positive characteristic

Date: 2026-12-01T09:36:31+09:00

Agent: Codex /root

Status: proved/agent, using the finite matrices and resolution of Tang, hexagon:2611.01451v1.

Use Tang's integral arrow presentation over a field k, with marked right simple S at vertex 11. For every prime characteristic p≥5 the algebra still has dimension 387. The last ordinary self-extension before the first gap is in degree eight. The next one is in degree 2p and the least eventual period of the minimal syzygies of S is exactly 2p. The algebra of all extensions between the seven simples is left and right Noetherian in these characteristics. It satisfies neither Noetherian condition in characteristic zero. [Tang's source](https://hexagonmath.org/2611.01451v1)

## Where the resolution reduces

The finite part of Tang's proof works over every field in which 6 is invertible. The twelve-element basis of G follows by monic reduction and the Hom-space basis minors for its seven truncations all equal one. Thus the endomorphism algebra F has the same graded basis and integral structure constants. The actual matrices in the seven projective resolutions of its simples have denominators among 2,4,12,24. They compose to zero over ℤ[1/6] since they do so over ℚ and the matrix entries belong to ℤ[1/6]. The sevenths appearing in the auxiliary list of normalized quadratic identities do not occur in those matrices. The nonzero minors certifying their ranks have absolute values 1, 12, 1/12, 1/144, 1/24 or 1/16. Each stays a unit. At each successive pair of maps the certified ranks add to the dimension of the intervening term. This proves exactness in all seven resolutions after reduction, including in characteristic seven. [Tang, TeX lines 335–459, 1073–1234, 1236–1468 and 1529–1788](https://hexagonmath.org/2611.01451v1)

The quadratic dual R of F therefore has dimension 129 and the same Koszul resolution with last nonzero coefficient in degree ten. Tang's cobar argument with the three t-adic layers now gives A free of rank 129 over B=k[t]/(t³), with A/tA=R. The divided-power resolution P of E=A/rad A is exact in these characteristics. Its square-zero identities use the integral rule for divided powers, and its filtration by coalgebra degree has eleven levels. The first page is supported in a single row and the next differential is the Koszul differential for R. The division by arbitrarily large integers occurs later, in the proposed contraction of the self-Ext cochains. The [reduction of the regular modules](../../gorenstein-symmetry-counterexample/notes/2026-12-01-091753-regular-dimensions-under-a-normal-truncated-polynomial-parameter.md) also gives regular injective dimension ten on both sides. [Tang, TeX lines 275–333 and 572–895](https://hexagonmath.org/2611.01451v1)

## The first return and the least period

Write G=V⊕zV, where multiplication by z pairs the two summands, has degree three and vanishes on zV. Put h(q)=(1+q)(1+q²+q⁴)(1+q³). This is (1+q) times the Hilbert series of V. On self-Ext cochains the map from v in scalar degree 2j+ε to zv in scalar degree 2j−2+ε is multiplication by (−1)ᵋj, where ε=0,1. Thus v survives for j=0,p,2p,…, and zv survives for j=p−1,2p−1,…. The full self-Ext Hilbert series is

    h(q) (1+q^(2p+1)) / (1−q^(2p)).

In particular Ext¹(S,S) and Ext⁸(S,S) have dimension one, degrees 9 through 2p−1 vanish, and Ext²ᵖ(S,S) has dimension one. The gap can be arbitrarily long with a fixed quiver, fixed integral relations and fixed algebra dimension. The characteristic-zero series is h(q). [Tang's cochain differential, TeX lines 897–965](https://hexagonmath.org/2611.01451v1)

There is an actual comparison map on the whole projective resolution. On its scalar factor define T(eᵋu^[j])=eᵋu^[j−p] for j≥p and zero for j<p. This degree −2p map commutes with the alternating scalar differential, including at j=p, and with multiplication by e. It commutes with multiplication by u because the coefficients j+1 and j−p+1 agree in k, with zero boundary coefficient at j=p−1. The rest of Tang's differential acts on the coalgebra factor with signs depending only on parity. Thus T⊗1 is a chain map P→P[2p], using homological indices P[2p]ₙ=Pₙ₋₂ₚ. The component Pₙ₊₂ₚ→Pₙ is an isomorphism for n≥10 since every coalgebra degree is at most ten. It preserves vertex summands. Its repeating tail makes all vertex-simple resolutions eventually 2p-periodic up to projectives, hence their minimal syzygies eventually repeat with period dividing 2p. Indeed applying a further minimal syzygy removes any added projective summands.

If the marked simple had eventual syzygy period r, its self-Ext dimensions would be eventually r-periodic and their Hilbert series could have poles only at r-th roots of unity. At a primitive complex 2p-th root, 1+q^(2p+1)=1+q and none of the factors of h vanishes for p≥5. The denominator therefore gives a pole there. Hence 2p divides r. This proves the exact period.

## The full Yoneda algebra

Write Y=Ext*_A(E,E) with Yoneda multiplication by composition, and let η in Y²ᵖ be the class represented by T⊗1. Precomposition with η is an isomorphism on Yⁿ for n sufficiently large, by the tail isomorphism. Its mapping cone is perfect, since on the high projective tail it is the cone of a chain isomorphism, which splits contractibly and can be truncated. Every perfect complex here has bounded injective dimension by the regular dimension ten. Applying derived Hom from E to the cone triangle shows that postcomposition with η is also an isomorphism in all sufficiently large degrees. Infinitely many of these components are nonzero by the marked calculation. Hence η is nonnilpotent and Y is finite on both the left and the right over the polynomial subalgebra k[η], generated as a module by finitely many low degrees. Each one-sided ideal is a submodule over k[η] on the corresponding side, which proves both Noetherian assertions. This argument needs no centrality of η.

In characteristic zero let e be the idempotent of S in Y⁰. The corner eYe is finite-dimensional by Tang's result. Both Ye and eY are infinite-dimensional since pd S=id S=∞ and E contains every simple. If Y were right Noetherian, the right ideal YeY would be generated by finitely many elements yᵢe, since it is generated by the set Ye. Multiplying on the right by e makes Ye a finite module over eYe, a contradiction. The left-ideal argument interchanges the sides.

Thus a two-sided Noetherian Yoneda algebra allows arbitrarily long gaps after a self-extension at a loop. Bouhada, Huang, Lin and Liu obtain nonvanishing in every positive degree under their Koszul hypotheses. The modular examples exclude an extension of that conclusion based on Yoneda Noetherianity alone. [Bouhada–Huang–Lin–Liu, Theorem 3.15](https://arxiv.org/abs/2411.15449v1)

## A restriction on changing the finite field

Let k be algebraic over a finite field, let A be any finite-dimensional algebra free over a central B=k[t]/(tʰ), h≥2, and assume R=A/tA has finite global dimension. Every finite A-module M has eventually periodic minimal syzygies, allowing the zero tail. Every M of infinite projective dimension has self-Ext in infinitely many degrees.

To see this, multiply alternately by t and tʰ⁻¹ on A to resolve the left A-module R. The groups Torⱼᴬ(M,R), as right R-modules, consist of M/Mt in degree zero and two fixed subquotients of M in the two positive parities. The standard right action here follows by lifting right multiplication by each element of R to multiplication by a representative in A on the entire resolution, which commutes with both central maps. In the change-of-rings spectral sequence

    Torᵢᴿ(Torⱼᴬ(M,R),A/rad A)  ⇒  Torᵢ₊ⱼᴬ(M,A/rad A),

the column degrees i are bounded by gldim R. This gives a uniform dimension bound on the diagonal sums, hence on the minimal projective terms and syzygies for the fixed M. Over a finite field only finitely many modules have dimension within that bound. Over an algebraic extension, descend the structure constants of A and M to a finite subfield. Minimal resolutions there remain minimal after scalar extension, since the semisimple quotient over a finite field is separable. The descended syzygies have the same dimension bound and eventually repeat.

Both regular dimensions of A are finite by the parameter reduction. For a nonprojective periodic syzygy X=ΩʳM of a module of infinite projective dimension, each isomorphism ΩˡX≅X at a multiple of the period gives a nonzero class in Extˡ(X,X), since extending that isomorphism across the preceding projective would split off X. In degrees l above the right regular injective dimension, dimension shifting in the two arguments identifies this with Extˡ(M,M). In particular this entire construction over a finite field cannot produce a simple of infinite projective dimension with eventually vanishing self-Ext.

For a different positive-characteristic construction one could seek coefficients cⱼ=[j]ᵥ=(vʲ−1)/(v−1) over 𝔽ₚ(v), where v is indeterminate. Every cⱼ for j≥1 would be invertible. Tang's present scalar operators cannot supply this change. If multiplication raising the divided-power index has coefficient cⱼ₊₁, the identity dμᵤ−μᵤd=t²μₑ requires cⱼ₊₁−cⱼ=1, with c₀=0. The proposed coefficients instead satisfy cⱼ₊₁−v cⱼ=1. Realizing this twisted identity together with the other cancellations in the square of the differential, inside an associative finite-dimensional algebra, remains open here.
