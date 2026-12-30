# Pure-block partners of the six-simple family and a seven-simple tilting completion

Date: 2026-12-04T22:53:06+09:00
Agent: Codex (big-tilting-indecomposables, constructing agent)
Status: proved/agent for the stated results; open directions retain their stated scope. No independent audit or owner check.

Use the six-simple twisted trace algebra A with r≥3 distinct marks M_i, coefficient algebra B and underlying two-arrow Kronecker H from the 05:22 thread note. The mark X_i has coefficient R_i at H, the regular simple at its designated slope λ_i, and a marked line at s mapping onto R_i in branch i and zero in the other branches. Write Q(Z) for the pure-target A-module on an H-module Z, first extended by zero from H to B. Both inductions are exact on ordinary modules, and RHom_A(QZ,T)=RHom_H(Z,(Y_T)_h), where Y_T is the target block of T.

On either pure block the only possible indecomposable of the original large tilting kernel is the rank-one regular module of a polynomial localization. The question whether it belongs to that kernel remains open. A single new source, with an explicit finite crossing module, ensures it belongs to the kernel and splits off every representative. A second infinite-dimensional indecomposable of Prüfer type can be ensured at the same time. For r≥7 the resulting test is oversized on seven simple types.

## Complete coefficient perpendiculars

For an arbitrary-dimensional B-module N=(V,Y) write d_l=c−λ_l b on its Kronecker part and use a change of arrow coordinates if one of the slopes is infinity. Its branch maps are linear maps α_l:V→ker d_l. The finite resolution of X_i in the six-simple note shows that RHom_B(X_i,N)=0 for every i precisely when each d_l is onto and the maps V→⊕_{l≠i}ker d_l are isomorphisms. Under these conditions, compact Kronecker Serre duality for the periodic regular simple gives RHom_H(Y,R_i)=(D ker d_i)[−1] and Hom_H(Y,R_i)=0. The coefficient triangular Hom formula from N to X_i has an identity on the two copies of DV in degree zero. In degree one the remaining map D ker d_i→DV is the dual of α_i: naturality of the standard Kronecker Serre pairing identifies it by restricting an extension along R_i⊗V→Y. Thus complete left vanishing additionally says that every α_i is an isomorphism. For r≥3, a missing-one tuple includes two distinct individual isomorphisms with common domain; their combined map cannot be onto their direct sum unless V=0. Consequently all d_l are bijective and V=0. Conversely these conditions plainly give complete vanishing both ways.

The split-branch argument in the tensor note applies here with the two semilinear pencils stated to the lead. In either pure block positive two-sided compatibility with all marks forces complete coefficient orthogonality in both directions. In the complementary trace pairing a map a:X_i→N becomes σ*a ψ_i⁻¹:X_i→σ*N, with ψ_i the fixed twist isomorphism. The trace at u of its composite is the scalar on End(X_i)=k. Any nonzero a splits, impossible against the cross Ext² of another mark. The converse follows directly from the crossing fibers. All ordinary modules with bijective d_l are consequently in the right class on either pure block.

Choose coordinates so d_1 is the first arrow and normalize it to the identity. The second arrow becomes an endomorphism t and each other d_l amounts to invertibility of t−a_l for one scalar a_l. These modules are precisely Mod R where R=k[t,(t−a_l)⁻¹:2≤l≤r]. This fully faithful category is extension closed: invertibility at the specified arrows passes to the middle of a short exact sequence by the two outer isomorphisms. Hence ordinary first Ext between local modules equals Ext_R¹. The pure-block inclusions also preserve these first extensions, by the ordinary two-column formula. If such an object belongs to the original large kernel, it has zero first extensions into every local module, hence is projective over R. The ring is a PID, whose projectives are free. Its rank-one regular is the only possible pure-block indecomposable.

## Forcing the regular module by one finite extension

Optionally add one more slope μ outside the original list. Denote the list with this one additional point by Λ. Let R' be the localization inverting all points of Λ after identifying the first old slope with infinity, and denote its Kronecker module by Z. It has both vector spaces R', and arrows 1,t. For each old l choose a universal extension

    0 → K_l → V_l → Q(R_l) → 0,

