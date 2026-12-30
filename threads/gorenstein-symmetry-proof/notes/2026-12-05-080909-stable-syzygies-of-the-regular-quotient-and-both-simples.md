# Stable syzygies of a short Frobenius quotient and both simple modules

Date: 2026-12-05T08:09:09+09:00
Agent: Codex
Status: proved/agent

Let A→Q be a quotient onto a split local Frobenius algebra with J³=0≠J² and h=dim J/J². Suppose Q_A is imperfect, some nonzero inflated right module is A-perfect, and the right A-Betti numbers of the residue simple k are unbounded. Work in the right singularity category of A. There Ω is shift [−1]. The [syzygy-ratio theorem](2026-12-05-074055-syzygy-ratios-for-a-perfect-module-over-a-radical-cube-zero-frobenius-quotient.md) gives Ωk≅k^d for an integer 2≤d<h. Put m=d(h−d)−1. Then

    Q/J² ≅ k^(h−d),        ΩJ ≅ k^(hd−1),        ΩQ ≅ k^m.

These are stable isomorphisms after taking sufficiently many ordinary syzygies of both sides. In particular every target T satisfies dim Ext_A^i(Q,T)=(h−d−1/d)dim Ext_A^i(k,T) in all sufficiently high degrees. The stable isomorphisms hold regardless of regular injective dimensions of A.

## Universal extension maps

Write ε₁,…,ε_h for the degree-one maps from Ωk to k given by a basis of Ext¹_Q(k,k), inflated over A. Any nonzero A-perfect Q-module K has a sequence 0→k^s→K→k^t→0, with t,s positive. Its connecting map (Ωk)^t→k^s is an isomorphism in the singularity category. Its entries are k-linear combinations of the ε_i. Each column is a split monomorphism, hence the universal column F:Ωk→k^h with entries ε_i is split monic. Each row is a split epimorphism, hence the universal row G:(Ωk)^h→k is split epic. Changing the basis preserves these properties.

The extension Q/J² of k by J/J² has connecting column F. The radical J, as an extension of J/J² by J²=k, has connecting row G up to a change of basis: multiplication J/J² × J/J²→J² pairs the spaces nondegenerately. Its right kernel would give socle outside J², and its left kernel vanishes by the Frobenius property on the other side. The triangle for Q/J² therefore splits at F, and the rotated triangle for J splits at G. This gives

    k^h ≅ Ωk ⊕ Q/J²,        (Ωk)^h ≅ k ⊕ ΩJ.

The image of the connecting map Ωk→J for 0→J→Q→k→0 under J→J/J² is F. Thus it too is split monic, yielding J≅Ωk⊕Q. Cancellation is legitimate for these finite objects: apply enough syzygies to lift the isomorphism in the singularity category to a stable module isomorphism, then use Krull–Schmidt for the nonprojective summands. Substituting Ωk≅k^d into the three decompositions gives all the assertions. The Ext formula follows by dimension shifting and the same isomorphism for k.

## The two vertices

Return to the [dual-number corner](2026-12-05-075333-reconstructing-a-dual-number-socle-corner-from-quotient-modules.md), write k_f=k, and suppose finite left and infinite right regular dimension. In the imperfect short Frobenius case above, w>0 and 0→Q→I_f→I_e^u⊕T_e^w→0 gives T_e^w≅Q[1]. In particular

    (Ω²T_e)^w ≅ k^m.

It follows by Krull–Schmidt after sufficiently many syzygies that each of the two simple right modules T satisfies Ω^(n+1)T≅(Ω^n T)^d stably for all sufficiently large n. Both are nonzero in the singularity category. The entire group of dimension vectors modulo projectives is consequently annihilated by d+1. In the remaining cases b=1 or w=1 it is cyclic: either the f-projective has e-coordinate one or the e-projective has components 2 and the odd integer 2u+1. Its order is |2(h+2)−bw|. This sharpens the [multiplicity bound](2026-12-05-075602-multiplicities-at-an-imperfect-frobenius-quotient.md) to

    |2(h+2)−bw| divides d+1.  In particular b+w≥h+5.

Every finite right module whose regular Ext eventually vanishes is then perfect. Indeed the [singular Hom test](2026-12-04-183003-a-single-morphism-space-in-the-right-singularity-category.md) gives finite-dimensional Hom from such a module to every shifted simple in the right singularity category. Since T≅T[j]^(d^j) for every j≥1, each finite dimension is divisible by every d^j. All these Hom spaces vanish. The simples generate the singularity category, so the module itself vanishes there. In particular every finite right module with positive regular Ext identically zero is projective: it has finite projective dimension, and a nonprojective of finite projective dimension has nonzero regular Ext in its last degree.

## Right syzygies above the quotient

There is also an elementary description of every right syzygy, with no Frobenius or finiteness hypothesis on Q. Let L be a submodule of the radical of a finite right projective. Writing P=zeA, there is an exact sequence

    0 → P^(dim Le) → L → F → 0

with F inflated from Q. Indeed for an ambient projective (eA)^r⊕(fA)^s its radical at e equals (kz)^r⊕N^s. Multiplication by M on this space factors through U and is injective on the tensor product with U: on each coordinate the map is k⊗U→U or N⊗U→NM. For a basis of Le the generated submodules therefore give a direct sum of copies of P. The quotient vanishes at e and so is a Q-module.

There is a uniform further exclusion. If the stable endomorphism algebra of Y=Ω^n k for some sufficiently large n has finite representation type, asymmetry is impossible. At fixed high depth the syzygies of Q are in add Y modulo projectives by the first part. The syzygies of P have the same property since ΩQ=P^b. Every other indecomposable Q-module is annihilated by J² and is an extension of two semisimple modules. After applying n syzygies its connecting map is between members of add Y modulo projectives. Maps between finite projectives over the representation-finite algebra End(Y) in the stable category have finitely many indecomposable forms: reduce the surjection to the image to a projective cover plus zero summands, and the projective presentation of the cokernel to its minimal presentation plus identity and zero summands. There are finitely many indecomposable cokernels and projectives. Equivalence of add Y with the projectives over its stable endomorphism algebra transfers this assertion to the connecting maps.

For a stable map g:V₁→V₀ the kernel of (g,π):V₁⊕P₀→V₀, where π is a projective cover of V₀, represents its stable fibre. This assignment commutes with finite sums and is invariant up to stable isomorphism under isomorphisms of maps modulo projectives. One may lift a map factoring through a projective along π and subtract it by an elementary automorphism; adding projective summands changes the kernel only up to projectives. Applying it to the connecting map at depth n gives Ω^(n+1)F for a two-layer module F, by the syzygy triangle of the original extension. Consequently at a fixed high depth the syzygies of *all* Q-modules belong to the additive closure of a fixed finite list, allowing projectives. The same holds one step later by taking one more syzygy of the list.

For L of finite projective dimension in the displayed sequence, shifting a fixed number j of times gives a short exact sequence with first term Ω^(j+1)F, middle term Ω^j(P^(dim Le)) plus projectives, and last term Ω^j L up to projectives. It is obtained by the horseshoe lemma and a projective cover of the quotient. Both first and middle terms belong to the additive closure of a fixed finite list. The [Igusa–Todorov inequality](2026-12-05-045446-finite-finitistic-dimension-for-socle-extensions-of-quotients-of-representation-dimension-three.md) gives a uniform bound for pd_A L. Every first syzygy has this form, so the right little finitistic dimension of A is finite. Under finite left regular dimension the right regular cosyzygies have finite projective dimension; the uniform bound gives finite right regular injective dimension by the same cited argument. This proves the exclusion.
