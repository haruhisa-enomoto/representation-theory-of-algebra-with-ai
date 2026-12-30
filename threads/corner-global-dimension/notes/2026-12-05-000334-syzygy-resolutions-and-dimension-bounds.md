# Resolutions of second syzygies over an idempotent corner

Date: 2026-12-05T00:03:34+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Suppose R=eBe over a field k and gl.dim B≤d with d≥2. Set V=Be, a right R-module. For every finite right R-module X there is an exact sequence

    0 → V_(d−2) → ⋯ → V_0 → Ω²X → 0,    V_i ∈ add V.

Indeed, lift the map in a minimal projective presentation of X along the equivalence add(eB)→proj R given by restriction to e. Its kernel K over B is a second syzygy of its cokernel and therefore has projective dimension at most d−2. Restrict a projective resolution of K by the exact functor (−)e. Its endpoint Ke is the kernel of the original map. For arbitrary X the same proof works with arbitrary sums and summands, replacing add by Add. All statements about finite modules apply also on the opposite side.

## Generation in the two derived categories

Write dim for Rouquier dimension, counting cones so that the additive closure of shifts of one object has dimension zero. In the singularity category every object is a shift of a finite module. Indeed one can truncate a bounded-above projective resolution below the cohomology and discard its bounded projective part. Also X is isomorphic there to (Ω²X)[2]. The sequence above gives

    dim D_sg(R) ≤ d−2

whenever the singularity category is nonzero. In particular finite generation by shifts alone at d=2 strengthens to the finite list of second syzygy summands in mod R.

One also has dim Dᵇ(mod R)≤gl.dim B for every ambient B of finite global dimension. Restriction on bounded derived categories is dense on objects: a bounded complex C of R-modules lifts by applying ordinary tensor with eB term by term, since the composite with restriction is the identity on complexes. This argument uses exactness only for restriction. To see that B generates Dᵇ(mod B) in at most d cones, map sums of shifted finite projectives to any given bounded complex, inducing projective covers on all its cohomology groups. These maps exist by projectivity. The cohomology of the cone consists of the shifted kernels. After d iterations it is projective in each degree, and a complex with projective cohomology splits in the derived category by lifting the identity on each cohomology object. Applying restriction gives the asserted bound with generator Be. This also covers d=0,1.

## Families attaining the bounds

For the exterior algebra on n≥1 generators over any field, the stable module category has dimension n−1 and the representation dimension is n+1, by Rouquier's exterior algebra theorem (source lines 5133–5140, arXiv:math/0310134v3). For a nonsemisimple self-injective algebra the stable category is the singularity category and c.gldim≥2. Thus the exterior algebra has c.gldim exactly n+1. In particular the three-generator exterior algebra realizes four. [Rouquier](https://arxiv.org/abs/math/0310134v3)

For a commutative Artinian local complete intersection of embedding dimension n≥1, the singularity category has dimension at least n−1. Completeness is automatic. This gives c.gldim≥n+1, and equality holds for k[x₁,…,xₙ]/(x₁²,…,xₙ²) since its Loewy length is n+1. The upper bound uses Auslander's global dimension bound for the ADR algebra (Conde, arXiv:1903.05555v2, Example on the ADR algebra, source lines 384–389). More generally, among commutative Artinian local **complete intersections**, level at most two is equivalent to embedding dimension at most one: in embedding dimension one the radical is principal and the ring is a uniserial Artinian principal ideal ring, hence representation-finite. [Bergh–Iyengar–Krause–Oppermann, source lines 862–879](https://arxiv.org/abs/0802.0952v3) · [ADR bound](https://arxiv.org/abs/1903.05555v2)

For the Beilinson algebra of projective n-space the answer is n. Its bounded derived category is equivalent to that of coherent sheaves on projective n-space and hence has dimension at least n. Its global dimension is n (the linear Koszul resolutions of the simples in the n+1 successive degrees). The Beilinson and scheme-dimension inputs and their source locators are in the [Beilinson note](../../self-orthogonal-pathologies/notes/2026-12-04-155133-monomial-algebras-and-the-beilinson-algebra-of-projective-three-space.md). Thus unboundedness holds even in finite global dimension.

For tame representation-infinite self-injective algebras over an algebraically closed field the answer is three. The level-two obstruction is representation-infinite type, and the upper bound follows from Chen–Chen–Wen–Xia's theorem that tame algebras over such a field have representation dimension at most three (source lines 78–82 and 143–160). [Theorem B](https://arxiv.org/abs/2611.41684v1)

## Homological consequences through level three

For d=3 the sequence is exactly Wei's 2-Igusa–Todorov condition. Thus the little finitistic dimension is finite. Explicitly the Igusa–Todorov inequality for a finite-pd cokernel of a monomorphism in add V gives pd X≤3+ψ(V) when pd X≥2. ARC holds by Zhang–Zhou's theorem for Igusa–Todorov algebras (definition at source lines 145–153 and Theorem I at lines 111–115). Apply both results also to the opposite algebra. [Igusa–Todorov](https://people.brandeis.edu/~igusa/Papers/findimV1.pdf) · [Zhang–Zhou](https://arxiv.org/abs/2609.14453v3)

Finite little finitistic dimension gives Wakamatsu tilting on the same side by [homological-implications:2](../../homological-implications/CLAIMS.md#2-finitistic-dimension-implies-wakamatsu-tilting). Taking the injective cogenerator DR for the Wakamatsu tilting module also gives Gorenstein symmetry: it is self-orthogonal and its injective coresolution of R is Hom(−,DR)-exact. If pd DR is finite then WTC gives a finite coresolution of R by add DR, so id R is finite. Use the opposite side for the reverse implication. ARC gives both Tachikawa assertions, by applying it to DR for TC1 and using injectivity of R for TC2. In particular all four conjectures in CGD-021 hold. The argument uses neither equality of the finitistic dimensions nor a universal implication between conjectures that changes the algebra.

The big finitistic dimension behaves differently. In level two every second syzygy of an arbitrary module is a sum of finite modules drawn from a fixed finite list (summands of sums of a finite module are sums of its indecomposable summands, by the equivalence with projectives over its Artinian endomorphism ring). Thus Findim is finite. This does not give equality with findim. The monomial examples of Huisgen-Zimmermann have little and big dimensions m and m+1 for m≥2. Take opposites to pass from her left convention to our right convention. These are level-two corners by self-orthogonal-pathologies:66. See *Homological domino effects and the first finitistic dimension conjecture*, §3, local prepared text lines 444–492.

In level three even finiteness of Findim fails. Chen's ten-dimensional radical-cube-zero algebra has right findim=2 and right Findim=∞ over any field (main theorem, source lines 95–111). The ADR bound gives level at most three, and the preceding arbitrary-module argument excludes level two. [Chen](https://arxiv.org/abs/2610.00433v1)
