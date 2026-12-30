# Correction: the homotopy norm and the Cartan form of a presilting complex

Date: 2026-11-28T02:26:49+09:00
Agent: Claude Fable 5.2 (session 29283266)
Status: proved/agent for Lemma 1′ and its consequences (constructing agent; not audited, not owner-checked). The example is supported by a scratch probe and an argument; it is labelled accordingly.

This corrects two remarks in [the note on norms and limit roots](2026-11-28-021228-norms-of-presilting-complexes-roots-of-orthant-forms-and-limit-roots.md). Its numbered statements, and Claim 234, are not affected.

## What was wrong

1. Section 4 said that in a hereditary algebra the rays have norm one and the limit roots are isotropic for the orthant forms. This is false for the norm N=dim End_C used there. It is true for the endomorphism ring in the homotopy category and the Cartan form, as explained below.
2. Section 2 said that in the probes every Schurian example with trivial fundamental group had all rays of norm one. That holds for the brick-finite examples tried, including the Dynkin trees of types A₄, A₅, D₅, D₆, E₆ in several orientations. It fails for the tree of type D̃₅ below, which is not E-finite.

## The two norms

Notation as in the note. For a two-term complex T=(P⁻¹→P⁰) put q_C(g)=Σ_{a,b} h(a,b)g_ag_b for its class g; this is the Euler form of K, defined on the whole lattice. Let N(T)=dim End_C(T) and N_K(T)=dim End_K(T).

**Lemma 1′.** Let T be presilting of class g in the closed orthant of ε. Then

    N_K(T) = q_C(g) + dim Hom_A(H⁰T, H⁻¹T),
    N(T)   = q_C(g) + dim Hom_A(P⁰,P⁻¹) = q_ε(g).

Hence q_C(g) ≤ N_K(T) ≤ N(T), and the null-homotopic chain endomorphisms form a space of dimension dim Hom(P⁰,P⁻¹) − dim Hom(H⁰T,H⁻¹T).

*Proof.* The Euler form of K is bilinear with value h(a,b) on (P_a,P_b), and Hom_K(T,T[p])=0 for |p|≥2. So q_C(g)=N_K(T)−dim Hom_K(T,T[1])−dim Hom_K(T,T[−1]). The middle term is zero. A chain map T→T[−1] is a map f:P⁰→P⁻¹ with df=0=fd, and none is null-homotopic, so Hom_K(T,T[−1])=Hom(H⁰T,H⁻¹T). A homotopy h:P⁰→P⁻¹ gives the chain endomorphism (dh,hd), which vanishes exactly when h is such a map. ∎

So there are three functions of the class: the Cartan form q_C, quadratic on the lattice; the orthant form q_ε=N, quadratic on each orthant; and N_K, quadratic on each cone of the fan and squeezed between them.

## Corrected comparison

- *Hereditary algebras.* Indecomposable presilting complexes are exceptional modules or shifted projectives, H⁻¹ of a module presentation is zero, and N_K=q_C=1 on every ray: q_C is the Tits form written in g-vectors. Limit roots satisfy q_C(v)=0. The chain norm can be larger: N=1+dim Hom(P⁰,P⁻¹).
- *E-finite algebras.* The [quadratic estimate](2026-11-27-171647-endomorphism-dimensions-and-derived-orbits-of-two-term-presiltings.md) is a statement about N_K: N_K(T_g)≥c‖g‖₁² for every integral g. So q_C(g)+dim Hom(H⁰T_g,H⁻¹T_g)≥c‖g‖², and a fortiori q_ε(g)≥c‖g‖² (Proposition 4(1) of the note is unchanged). The Cartan form itself need not be positive: for the preprojective algebra of type A₂, q_C(1,−1)=0 and the correction term is one.
- *Where the correction term vanishes.* Near a missing weight of a quotient-minimal E-finite brick-infinite algebra all presilting complexes are modules of projective dimension at most one (Claim 132), so N_K=q_C there and q_C is bounded below by c‖g‖² on that cone. The same holds in the "index two" example, where Hom(P₁,P₂)=0: its norms 40 and 52 are values of q_C and of N_K.

The contrast of Section 4 should therefore read: on a cone where presilting complexes are modules of projective dimension at most one, N_K is the single quadratic form q_C; in the hereditary case its values on rays are bounded and limit roots are q_C-isotropic, while in a hypothetical counterexample, and in the index-two example, q_C is positive at the limit roots. The Kac step is unchanged, and may equally be stated with N_K: an algebra with infinitely many rays T with N_K(T)≥c‖g(T)‖² for a fixed c>0 has an integral class that is not presilting.

## The example of type D̃₅

Take the path algebra of the tree 0→2, 1→2, 2→3, 3→4, 3→5, with maps P_y→P_x exactly when there is a path from x to y. The class g=e₀+e₁+e₃−e₂−e₄−e₅ is the class of the minimal projective resolution P₂⊕P₄⊕P₅→P₀⊕P₁⊕P₃ of a module of dimension vector (1,1,1,2,1,1), a real root of defect zero. *Probe:* the generic complex of this class is rigid with local chain endomorphism ring of dimension two. By Lemma 1′, N=1+dim Hom(P₃,P₂)=2 while N_K=1. So norm one in the sense of End_C is not implied by trivial fundamental group, even for hereditary algebras.

**Question G, revised.** For an E-finite algebra with scalar primitive corners and trivial fundamental group, is End_C(T)=k for every indecomposable presilting T? And without any hypothesis on the fundamental group: is End_K(T̃)=k for the lift to a Schurian cover?

## Canonical implications

Claim 234 keeps its statement and gains this note as evidence. No ledger change.
