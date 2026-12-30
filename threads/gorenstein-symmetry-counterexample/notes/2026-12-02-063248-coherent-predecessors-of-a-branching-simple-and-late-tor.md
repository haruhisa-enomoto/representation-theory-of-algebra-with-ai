# Coherent predecessors of a branching module and late branching over the five-vertex algebra

Date: 2026-12-02T06:32:48+09:00
Agent: Codex, receiver and finite_gluing
Status: proved/agent. The general arguments hold over any field. The two explicit triangular algebras at the end are over ℚ.

## What finite right regular dimension requires of left syzygies

Write Ω for the kernel of a minimal left projective cover and Σ for the cokernel of a left injective envelope. If the right regular module of a finite-dimensional algebra A has injective dimension d, every finite left injective has projective dimension at most d, by vector-space duality. For every finite left module M and every D≥d+1 there is an actual isomorphism

    Ω^(D+1) ΣM ≅ Ω^D M.

Indeed apply the horseshoe lemma to 0→M→I→ΣM→0 using minimal resolutions on the two ends. In degree d the resulting exact sequence of syzygies has projective middle term, since it is a dth syzygy of I. Its kernel Ω^d M is therefore Ω^(d+1) ΣM plus a projective summand, by splitting off the excess over a minimal cover. One more minimal syzygy removes the projective summand. This also applies at d=0 by using the original short exact sequence.

Suppose Ω^p S≅S^r for a nonprojective indecomposable left module S, some p≥1 and r>1. Take D=ap≥d+1. There is a single sequence of finite left modules Z_j=Ω^D Σ^j S with

    Z₀ ≅ S^(r^a),     Ω Z_(j+1) ≅ Z_j   (j≥0).

In particular the multiplicity at the endpoint is fixed while the length is arbitrary. The short exact sequences for consecutive terms splice into a projective coresolution of that fixed module, with each map preceding a minimal projective cover. Even without any assumption on the right side, the branching identity forces infinite *left* regular injective dimension. Otherwise the identity and dimension shifting give Ext^{>0}(S,A)=0. On modules all of whose positive Ext into A vanish, Ω induces isomorphisms on stable Hom. To see this lift a homomorphism of syzygies to a map of projective covers, using Ext¹ of the source module into the target projective, and take cokernels. The same extension property permits the removal of any factorization of a syzygy map through a projective; the induced map on stable Hom is injective as well. Thus stable End(S) would have the same dimension as stable End(S^r). The former is nonzero and finite, and the latter has r² times that dimension.

## A necessary condition on the other corner

Let D_r have basis 1 and r≥2 radical generators with all products of radical generators zero. Its left simple is S. For any finite-dimensional B and finite bimodule V form the upper triangular algebra

    A = [ D_r    V ]
        [  0     B ].

Regard S as an A-module at the upper corner. Its minimal resolution is the one over D_r, so ΩS=S^r. For any A-module Z its lower component eZ is a B-module, and

    e Ω_A Z ≅ Ω_B eZ.

Indeed the B-component of the top of Z is the top of eZ. The lower components of a minimal A-projective cover thus give its minimal B-projective cover, and restriction to e is exact. A module supported entirely at the upper corner has the same minimal syzygies over A and over D_r.

If id(A_A) is finite, use the coherent sequence above with p=1. Its lower components cannot all vanish. Otherwise, for n≥1, ΩⁿZ_n is a semisimple D_r-module with multiplicity divisible by r^(n−1), since the first syzygy is semisimple and each further syzygy multiplies the multiplicity by r. A fixed positive multiplicity cannot satisfy these divisibilities. At the first nonzero lower component eZ_l the preceding lower component is zero. Thus P=eZ_l is a nonzero projective B-module. Setting Q_j=eZ_(l+j) yields

    Q₀=P,     Ω_B Q_(j+1) ≅ Q_j,     pd_B Q_j=j   (j≥0).

In particular the quotient corner must support a single infinite chain with a fixed nonzero projective endpoint. Infinite little finitistic dimension alone supplies modules with arbitrarily large finite projective dimensions and does not specify compatible minimal covers. When B has finite little left finitistic dimension f, every equality Ω_A^n Z≅S^b for n≥f+2 forces r^(n−f−2) to divide b. In fact eZ then has finite projective dimension at most f, so Ω_A^(f+1)Z is supported at the upper corner, and one further syzygy there is semisimple.

