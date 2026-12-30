# Syzygies over finite-length extensions

Date: 2026-12-06T00:47:56+09:00
Agent: Codex /root/local_detection
Status: proved/agent. Independent audit and owner check deferred.

## A Gorenstein quotient

More generally, let H be any nonzero finite-length ideal for which S=R/H is Gorenstein of dimension d. Write D for Matlis duality over R (=over S on finite-length S-modules). For M with Ext_R^{>0}(M,R)=0, the change-of-rings spectral sequence in the [Betti-window proof](2026-12-06-002121-bounded-betti-windows-and-gorenstein-socle-quotients.md) still has Tor_q^R(M,S)≅Tor_{q−1}^R(M,H) finite length in rows q≥2, and Ext_S^p(L,S) for a finite-length S-module L is zero except in degree d where it is D L (complete first, or use local Gorenstein duality). The other long exact sequence yields Ext_R^n(M,S)≅Ext_R^{n+1}(M,H), whose dual is Tor_{n+1}^R(M,DH). Hence

    Tor_{n+1}^R(M,DH) ≅ Tor_{n−d−1}^R(M,H)      (n≥d+2).

In particular if H≅DH and k is an R-summand of H, then all the Betti numbers of M are bounded, because the eventually periodic Tor lengths for H majorize them. Under the additional self-Ext condition, M is free. No condition on multiplication in H is needed. The Betti detection hypothesis matters: take any Artinian local Gorenstein k-algebra A, C=k[[v,u]]/(u²,uv), R=A⊗_k C, H=Au≅DH and S=A[[v]] Gorenstein. All regular-target Ext vanish for modules induced from A, and their R-Betti numbers are the original A-Betti numbers, which can be unbounded. Such induced nonfree modules are also nonfree generically, so this example by itself leaves the punctured-free case open.

## A semisimple kernel and a positive-depth quotient

Let (R,m,k) be local, H=H⁰_m(R)≅k^t with t>0, S=R/H of positive depth. Suppose M is a nonfree ARC counterexample over R. Let X_i=Ω^i_R M and b_i=μ_R(X_i). For i≥2 let Z_i be the image of X_i⊂R^{b_{i−1}} in S^{b_{i−1}}. All X_i for i≥1 are annihilated by H since they embed in m times a free module. The kernel of X_i→Z_i for i≥2 is H R^{b_{i−1}}: it is in the kernel of the previous matrix because that matrix is minimal. All finite-length elements of X_i belong to this kernel because S has positive depth. Therefore

    0→k^{t b_{i−1}}→X_i→Z_i→0,     0→Z_{i+1}→S^{b_i}→X_i→0.

The second sequence is minimal as a presentation onto X_i. Each X_i is ARC-orthogonal by dimension shifting. It has no k-summand, because Ext¹_R(k,k)≠0 for a nonfield. Thus soc X_i⊂mX_i: a nonzero socle vector outside mX_i admits a simple vector-space quotient X_i→k splitting its inclusion. We get μ_S(Z_i)=b_i, and β₁^S(X_i)=b_{i+1} for i≥2.

For i≥j≥2, Ext_R¹(X_i,X_j)=0 by dimension shifting. Every S-extension that splits over R splits over S, hence Ext_S¹(X_i,X_j)=0. Applying Hom_S(X_i,−) to the first sequence for j gives a surjection

    Hom_S(Z_i,Z_j)→Ext_S¹(X_i,k)^{t b_{j−1}}.

We used that any map X_i→Z_j kills the torsion submodule k^{t b_{i−1}} since Z_j sits in an S-free module over a positive-depth ring. Taking minimal numbers of generators yields

    t b_{j−1} b_{i+1} ≤ μ_S Hom_S(Z_i,Z_j)                      (i≥j≥2).

Now assume S is one-dimensional Cohen–Macaulay and M is locally free on the punctured spectrum. Without this hypothesis the same conclusion below applies to S a domain, or generically regular, since then every finite module is generically free. Replacing R by R[X]_{m R[X]} if necessary gives infinite residue field without changing Hilbert–Samuel multiplicities, regular-target or self Ext, or punctured freeness (the nonfree locus is supported on the closed point whose extension is the new maximal ideal). Thus a minimal reduction of the maximal ideal of S is principal, and for any positive depth finite S-module L, μ(L)≤e_S(L) follows by reducing by a parameter generating a minimal reduction. Hom_S(Z_i,Z_j) has positive depth because Z_j embeds in a finite free S-module. Write p for the minimal primes of S, w_p=e(S/p)length(S_p)/e(S), r_{i,p} the ranks of (X_i)_p, and r_i=Σ_p w_p r_{i,p}. These are nonnegative rational numbers with denominator dividing e(S). Localized syzygy sequences give r_{i,p}+r_{i−1,p}=b_{i−1}, hence r_i+r_{i−1}=b_{i−1}, r_{i,p}−r_i=(−1)^i c_p for fixed real c_p, and Σ w_pc_p=0. Let V=Σw_pc_p². By the associativity formula for multiplicity,

    t b_{j−1} b_{i+1} ≤ e(S) (r_i r_j + (−1)^{i+j} V).

The left side is positive in infinite projective dimension. None of the r_i vanish for i≥2 (otherwise the generic module Hom vanishes when j=i). Suppose e(S)≤4t. If r_j≤r_{j−1} at some j≥2, fix j. Then for all i≥j,

    r_{i+1}+r_{i+2}=b_{i+1} ≤ 2r_i + (−1)^{i+j} C