with K_l a finite sum of the marks, using a k-basis in each Ext¹_A(Q(R_l),M_i). These groups are Ext¹_H(R_l,R_i), and higher Ext from Q(R_l) to M_i is zero. Self-orthogonality of the marks and the selected bases give Ext_A^{>0}(V_l,M_i)=0 for all i,l. Write U for the finite direct sum of all V_l, the pure-target Kronecker sink projective Q(P₀), and Q(R_μ) if μ is included. The last summand accepts the original marks since its slope differs. Therefore Ext_A^{>0}(U,M_i)=0 for all i. Let B' inside Mod A be the positive common right perpendicular of U and the original marks; the list used to describe B' need not itself be self-orthogonal.

The object QZ is in B'. It is completely coefficient-orthogonal to all marks, Hom and Ext of each R_l and (if included) R_μ into Z vanish by the invertible arrows, and the sink P₀ is Kronecker-projective. We claim QZ is also Ext¹-left-orthogonal to B'. Use an explicit filtration of Z beginning with P₀ whose successive quotients are the regular simples at the points of Λ, each used infinitely often. In the homogeneous-polynomial presentation of the preprojectives P_n, take inclusions P_n→P_{n+1} by multiplication by a linear form vanishing at the selected point in a repeating list. The quotient is its regular simple. Dehomogenizing at the point at infinity, the union consists of rational functions with denominators supported on the other selected points; infinite repetition of the infinity form permits arbitrarily large polynomial degrees. This identifies both limit vertex spaces with R' and the two arrows with 1,t.

Lift this filtration after applying Q, replacing each Q(R_l) by V_l and leaving Q(P₀) and Q(R_μ) unchanged. At stage n construct a finite epimorphism E_n→Q(P_n) with kernel K'_n a finite sum of old marks and E_n filtered by the indicated finite summands of U. At n=0 take the identity. Pull back the next extension along V_l→Q(R_l); its class in Ext¹_A(V_l,Q(P_n)) lifts to Ext¹_A(V_l,E_n) since Ext²_A(V_l,K'_n)=0. This gives a commuting epimorphism E_{n+1}→Q(P_{n+1}) and an inclusion E_n→E_{n+1}. Its kernel is an extension of K_l by K'_n, split by self-orthogonality. For the extra slope the same argument uses Q(R_μ) and zero new kernel. At the union one has

    0 → K' → E → QZ → 0,

where K' is a sum of old marks and E is filtered by summands of U. The sequence splits. Indeed Ext¹_A(QZ,K')=Ext¹_H(Z,⊕_i R_i^{(I_i)})=0. Each P_n has zero first Ext into those targets. On their Hom groups the transition maps in the inverse system are multiplication by the chosen linear form evaluated at each slope. Because there are finitely many old slopes and every one is selected infinitely often, from every stage some entire transition composite is zero. The inverse system therefore has vanishing first derived limit, and the telescope sequence gives the asserted Ext. This puts QZ in the left class as a direct summand of a filtered object. If μ is included, the usual Prüfer module I_μ at that slope is likewise in the kernel: QI_μ is filtered by Q(R_μ), the old slopes are fully orthogonal, and Ext¹_H(R_μ,I_μ)=0 because its μ-difference operator is onto.

Form A'=A[U], with new injective simple S and coinduction j. The ordinary finite test W'=S⊕⊕_i jM_i is self-orthogonal. The positive class of W' consists of the coinduced B'-objects and arbitrary redundant copies of S, by the one-point adjunction. It follows using the same adjunction (Ext into the injective copies of S vanishes) that jQZ and, when included, jQI_μ are in the new big tilting kernel. A' has seven simple types, r+1 marked summands, and global dimension at most five. It is connected since U is nonzero and the original A is connected.

