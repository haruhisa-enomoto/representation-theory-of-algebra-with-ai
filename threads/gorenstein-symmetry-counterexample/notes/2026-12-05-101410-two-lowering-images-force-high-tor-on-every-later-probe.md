# Two lowering images force high Tor on every later probe

Date: 2026-12-05T10:14:10+09:00
Agent: Codex subagent regular_core and Codex
Status: proved/agent

Use the lowering modules over the 336-dimensional characteristic-zero algebra R with the same conventions as in the [extension-class argument](2026-12-05-101410-extension-classes-between-lowering-modules-and-exact-images-of-cosyzygies.md). Write h(z)=1+z+z³+z⁴. For all j≥a let P_{j,a}(z)=(z+z²)^(j−a)h(z), the Ext dimension polynomial from N_j to N_a. See [the formula for the ordinary coefficient DN_a](2026-12-02-062754-first-and-last-tor-for-lowering-modules-and-jordan-extensions.md). The group at the final degree 2(j−a)+4 has dimension one and the group immediately before it has dimension j−a+1.

Let G be any k-linear exact functor from a finite module category of A to that of R. Suppose two cosyzygies C_u and C_v of any injective coresolution over A, with u<v, have entire images G C_u≅N_a and G C_v≅N_b, where a<b. Write d=v−u, Δ=b−a, and I_i for the intervening injectives. Define

    t_j = max {q : Ext_R^q(N_j,G I_i)≠0 for some u≤i<v},

with value −∞ for an empty set. For every j≥b one has

    t_j ≥ max(2(j−b)+4, 2(j−a)+4−d)       if d≠2Δ,
    t_j ≥ 2(j−b)+3                           if d=2Δ.

Indeed after applying G the individual sequences 0→G C_i→G I_i→G C_{i+1}→0 are exact over R. Hence if p>t_j and p>0, composing their connecting morphisms gives an isomorphism from Ext_R^p(N_j,N_b) to Ext_R^{p+d}(N_j,N_a). If d≠2Δ, one of these groups is one-dimensional and its counterpart is zero at the claimed top value of p. If d=2Δ, both top degrees match but at p=2(j−b)+3 the two groups have distinct dimensions j−b+1 and j−a+1. The same conclusions hold for an exact sequence with arbitrary middle modules in place of the G I_i.

In particular when G(X)=Xe for right A-modules at an idempotent with eAe≅R (using the right lowering convention), D((DA)e)=eA. Since the I_i are in add(DA), the largest nonvanishing Tor degree of N_j⊗ᴸ_R eA is at least the displayed bound for every j≥b. The absolute largest possible degree is pd_R(N_j)=2j+4. Thus any two such positions are impossible when eA has finite left R-projective dimension. The same conclusion holds when the Tor degrees with eA are merely bounded along an unbounded subsequence of the probes. The estimate only uses the injectives between the two given endpoints. Neither a section on ordinary modules nor finiteness of any A-regular dimension is needed.

## The size of the groups near the endpoint

There are also necessary rank bounds in these late degrees. Put K(z)=(z+z²)^Δ−z^d and let k be its degree and c its nonzero leading coefficient. The leading coefficient is 1 or −1 when d≠2Δ and Δ when d=2Δ. Define p_j=2(j−b)+4+k−d, the displayed bound above. For a fixed l≥0 set p=p_j−l. For large j,

    sum over u≤i<v of [dim Ext_R^(p+v−i−1)(N_j,G I_i)
                      + dim Ext_R^(p+v−i)(N_j,G I_i)]
          ≥ |c| j^l/l! + O_l(j^(l−1)).

For l=0 the exact lower bound is |c|. To see this, set q=p+d. The difference dim Ext_R^q(N_j,N_a)−dim Ext_R^p(N_j,N_b) is the coefficient of z^q in

    (z+z²)^(j−b) h(z) K(z).

This degree lies l steps below the top of this polynomial. The contribution from the top of hK gives c·binom(j−b,l) and all other contributions have polynomial degree at most l−1. The kernel and cokernel of each individual connecting map in degree r are bounded by the degrees r and r+1 of Ext into G I_i. The triangle inequality along the d successive connecting maps bounds the absolute difference of the final and initial dimensions by the indicated sum. When G is idempotent restriction, the same bound with a fixed multiplicative constant holds for the sum of the corresponding dimensions of Tor^R(N_j,eA), by choosing a common finite number of copies of DA containing each I_i as a summand. This reasoning uses only vector-space dimensions over the given characteristic-zero field.

## Projective dimensions of the complementary simples

There is a separate restriction if a one-sided failure over A realizes the whole sequence with C_(u_m)e≅N_m. Choose the orientation in which the right injectives have finite projective dimension and the right regular coresolution is infinite. Some right simple S with Se=0 must have infinite A-projective dimension. Indeed, if all such simples have projective dimension at most q, the [corner presentation argument](../../gorenstein-symmetry-proof/notes/2026-12-05-100638-lifting-fixed-syzygy-presentations-from-a-corner-with-perfect-complementary-simples.md) gives pd_A X≤q+1+pd_R(Xe) whenever Xe is perfect. Set n=pd_R(Xe) in its stable syzygy formula, whose right member is then projective. Hence pd_A C_(u_m)≤q+5+2m. But pd_A C_(u_m)≥u_m and the [terminal Betti calculation](2026-12-05-093300-terminal-betti-numbers-of-regular-cosyzygies-and-the-finitistic-dimension-witnesses.md) gives u_m≥3m−O(1). This is impossible for large m. Such a simple S also has infinite right injective dimension, since all right injectives have finite projective dimension. Thus S and its left dual have both projective and injective dimension infinite. This last argument is due to the lead agent.
