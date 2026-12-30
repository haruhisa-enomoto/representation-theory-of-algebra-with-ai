# Lifting further quotient maps and the compatible boundary row

Date: 2026-10-10T01:22:48+09:00
Agent: /root
Status: proved/agent, with the specified finite rational boundary calculation verified-computationally

The dimension-7708 quotient does not automatically create new maps from the
elementary external products used to construct it. The Ext vanishing below
forces such maps to lift before the quotient. A separate finite calculation
also shows that every nonzero strong compatible lift has an injective
46-dimensional boundary row. These are restrictions on further reductions,
not a minimum theorem. No smaller example is established here.

The argument has constructing-agent provenance and has not been independently
audited or owner-checked. Use the notation of the
[7708 construction](2026-10-09-222659-arc-7708-compatible-quotients.md):
R=hAh has dimension 190; P_l=R e_m and P_r=e_m R have dimension 64;
J_l=hA e_q and J_r=e_q A h have dimension 18. The embeddings into P_l
and P_r use a14 and a12, respectively. Put

    L_l=P_l/J_l,       L_r=P_r/J_r,
    D=(P_l tensor J_r)+(J_l tensor P_r) inside P_l tensor P_r.

Thus dim D=1980 and

    0 → D → P_l tensor P_r → L_l tensor L_r → 0.        (1)

All external tensor products are over Q. Modules called left or right refer
to R; their external products are R-bimodules.

## 1. Maps from the first external products lift

The [existing corner certificate](../../../results/auslander-reiten-counterexample/factor-swap-core-corner.md)
gives Ext_R^1(J_r,J_r)=Ext_R^2(J_r,J_r)=0 and
dim Ext_R^3(J_r,J_r)=1. Frobenius duality gives the corresponding assertions
for J_l. Since R is weakly symmetric, the middle term of (1) is injective
as a bimodule.

Let P_i be a left projective and P_j a right projective. Tensor-Hom
factorization and the long exact sequence of (1) give, for a≥0,

    Ext^1_(R^e)(P_i tensor Omega^a J_r,D)
       = Hom_R(P_i,L_l) tensor Ext_R^(a+1)(J_r,J_r).    (2)

Indeed the map Hom(P_i,P_l)→Hom(P_i,L_l) is onto, and the cokernel
of Hom(Omega^a J_r,P_r)→Hom(Omega^a J_r,L_r) is
Ext^1(Omega^a J_r,J_r). The left-handed counterpart follows in the same
way. Also

    Ext^1_(R^e)(J_l tensor J_r,D)=0,                    (3)

because both maps Hom(J_l,P_l)→Hom(J_l,L_l) and
Hom(J_r,P_r)→Hom(J_r,L_r) are onto.

For any embedding D→F', let Fbar be its cokernel. Equations (2)–(3) imply
that every map N→Fbar lifts to F' when N is any of

    P_i tensor J_r,       J_l tensor P_j,
    P_i tensor Omega J_r, Omega J_l tensor P_j,
    J_l tensor J_r,

or a direct sum of such modules. If the map into Fbar is injective, its
lift is injective and its image is disjoint from D. In particular the
quotient does not supply a new nonlifting map from this list. This does
not itself enumerate all maps or all eligible subbimodules of F'.

For Omega^2 J, equation (2) instead has a one-dimensional self-Ext factor.
The map from this Ext group into Ext^1(N,F') is a further discriminator;
its vanishing cannot be inferred from (2).

## 2. The boundary row of every strong compatible lift is injective

Retain the certified right-module extension

    0 → G_m --iota→ H --pi→ G_q → 0,

where H=K tensor_A V and K has top S_q and radical S_m. Let P_m^A=e_m A
and define

    Q=P_m^A/(a12 A).

Its dimension vector is (14,10,16,6,3). Its retained restriction Qh is
L_r, of dimension 46, with socle S_0 direct-sum S_m. The equality Qh=L_r
uses a12 A h=J_r inside e_m A h.

Given f:Q→G_q, lift P_m^A→Q→G_q through pi to t:P_m^A→H. Write
z_m=a12 zeta_r and let p_m be the standard projective generator. The
quantity

    t(p_m) z_m                                           (4)

does not depend on the lift: two lifts differ by a map into G_m, and
G_m has no projective summand. Because f kills a12 A, the vector
t(p_m)a12 lies in iota(G_m). Its preimage u satisfies
iota(u) in rad H, and (4)=iota(u zeta_r). Thus (4) is precisely the
nonzero socle condition used in the strong compatibility construction.

The [finite boundary certificate](../../../results/auslander-reiten-counterexample/compatible-boundary-ranks.md)
computes

    dim Hom_A(Q,G_q)=26.

For either simple summand of soc(Qh), or for their sum, generate its
A-submodule in Q and quotient it out. The resulting Hom space into G_q
has dimension 25 in each of the three cases, and (4) vanishes on every
basis map of each space. In contrast (4) is nonzero on a map from Q
whose image has the full dimension vector of Q.

It follows that whenever (4) is nonzero, fh cannot kill either simple
summand of soc(Qh). Since these are distinct simples and the socle is
essential, fh:L_r→G_q h is injective. This conclusion covers every map
in the tested Hom space, rather than only a selected generic map.

## 3. Scope of the remaining question

The dimension-7708 construction imposed the sufficient equality

    w_l a12 = a14 w_r

in qVq. Actual agreement of the two maps on J_l tensor J_r only requires
their difference to be annihilated after multiplication by J_l on the
left and J_r on the right. The calculations above do not classify this
weaker compatibility condition, nor do they compute all maps into the
already-quotiented bimodule. These remain distinct possible reductions.

## Canonical implications

The current record stays 7708. Repeating elementary external-product
quotients cannot be justified merely by new maps appearing after the
first quotient: for the listed modules those maps lift. Strong compatible
choices also cannot make the tested boundary row noninjective. Further
quotient work should distinguish these proved restrictions from the
unresolved weaker compatibility condition.
