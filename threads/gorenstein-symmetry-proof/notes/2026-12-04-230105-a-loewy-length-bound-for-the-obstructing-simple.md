# A uniform number of steps kills every stabilized simple quotient

Date: 2026-12-04T23:01:05+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

The field is arbitrary. This concerns the actual marked maps of the [finite projective-dimension construction](2026-12-04-230105-countable-constructions-for-simple-embeddings-of-bounded-projective-dimension.md).

Let A be a finite-dimensional algebra with Jacobson radical J, and let ℓ be its Loewy length, so J^ℓ=0. For each finite left X and integer d≥0 form the finite stages X_i described in the cited construction: at each step attach the indicated projective for each member of a basis of Tor_(d+1)^A(U,X_i), for every simple right U. Write h_i:X_i→X_(i+1) for the resulting morphism.

### Filtration of the test module

For every right module Z of Loewy length r, each induced composite

    Tor_(d+1)(Z,X_i) → Tor_(d+1)(Z,X_(i+r))

is zero. This holds even for infinite-dimensional Z. The first step kills the map on Tor for every right simple by definition, hence for every semisimple module by additivity and direct-sum preservation. Project an element in Tor_(d+1)(Z,X_i) to the group for Z/ZJ. After applying h_i its projection vanishes. Exactness for 0→ZJ→Z→Z/ZJ→0 thus lifts its image to Tor_(d+1)(ZJ,X_(i+1)). Repeat down the radical filtration. This proof uses the actual composition of maps and places no monicity assumption on the intermediate stages.

More specifically, if Z has projective dimension exactly d+1 and E_Z=Ext^(d+1)_(right A)(Z,A), with Z finite, the last projective differential gives

    Tor_(d+1)(Z,X)=Hom_A(E_Z,X).

It follows that X→X_r annihilates the sum of the images of all maps E_Z→X. For a simple quotient S of E_Z it annihilates S itself.

### The marked tests in a symmetry failure

Fix n=id(_A A)<∞ and suppose id(A_A)=∞. For the right regular cosyzygies Z_j the [stabilized top Ext](2026-12-04-222520-a-fixed-top-ext-bimodule-in-unbounded-finite-regular-dimensions.md) gives, for every sufficiently large j, p_j=pd Z_j=j+c and E=Ext^(p_j)_(right A)(Z_j,A), with the same nonzero finite E. Fix any d≥0 and choose j such that p_j−d−1≥1. The positive minimal right syzygy

    Z=Ω^(p_j−d−1) Z_j

has projective dimension d+1 and E_Z≅E by dimension shifting. It lies in the radical of the preceding projective, so its Loewy length is at most ℓ−1. Consequently every simple quotient S of E is already killed in the construction with bound d by stage ℓ−1. This holds simultaneously for every finite d, even when increasing d changes all the finite paths and cells.

In particular the following **finite test** decides symmetry for an individual algebra with a specified finite left regular dimension n: form the marked construction with d=n for every simple S with some Ext^t_A(S,A)≠0, t≥2. Symmetry holds if and only if all these marked simples survive through stage ℓ−1. In a symmetric algebra each S embeds in its left injective envelope of projective dimension ≤n and the map there extends through every marked stage. In a failure a quotient S of E has such a high Ext degree by the [simple-quotient theorem](2026-12-04-223018-embeddings-of-the-simple-quotients-of-the-stabilized-top-ext.md) and must be killed by the preceding bound. In particular the test does not require a cutoff on the size of any potentially infinite envelope. This finite characterization does not establish survival of the marked simples in all algebras.

The mark already dies in the first step precisely when some f:C_a→S has f(K_a)≠0, where C_a,K_a are from the direct construction. Maps extending across u_a kill K_a, so testing a basis of the Tor quotient detects all such f. Equivalently S is a simple quotient of the semisimple module (K_a+rad C_a)/rad C_a for some a: the restriction to this submodule of the top of C_a extends across that top, which is semisimple. For a fixed positive syzygy Z above, r successful stages force its Loewy length to exceed r.

### Finite delooping even for an infinite original target

For any finite X, after ℓ stages the map f:X→X_ℓ has Ωᵈf=0 in the ordinary stable category of finite left modules. Apply the first result to every finite right test. Dimension shifting gives Tor₁(Z,Ωᵈf)=0 for every such Z. Put M=ΩᵈX and take Z=Tr M. The elementary transpose identity Tor₁(Tr M,N)=Hom_st(M,N) sends the identity to the stable class of Ωᵈf. The identity follows by dualizing a minimal presentation of M: its next term generates the regular dual of M, so the boundaries in the kernel Hom(M,N) are the maps factoring through finite projectives.

If f is monic, apply syzygies to its short exact sequence, using the horseshoe lemma. Up to projectives the induced monomorphism i:M→V fits into 0→M→V→Ωᵈ(coker f)→0 and represents Ωᵈf. Thus it factors through a finite projective. With W=Ωᵈ(coker f), pull back a finite projective cover Q→W along V→W to obtain V′=M⊕Q, an epimorphism V′→V, and kernel ΩW. Lift a projective factorization of i to this epimorphism. Subtract it from the canonical inclusion M→M⊕Q. The difference factors through ΩW and projecting back to M gives the identity modulo a projective factor. Consequently M is a stable summand of Ω^(d+1)(coker f), with finite witness coker f. This proves del X≤d. In particular an embedding of X in an arbitrary left Y of Gorenstein flat dimension d implies the same bound on the ordinary, finite-module delooping level: embed Y in an ordinary pd≤d module by Emmanouil and extend that monomorphism through every finite stage. This extends the cardinality in Ringel's [Proposition 2.3](https://arxiv.org/abs/2008.10044v4).

Every simple quotient S of the stabilized E has infinite ordinary delooping level also directly: a stable summand ΩᵈS of some finite Ω^(d+1)N would make Tor_(p_j)(Z_j,S) a summand of Tor_(p_j+1)(Z_j,N)=0 for p_j>d, contradicting Tor_(p_j)(Z_j,S)=Hom(E,S)≠0.
