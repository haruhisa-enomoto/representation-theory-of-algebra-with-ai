# The two endpoint modules at a maximal stage

Date: 2026-12-20T05:29:42+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument at the 2026-12-19 Démonet campaign. Use the
notation and inputs of [the slope cutoffs](2026-12-20-050612-two-sided-slope-cutoffs-in-the-simple-target.md) and
[quantitative transfer](2026-12-20-052134-quantitative-transfer-on-a-neighborhood-defined-by-all-labels.md). This is a global restriction. It does not
identify the full algebra of operators of a B-interval with its image.

Let g,h be integral weights sufficiently near θ in direction with
g/s<θ<h/t' coordinatewise for positive scalars s,t'. Use the maximal
stage A=A(g,h) for the following two conditions on A/B:

* all nonzero left quotients have positive g-weight,
* all nonzero right quotients have positive −h-weight.

The sum construction in [the slope cutoffs](2026-12-20-050612-two-sided-slope-cutoffs-in-the-simple-target.md) applies since each
condition implies a positive lower bound on the corresponding slope.
One may replace h by θ in the second condition and use A=A(g,θ) for
the assertions involving g alone. The strict lower slope on the left
already gives finiteness.

Write P_g and P_h for the two-term presiltings over B, and M_g,N_g,
M_h,N_h and the superscript A for the modules and complexes of
[quantitative transfer](2026-12-20-052134-quantitative-transfer-on-a-neighborhood-defined-by-all-labels.md). As g/s<θ<h/t', we have M_g∈t and N_h∈f
by the signs on quotients and submodules. Both induced complexes
are presilting by the same argument as there, since A/B has positive
weights on all nonzero quotients at both left tests.

## Endpoint identities

For A=A(g,h) we have

    Hom_B(M_g,M_h^A)=0,           Hom_B(N_g^A,N_h)=0.              (1)

In particular both M_h^A and N_g^A lie in M_g^⊥∩{}^⊥N_h in mod B,
using M_h^A a quotient of M_h and N_g^A a submodule of N_g.
Moreover in the homotopy category of finite projectives over A,

    Hom(P_g^A,P_h^A)=0,
    E_A(g,h) = dim Hom(P_g^A,P_h^A[1]) = −gᵀ C_A h.              (2)

For A=A(g,θ), the corresponding assertion is N_g^A∈t.

Indeed V=Hom_B(M_g,F/A) is a finite right B-module. Use
Hom_B(M_g,F)=0 and the inclusion V⊆Ext¹_B(M_g,A). There is no nonzero
right map D N_h→V. Otherwise the image of the corresponding bimodule map

    M_g ⊗ₖ D N_h → F/A

would give a nonzero subbimodule satisfying both quotient conditions.
Its preimage modulo B would also satisfy them by extension closure,
contrary to maximality. For A(g,θ) the same holds with D U in place of
D N_h for every U∈f.

Now there is an exact sequence

    Hom_B(F,N_g) → Hom_B(A,N_g) → D V → 0.

To check this, let L_g(X) be the cokernel of the map on ordinary Hom
spaces obtained by applying Hom(−,X) to the projective differential of
P_g. The cohomology sequence for A→F→F/A gives
0→V→L_g(A)→L_g(F), and D L_g(X)=Hom_B(X,N_g) naturally even for
infinite X, by the two finite projectives. The middle term in the
displayed sequence is N_g^A, embedded into N_g by evaluation at 1.
The image on the left belongs to t since it is the sum of images of
B-maps F→N_g, by precomposing with right multiplications. Every such
image has no nonzero quotient in f by the core property of F. Thus
Hom_B(N_g^A,N_h)=0, and in the one-sided case N_g^A∈t. Passing to
the opposite side gives Hom_B(M_g,M_h^A)=0.

The differential of P_h^A is injective since D(A_B)∈t, hence has
positive h-weight on every nonzero quotient. Its cokernel is M_h^A.
By adjunction, Hom(P_g^A,P_h^A)=Hom_B(M_g,M_h^A), which vanishes.
There is no negative shifted Hom into a two-term resolution. The Euler
pairing gives (2).

## A consequence for slope gaps if the limiting weight is positive

Use the common limiting weight b of the two regular modules. Suppose
b>0. For every r→0 through positive values there are finite
θ-semistable B-modules of positive slope (1+o(1))r. One can take
θ-stable ones for the slope comparison. This implies the ratios of
successive positive wall slopes cannot stay bounded away from 1
where these slopes form a discrete tail. The opposite assertion holds
for the negative slopes. The stable factors here are for the ordinary
slope θ/d; they need not be labels at the strict cut.

Take integral g and s>0 with g/s=θ−r1+o(r) coordinatewise and put
A=A(g,θ). It contains A(2r) for small r. Every left quotient in its
definition has original slope >r/2, so r d(A)→0 by the fixed-stage
difference argument of [the slope cutoffs](2026-12-20-050612-two-sided-slope-cutoffs-in-the-simple-target.md). Also
q(A)=θᵀ C_A θ=o(r). Indeed for later A' the difference Y=A'/A
has no nonzero subbimodule with all left quotient slopes >2r and
all right quotient slopes >0. Use the same alternating-radical
argument with left shift 2r and right shift 0. It gives
q(A)−q(A')≤2r w_R(Y). Let A' exhaust F and use convergence of the
regular weights.

By M_g∈t and A∈f we have the vector identity
[N_g^A]=−C_Aᵀ g with the indicated B-coordinates. In fact pairing
with each primitive idempotent uses Hom_B(M_g,Ae_i)=0 and
Hom_B(Ae_i,N_g) from (5) of [quantitative transfer](2026-12-20-052134-quantitative-transfer-on-a-neighborhood-defined-by-all-labels.md). Consequently

    d(N_g^A)/s → b,              θ[N_g^A]/s = r b+o(r).

For the second equality expand −(g/s)ᵀ C_A θ using q(A)=o(r) and
C_A θ bounded and converging. The module N_g^A belongs to t and
has every submodule slope ≤r+o(r) by N_g^A⊂N_g. Hence its largest
slope is asymptotic to r. Choose a submodule of that slope of smallest
positive dimension to obtain a stable module. More generally the
fraction of its dimension in Harder–Narasimhan factors of slope
below (1−ε)r tends to zero for every ε>0 by the same two estimates.