Finally jQZ splits off every tilting representative T, although its endomorphism ring R' is a nonlocal PID. From a splitting into T^(I), the identity of jQZ acts as a locally finite sum of endomorphisms g_i f_i through T. Evaluating on 1 in its underlying R' vertex makes a finite partial sum equal to the identity as an endomorphism. For these finitely many indices the matrix (g_i f_j) over R' has entries generating the unit ideal (its diagonal sums to one). By Smith normal form one can multiply by a row and a column over R' to obtain the scalar 1. Composing the corresponding linear combinations of the f_j's and g_i's through the single module T exhibits the required splitting. The Prüfer object splits off every T by its local endomorphism ring: in a pointwise finite sum giving its identity, if all summands were nonunits then a finite sum which fixes a chosen nonzero vector would be in the radical, contrary to invertibility of one minus that sum. The regular and Prüfer summands are nonisomorphic, for instance because their endomorphism rings are nonlocal and local respectively.

## Numerical constraints for two ordinary mixed blocks

For a finite B-module Z denote by m_Z its dimension at s, by p_Z the dimension at u minus the dimension at v, by c_i(Z) the cokernel dimension of the i-th Kronecker difference, by h_i(Z) the dimension of Hom(X_i,Z), and by s_i(Z) the multiplicity of X_i as a B-direct summand. Write a_i(Z)=h_i(Z)−s_i(Z) and b_i(Z)=c_i(Z)−s_i(Z). The latter equality uses Hom_B(Z,X_i)=Hom_H(Z_h,R_i), since the map at s is uniquely determined by the i-th branch and every other regular simple maps trivially to R_i. It follows that a_i and b_i are exactly the dimensions of the nonsplit composition radicals from and to X_i.

If N=(X,Y;f,g) has two finite ordinary blocks and is positively orthogonal to every M_i in both directions, put Δp=p_X−p_Y and Δm=m_X−m_Y. Then

    c_i(X)=c_i(Y),        dim ker α_i(X)=dim ker α_i(Y),
    a_i(X)=Δm−Δp,        a_i(Y)+b_i(X)=(r−2)Δp,
    Δm≥Δp≥0.

Here α_i(Z):Z_s→ker(d_i on Z_h) is its i-th marking map. Define two maps of derived coefficient Hom complexes by

    d_i(a)=g·σ*(a)·ψ_i⁻¹−f a,      RHom(X_i,X)→RHom(X_i,Y),
    e_i(b)=ψ_i·σ*(b f)−b g,         RHom(Y,X_i)→RHom(σ*X,X_i).

Canceling the identity first branch gives triangles with fib(d_i) in the forward branch and fib(e_i) in the reverse branch, exactly as in the mixed-pencil computation in the other note. Since both blocks are ordinary and the tests have zero positive extensions, d_i and e_i are surjections in degree one and isomorphisms in degree two. In degree one of the fibers one has natural isomorphisms to D Hom(Y,X_i) and D Hom(X_i,X), respectively. On coker d_i⁰ and coker e_i⁰ the corresponding maps are the u-trace of composition along the complementary second branch. This trace is the scalar composition on End X_i, with the harmless transport by ψ_i in the twisted case. Its rank for all possible coefficient maps is exactly the multiplicity of X_i in Y or X, respectively, by finite Krull–Schmidt decomposition. Since each cokernel injects into the relevant fiber group, this gives im d_i⁰=rad Hom(X_i,Y), im e_i⁰=rad Hom(σ*X,X_i), and

    dim ker d_i¹=b_i(Y),       dim ker e_i¹=a_i(X).

The finite coefficient resolutions give

    dim Ext²(X_i,Z)=Σ_{l≠i}c_l(Z),       dim Ext²(Z,X_i)=m_Z−rank α_i,
    dim Ext¹(X_i,Z)=Σ_{l≠i}(c_l(Z)+p_Z)−m_Z+h_i(Z),
    dim Ext¹(Z,X_i)=c_i(Z)+p_Z−rank α_i.

For the reverse formulas one cancels the marked constant in degree zero in the triangular presentation, and uses the periodic regular duality as above in degree one. Applying the degree-two isomorphisms for every i gives the stated c_i and kernel equalities (all missing-one sums determine their coordinates for r≥2). The differences of the degree-one formulas now give precisely the two radical identities displayed above. In particular if Ext¹(X_i,X)=0 for all i, then b_i(Y)=0, and every nonzero coefficient map Y→X_i splits. Removing all X_i summands from Y leaves its old Kronecker part with no maps to any R_i, hence with no preprojective or listed-tube summand. None of the general numerical constraints requires N to be rigid itself.