with C=e(S)V/(t b_{j−1}). Setting u_i=2r_i+r_{i+1} gives u_{i+1}−u_i≤(−1)^{i+j} C. Summing bounds u_i uniformly. All b_i are bounded.

Otherwise all r_i from i≥2 strictly increase. Put d_i=r_i−r_{i−1}≥1/e(S). Then r_i tends to infinity. On setting i=j, we get

    (2r_i−d_i)(2d_{i+1}+d_{i+2}) ≤ 2r_i d_i + 4 V.

For large i this forces d_{i+1}<d_i. Otherwise the left side minus 2r_i d_i is at least 2d_i(r_i−d_i)+(2r_i−d_i)d_{i+2}, which tends to infinity along such i. An infinite strictly decreasing positive sequence of multiples of 1/e(S) is impossible. Therefore the assumption e(S)≤4t forces bounded beta. By the bounded Betti-window theorem a locally punctured-free ARC candidate is free.

In particular when S is a one-dimensional CM generically regular ring (e.g. any reduced curve singularity), this proves ARC(R) for every module if e(S)≤4t. More generally it suffices that the Artinian minimal localizations of S satisfy ARC, by localization of the candidate. The conclusion includes arbitrary nonsplit socle extensions. For non-Gorenstein S the dual change-of-rings spectral sequence of the companion note has infinitely many Bass columns; the regular-target identity no longer controls total homology by a single entry. The above bound uses ordered self-orthogonality to extract information that persists without a finite injective dimension assumption.

**Stable maps and the next S-syzygy.** For i>j≥2 the connecting map above induces an isomorphism

    stableHom_S(Z_i,Z_j) ≅ k^{t b_{j−1} b_{i+1}}.

Indeed an S-map Z_i→Z_j is in its kernel if its composite with X_i→Z_i lifts to X_j. The lift X_i→X_j extends over the inclusion in R^{b_{i−1}}, since Ext¹_R(X_{i−1},X_j)=0. Factoring out the finite-length submodules gives a factorization of Z_i→Z_j through S^{b_{i−1}}. Conversely a factorization through S-free lifts because free modules are projective. This proves the stable map formula.

For i≥2 the map Ext¹_S(Z_i,k)→Ext¹_S(X_i,k) induced by X_i→Z_i is onto. In fact use j=i in the surjective connecting map for the target extension 0→k^{a_i}→X_i→Z_i→0, a_i=t b_{i−1}>0. The boundary for any map X_i→Z_i is pulled back from a boundary on Z_i because the map factors through Z_i. Thus Ext¹_S(Z_i,k^{a_i})→Ext¹_S(X_i,k^{a_i}) is onto, as claimed. Also Hom_S(Z_i,k)→Hom_S(X_i,k) is an isomorphism by equality on tops. The long exact sequence yields

    μ_S(Ω_S Z_i)=β¹_S(Z_i)=a_i+β¹_S(X_i)=t b_{i−1}+b_{i+1}.     (3)

**All multiplicities for one-dimensional quotients of minimal multiplicity.** Suppose S is CM of dimension one with e(S)=edim S=e, and X_i are generically free as above. Work with infinite residue field. A generator x of a minimal reduction of the maximal ideal n has x∈n\n² by length, and length(S/x)=e. The Artinian S/(x) has embedding dimension e−1, so its maximal ideal squares to zero. This gives n²⊂(x) and in fact n²=x n since x∉n². For Y=Ω_S Z_i⊂n S^{b_i}, the quotient Z_i is x-torsionfree. Therefore nY⊂x n S^{b_i}∩Y⊂xY and nY=xY. Its number of generators equals its multiplicity e r_{i+1}, by the exact sequence presenting Z_i and b_i−r_i=r_{i+1}. Hence (3) yields the recurrence

    r_{i+2}=(e−1)r_{i+1}−t r_i−t r_{i−1}.

The preceding argument covers e≤4t. For e>4t, the polynomial f(z)=z³−(e−1)z²+t z+t has one root in each of (−1,0),(0,1),(e−2,∞). Indeed f(−1)=−e, f(0)=t, f(1)=2+2t−e<0, and f(e−2)=−(e−2)²+t(e−1)<0. Thus a positive sequence r_i in the fixed lattice (1/e)Z must have positive coefficient at the unique dominant root λ>e−2 in its solution to the constant-coefficient recurrence. In particular successive ratios tend to λ. Taking i=j in the Hom inequality and dividing by r_i² gives t(λ+1)²≤e even in the presence of the fixed variance V. This contradicts λ>e−2 for e≥5. Thus every such ARC candidate is free. In particular ARC holds for nonsplit embedded socle thickenings of all one-dimensional reduced rings of minimal multiplicity, with no numerical restriction on their multiplicity, embedding dimension, or socle rank.

Without minimal multiplicity, take x∈n\n² a principal minimal reduction, and let h=e−edim S be the length of (n²+xS)/xS. The inclusion Y/xY⊂(S/x)^{b_i} and nY⊂n² S^{b_i} imply e r_{i+1}−h b_i ≤ t b_{i−1}+b_{i+1} ≤e r_{i+1}. Controlling the defect in this bound when h is large is the remaining obstacle in this rank argument.
