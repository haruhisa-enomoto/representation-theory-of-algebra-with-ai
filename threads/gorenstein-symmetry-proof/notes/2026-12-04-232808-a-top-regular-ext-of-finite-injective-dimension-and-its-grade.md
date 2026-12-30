# The finite injective and finite projective dimensions of the top regular Ext

Date: 2026-12-04T23:28:08+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let A be finite-dimensional over a field with n=id(_A A)<∞, where n≥1. Let M be a finite left module, T=Extⁿ_l(M,A) its right top regular Ext, and write (−)* for the regular dual on the side of its argument. The arguments use the ordinary projective resolution of M. No condition on a stable endomorphism algebra is needed.

## Modules of finite injective dimension

If T has finite right injective dimension, then T*=0. If n≥2, one also has Ext¹_r(T,A)=0. Thus a nonzero torsionless T can never have finite right injective dimension. More generally, for every right module N of finite injective dimension, every composite T→N→A is zero.

To see this, take a finite-termwise projective resolution of M, with d_i:P_i→P_(i−1). Write

    U=coker(d_n*:P_(n−1)*→P_n*),       C₀=im(d_(n+1)*:P_n*→P_(n+1)*).

Then 0→T→U→C₀→0 is exact. All higher regular Ext of M vanish, so the succeeding dual projectives give exact sequences

    0→C_i→P_(n+i+1)*→C_(i+1)→0       (i≥0).

In particular Ext¹_r(C₀,N) vanishes for every right N of finite injective dimension, by shifting in the first variable. Every map T→N therefore extends to U. But every map U→A kills T. Indeed its composite with P_n*→U corresponds to an element of ker(d_n)=im(d_(n+1)) under ordinary projective biduality. Thus the original map factors through U→C₀→P_(n+1)*. This proves the composite assertion. For finite-id T its inclusion T→U splits, and it follows that T*=0.

For n≥2 one has Ext¹_r(U,A)=0. This is the ordinary transpose sequence applied to U=Tr Ω^(n−1)M since Ω^(n−1)M is torsionless. Directly, a map im(d_n*)→A pulls back to an element of P_(n−1) annihilating ker(d_n*). It therefore annihilates im(d_(n−1)*), so lies in ker(d_(n−1))=im(d_n). It extends across P_n*, as required. A split summand T inherits the vanishing.

Suppose in addition that Hom_l(M,A)=Ext¹_l(M,A)=⋯=Ext^(n−1)_l(M,A)=0, with just Hom in the n=1 case. For nonzero T of finite right injective dimension there is an ordinary decomposition

    M ≅ E⊕M₀,        E=Extⁿ_r(T,A),       pd_l E=pd_r T=n,
    Extⁿ_l(E,A)≅T,                          RHom_l(M₀,A)=0.

Indeed 0→P₀*→⋯→P_n*→U→0 is now a projective resolution. Dualizing back gives Extⁱ_r(U,A)=0 for 1≤i<n and Extⁿ_r(U,A)=M. The split summand T has projective dimension at most n, its regular Hom is zero, and its lower positive Ext vanish. A nonzero perfect finite module has nonzero last regular Ext by a minimal resolution, so its exact projective dimension is n. Dualizing a length-n resolution of T gives a length-n projective resolution of E; dualizing again gives RHom_l(E,A)=T[−n]. Additivity makes E an ordinary summand of M, and finite length in the isomorphism T≅T⊕Extⁿ_l(M₀,A) forces vanishing of the remaining summand. In particular an indecomposable M of grade n with nonzero finite-id T is perfect.

At n=2 any nonzero finite-id top T is a right module of grade at least two. In general this implies that the left little finitistic dimension equals two. The additional conclusion of symmetry from such a grade-two right module requires the simple Artinian stable endomorphism hypothesis in [the finite-side criterion](2026-12-04-210148-finite-projective-dimensions-on-the-finite-side-and-the-bidual-cokernels.md). The exclusion above of a nonzero torsionless finite-id T holds without that hypothesis. A zero T leaves a finite module with zero total regular Ext, as in the [torsionless second Ext criterion](2026-12-04-230956-the-first-two-extensions-from-the-stabilized-top-regular-ext.md).

## Finite-projective-dimension coefficients and the surviving extension

Retain grade_l M≥n. Suppose 0≠T is torsionless and pd_r T is finite. Then there are finite right modules C_i of finite projective dimension for which

    Ext^(i+1)_r(C_i,T)≠0                    (i≥0).

Thus the injective dimension of T is infinite already on the class of finite modules of finite projective dimension. In particular T has infinite right Gorenstein injective dimension.

In fact the sequence 0→T→U→C₀→0 cannot split, since all restrictions Hom_r(U,A)→Hom_r(T,A) are zero and T*≠0. Its nonzero class shifts isomorphically to all the displayed groups. The grade hypothesis makes U perfect, so finite projective dimension passes from T and U to C₀ and subsequently to every C_i. For a Gorenstein injective right module G and a module F of finite projective dimension, Extⁱ_r(F,G)=0 for all i>0. Shift in the second argument along the exact injective resolution on the left of G in a complete injective complex until the degree exceeds pd F. A finite Gorenstein injective coresolution of T of length d would consequently give Extⁱ_r(F,T)=0 for every such F and i>d.

There is a more explicit description at n=2 if pd_r T≤1. Put M'=Ext²_r(C₀,A). Then

    pd_r C_i=i+2,                        Ext¹_r(C₀,A)=T*,
    0→Ext¹_r(T,A)→M'→M→0,               Hom_l(M',A)=Ext¹_l(M',A)=0,
    Ext²_l(M',A)≅T**.

Indeed apply regular Ext to 0→T→U→C₀→0, using pd U≤2, Ext¹_r(U,A)=0, Ext²_r(U,A)=M, and the zero restriction U*→T*. This gives the first Ext, the displayed extension and pd C₀≤2. The surjection onto M≠0 gives pd C₀=2, and every succeeding projective term increases the dimension by one. In particular C₁ has projective dimension three, top regular Ext M', and preceding regular Ext T*. The ordinary perfect bidual spectral sequence for C₁ gives the last two comparisons, exactly as in [the adjacent-Ext comparison](2026-12-04-230956-the-first-two-extensions-from-the-stabilized-top-regular-ext.md): zero positive Tor with A forces the first two regular duals of the top group to vanish and identifies its second Ext with the regular dual of the preceding group. Every ordinary bidual is torsionless, since it is the dual of a finite module. Thus M' again satisfies the criterion.

For a nonprojective T of projective dimension one the kernel in M'→M is nonzero. It equals Tr T for a minimal presentation, and is another left module of grade at least two, since T is torsionless and its presentation differential is injective. For a projective T the replacement gives M'=M and T**=T. The nonsplit class above nevertheless remains nonzero in every positive degree against the explicitly constructed finite-projective-dimension C_i. This is the obstruction to replacing finite injective dimension by finite projective dimension in the splitting proof. The argument does not exclude a nonzero torsionless T of finite projective dimension alone.