There is a further consequence for finding a minimal counterexample. Every lower primitive left A-injective restricts to the corresponding B-injective, and left A-projectives restrict to B-projectives or zero. Thus id(A_A)<∞ gives id(B_B)<∞. The modules Q_j above force id(_B B)=∞: the last term of a finite minimal resolution of length j detects nonzero Ext^j(Q_j,B), since a split last differential would contradict minimality. Consequently B itself would already violate Gorenstein symmetry in the same orientation. An upper triangular attachment of D_r in this orientation cannot produce the first counterexample from a smaller algebra satisfying symmetry, for any bimodule V.

In particular a split basic algebra of smallest dimension among counterexamples cannot have a simple with ΩS=S^r for r>1, on either side. For a left simple with this property the column Ae_f has radical supported on f. Thus (1−f)Af=0 and fAf is precisely D_r, since its radical is annihilated by the algebra radical. This is the triangular presentation above. The branch forces the left dimension infinite, and a finite right dimension would descend to a smaller counterexample. The case f=1 is already excluded by the divisibility argument over D_r. The statement for a right simple follows by taking opposites.

## How late branching can arise over the 336-dimensional algebra

Let R=Γ⋉J be the rational five-vertex algebra. Write X_m=iN(V_m,−m) for its inflated lowering modules, of projective dimension p_m=2m+4. Take a right R-module U and V=S⊗_k U in the triangular construction. If X is a finite left R-module, denote its inflation from the lower diagonal by i_R X and put

    P(z)=∑ dim Tor_i^R(U,X) z^i.

The lower terms of the minimal A-projective resolution of i_R X have the same multiplicities as the minimal R resolution, and the series counting the projectives at the upper vertex is zP(z)/(1−rz). To see this let P_• be the minimal old resolution. The complex Ae⊗_R P_• maps onto i_R P_• term by term, with kernel i_D(S⊗_k (U⊗_R P_•)). Over k the complex in parentheses is homotopy equivalent to its graded homology with zero differentials. Inflating the corresponding shifted resolutions of S gives an upper-corner projective resolution of the kernel complex. The cone of its lifted map to Ae⊗_R P_• resolves i_R X. All differential blocks are radical. In particular every cross term goes from an upper projective to a lower projective, which have different indecomposable types. This proves minimality. For pd_R X=p<∞ the (p+1)st syzygy is supported upstairs and is exactly the sum of the syzygies Ω_D^(p−j) S, repeated dim Tor_j times, taken over j≤p. Indeed its projective presentation is the remaining tail of the cone starting in degree p+1. Beyond that term the old complex is zero and the differential in the tail has only the separate upper-corner resolution blocks. Consequently

    Ω_A^(p+1) i_R X ≅ S^(r^p P(1/r)).

The [exact Tor calculations](2026-12-02-062754-first-and-last-tor-for-lowering-modules-and-jordan-extensions.md) supply two choices. For U=iDN₀, of dimension 16, the polynomial is (1+z+z³+z⁴)(z+z²)^m. The first upper projective appears in degree m+1 and the multiplicity of S in the (2m+5)th syzygy is (r⁴+r³+r+1)(r+1)^m. For the right terminal module T=(DN₀)⊗_Γ R, of dimension 48, and m≥1, the Tor polynomial is z²(1+z+z³+z⁴)(z+z²)^(m−1). The first upper projective appears in degree m+2 and the eventual pure multiplicity is (r⁴+r³+r+1)(r+1)^(m−1).

At r=2 the two algebras have dimensions 355 and 387. In dimension 387 the last multiplicity is 27·3^(m−1). Branching can therefore start arbitrarily late with top Tor of dimension one, even though the later pure multiplicity is unbounded. Both regular injective dimensions of these algebras are infinite. The upper simple gives left infinity. For the right side, restrict the left injectives indexed by the lower corner to R. They restrict to the old left injectives. Projectives restrict to projectives or zero, so a finite uniform projective dimension would descend to the old injectives, contradicting the infinite right regular dimension of R.

The known lowering resolutions themselves cannot be spliced to give the Q_j above. For m≥1, the first regular Ext of Ω_R^(p_m−2) X_m is T^m, by dimension shifting and the [penultimate regular Ext calculation](2026-12-02-045700-two-consecutive-regular-ext-groups-exclude-every-kronecker-realization-of-the-five-vertex-edge.md). Thus even the modules two steps from the projective endpoint differ stably as m varies. This observation concerns the full lowering modules.
