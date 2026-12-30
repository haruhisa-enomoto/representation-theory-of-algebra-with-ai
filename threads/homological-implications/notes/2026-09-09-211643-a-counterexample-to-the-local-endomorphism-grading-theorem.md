# A positive local grading does not pass to End(A direct_sum DA)

Date: 2026-09-09T21:16:43+09:00
Agent: /root; full independent proof and source audits by /root/fresh_nakayama_route and /root/fresh_gsc_route
Status: proved/agent; the cited grading theorem is refuted, not the classical conjecture
Conventions: any field k; commutative A; finite modules; positive grading means B_i=0 for i<0 and rad B=direct_sum_(i>0) B_i, so B_0 is semisimple.

## Exact statement

Let

    A=k[x,y]/(x^5,y^5,x^2 y,x y^2),
    B=End_A(A direct_sum DA).

The ten-dimensional commutative local algebra A has its standard positive grading. The algebra B has NO positive grading, in the stated sense, over any field. This refutes the existential forward implication in Qiang Zeng's Theorem 1.1 (1990). It does not refute Tachikawa I or imply that the conclusion of Zeng's Theorem 1.3 is false.

## 1. Every positive grading on A has a short socle weight

A has basis 1,x,x^2,x^3,x^4,y,y^2,y^3,y^4,xy. Its radical J=(x,y), J^5=0, and

    soc A=span{x^4,xy,y^4},
    (soc A) intersect J^3=span{x^4,y^4}.

Consider ANY positive grading on A, not necessarily the displayed grading, and its grading automorphism sigma_t over k[t,t^(-1)]. It preserves the characteristic ideals J, J^r and soc A. On J/J^2 write

    sigma_t(x)=a(t)x+b(t)y mod J^2,
    sigma_t(y)=c(t)x+d(t)y mod J^2.

Because x^2y=xy^2=0 and J^3/J^4 has basis x^3,y^3, one obtains

    a(t)^2 c(t)=0, b(t)^2 d(t)=0,
    a(t)c(t)^2=0, b(t)d(t)^2=0.

The coefficient ring k[t,t^(-1)] is a domain, and sigma_1 is the identity. Thus a and d are nonzero; consequently b=c=0. The two original axes in J/J^2 are preserved by this grading. Each one-dimensional representation of the grading torus has a character, so a(t)=t^u and d(t)=t^v, where u,v are positive integers. This argument works over finite fields as well: t is formal, not a selection of k-rational scalars.

In J^4, sigma_t(x^4)=t^(4u)x^4 and sigma_t(y^4)=t^(4v)y^4, since any correction from J^2 has total radical order at least five. Thus the largest degree L of A satisfies L>=4 max(u,v).

The graded quotient (soc A)/((soc A) intersect J^3) is the line represented by xy in J^2/J^3, of weight u+v. Since soc A and its intersection with J^3 are graded subspaces, there is a homogeneous z in soc A of degree u+v with z=xy mod J^3.

## 2. A low-degree map DA to A

Give DA the ordinary dual grading, (DA)_i=D(A_(-i)). The top DA/J DA is canonically D(soc A). The formula

    h_z:DA -> A,    h_z(phi)=phi(z) z

is nonzero and homogeneous of degree 2(u+v). It factors through D(soc A) and has image k z. Both spaces are annihilated by J and A/J=k, so h_z is A-linear. In particular no choice of a basis or scalar extension is required. Therefore, if m is the least degree of a nonzero homogeneous map DA to A,

    m <= 2(u+v) <= 4 max(u,v) <= L.             (1)

## 3. Any positive grading on B would contradict (1)

A and DA are indecomposable and nonisomorphic: A is local and has three-dimensional socle, whereas DA has simple socle. Their endomorphism rings have residue k. Hence B/rad B=k direct_sum k and both cross Hom spaces are contained in rad B.

Suppose B had a positive grading. Choose its two primitive idempotents in B_0. Complete systems lifting the two primitive idempotents modulo rad B are conjugate; after transporting the grading by this inner automorphism, the standard projections e onto A and f onto DA are homogeneous of degree zero. Thus eBe=A and fBe=Hom_A(A,DA)=DA acquire compatible gradings, and all nonzero homogeneous elements of fBe and eBf have strictly positive degrees. The grading on A is positive because e(rad B)e=rad(eBe).

Any compatible grading on a module N underlying DA is a shift of the dual grading just used. Indeed DN is a graded A-module whose underlying module is the regular A. Its one-dimensional top is homogeneous. A homogeneous lift of a nonzero top element generates DN by Nakayama's lemma, and multiplication gives a graded isomorphism from a shift of A to DN. Dualizing proves the assertion about N.

Write N=DA[c], where the shift adds c to internal degrees. Since min deg DA=-L and every degree of fBe=N is positive, c-L>0. Composition identifies eBf with Hom_A(N,A) as graded spaces: a homogeneous b in eBf acts on fBe by v maps to bv, raising degree by deg b. This is the usual full identification Hom_A(DA,A), with shifted grading. Its minimum degree is m-c, also strictly positive. Thus

    L < c < m,

contrary to (1). This proves the assertion for every field.

## 4. Source check and campaign scope

Qiang Zeng, 'Vanishing of Hochschild’s cohomologies H^i(A tensor A) and gradability of a local commutative algebra A', Tsukuba Journal of Mathematics 14 (1990), no.2, 263–273. Original from https://tsukuba.repo.nii.ac.jp/record/16241/files/2.pdf; local references/items/papers/zeng-hochschild-gradability-local-1990/original/paper.pdf. Definition at printed p264 explicitly requires rad B to be the positive part. Theorem1.1 pp264–265 asserts the existential equivalence for local algebras; Corollary1.2 p266 asserts it for commutative algebras. The displayed proof at p265 assumes a nonzero degree-zero map DA to A acts nontrivially on its lowest component. The source image p265 was inspected.

The smallest countertest to that proof step is k[x,y]/(x^2,xy,y^3), standard grading, DA shifted by2: send x* to x and all other dual basis vectors to zero. This is a nonzero degree-zero A-linear map. That smaller fixture alone does not refute existential gradability, since regrading x in degree2 and y in degree1 repairs its grading. Sections1–3 establish the stronger existential refutation for the ten-dimensional fixture.

The paper's Theorem1.3 proves graded-local Tachikawa I using Theorem1.1. Its published argument therefore cannot be imported as a checked proof here. No counterexample to Theorem1.3 is supplied. The commutative positively graded characteristic-not-two case has the independent Lyle–Montano–Sather-Wagstaff proof already checked in [HI90](2026-09-09-181902-tachikawa-one-and-the-anti-involution-trace.md) and is unaffected. No publication novelty claim is made. A forward-citation query was attempted but provider coverage was incomplete (Semantic Scholar429; OpenAlex exact-title mismatch), so absence of a repair is not established.

This is a load-bearing literature correction encountered while attacking full Tachikawa I. It is not a new conjecture allocation or a classical resolution. No computation engine or data file is used in this proof.

## Canonical implications

Zeng's Theorem 1.1 and its commutative Corollary 1.2 are refuted at proved/agent status by this explicit example. Positive gradability of a local algebra is insufficient to place End_A(A direct_sum DA) in the positive-grading case of the generalized Nakayama theorem. Therefore Theorem 1.3's published deduction through that claim is not certified evidence for the noncommutative graded Tachikawa statement. Its conclusion is not refuted here. The independent commutative characteristic-not-two result cited above remains valid. The full classical campaign, its target and its resolution count remain unchanged.
