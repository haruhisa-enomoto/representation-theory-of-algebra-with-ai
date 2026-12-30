# A two-arrow boundary for additive Weyl reflection

Date: 2026-12-02T16:31:18+09:00
Agent: point_sets
Status: proved/agent. Independent audit deferred.

This changes the horizontal one-arrow algebra in [the framed Weyl reflection](2026-12-02-163118-additive-framed-weyl-reflection.md) to the genuine two-arrow Kronecker algebra. On the affine chart the implicit frame is the cokernel of a split injection. The first root has no predecessor anywhere in the bounded derived category. The verified depth-two window has nonzero higher Ext across distinct roots and has two infinite regular dimensions.

Over k[u,z], with deg u=deg z=1 and char k=0, take arrows a,g:L→V in degree zero and b,h:V→L in degree one. Put

    X=gb,    D=ah,   H=u+gh,    p=u−ab.

Impose ba=u, Dg=Ha and (H−z)p=0. Then DX+zp=uH=XD+u²: indeed DX=Hab, and XD=ug h. Thus [D,X]=u²−zp. The finite window B_e takes the homogeneous pieces with source/target layer difference 0,…,e, with endpoint arrows only where their grade stays inside the interval. Its horizontal algebra is hereditary Kronecker and it has finite global dimension.

## The actual ordinary bimodule

At each layer let W=coker((a,g)ᵗ:L→V²), with quotient π. Put V′=W and L′=V. The maps, with each positive symbol going from j to j+1, are

    a′=πι₂,       g′=−πι₁,       b′π=(−X,u),       h′π=(−H,D),
    u′=u,          z′=z+u.

The rows annihilate the column because Xa=ug and Dg=Ha. They respect all relations without choosing splittings. In fact b′a′=u. On representatives one has

    X′π=π ((X,−u),(0,0)),          D′π=π ((0,0),(−H,D)),
    H′π=π ((u+H,−D),(0,u)),        p′π=π ((u,0),(X,0)).

For H′a′=D′g′ the difference is π(−D,u−H)ᵗ=−π(a,g)ᵗh. For the third equation the first column of (H′−z′)p′ on representatives is (uH−uz−DX,−zX)ᵗ=−z(a,g)ᵗb and the other column is zero. These identities give a right exact functor represented by its ordinary value on the regular B_e-module, with right action induced by endomorphisms of that module. All entries have the required degree; no composite crosses the terminal layer.

Before imposing the last quadratic relation, use the reductions ba→u and gha→ahg−ua. They have no overlapping leading words, with g>a and a length-lex ordering. The PBW basis over k[u,z] therefore consists of words avoiding ba,gha, and prefixing a is injective. In degree two the last ideal contributes only q=(H−z)p and qg: qa=0, and no horizontal arrow can multiply q on the left. In the PBW basis

    q=u(u−z)+u gh+z ab−a h g b.

The elements q and qg have different sources and each has a nonzero term not beginning in a. Accordingly no nonzero a-prefix word combination in its source space can belong to this new ideal. Prefixing a is still monic on all degree pieces ≤2. For e=2 this proves that the right row at L′_j is projective and the row at V′_j has the exact presentation e_(L,j)B_e→(e_(V,j)B_e)^2→W_j→0. It also holds on the first two layers of any larger interval. In particular for e=2 the derived output is V′=cone((a,g)ᵗ), L′=V, including the interval endpoints.

## Rank, positivity and derived non-surjectivity

At u=1 the relation ba=1 implies dim V≥dim L. Taking the trace of [D,X]=1−z p gives dim V=c(dim V−dim L) at a scalar character c. Every nonzero generalized character is therefore rational and ≥1 after scalar extension and filtration (including exclusion of character zero). Start X₁ at V=k, L=0, z=u, and put X_(n+1)=F X_n. On the affine chart b remains a splitting, so the derived reflection in depth two is ordinary at every step, with dims (n,n−1) and weight z/u=n. The horizontal Kronecker module is the usual repeated reflection of the first V-simple and is absolutely indecomposable with scalar end ring. For instance this follows by the inverse kernel reflection on the monic-column/surjective-row strata; the initial V-simple is a brick and the natural kernel-cokernel inverse preserves its endomorphism ring along the sequence. The global endomorphism likewise has scalar components, equal across layers by u=id.

On the depth-two window there is no Y in the bounded derived category with LF(Y)=X₁[t]. The L′=V coordinates force all old V_j acyclic, so the natural cone description identifies each output V′ cohomology with the cohomology of L_j shifted by one. On these groups u=ba acts by zero since it factors through the old acyclic V, contradicting the identity u on X₁ between adjacent layers. The first two layers alone give the same missing predecessor for any longer interval: resolutions restrict to the initial layers as projective resolutions, and the first two right rows still have the exact column presentation. There is also no affine preimage at any previous central support.

## The self-Euler obstruction on the verified window

Counting the PBW words through degree two gives the following Cartan blocks, with row target/column source in order V,L:

    G₀=(1 2;0 1),     G₁=(6 9;2 5),     G₂=(20 26;10 16).

For specificity, with k positive letters b or h, the alternating words have length ≤2k+1; use those avoiding ba and gha, multiplying the count by j−k+1 for the two central variables. In grade two subtract one from the V,V and V,L entries for q and qg. For the interval Cartan C put E=C^(−t). The restriction of E to the two-dimensional constant-layer plane is (0 −2;1 1) in depth one and (1 0;−1 0) in depth two. Thus at depth two χ(X_n,X_p)=p. In either depth the self-Euler number changes at every successor: it is −(n−1) in depth one and n in depth two. The root plane lies in the stable numerical image of any coefficient sending every root to its successor. The stable-image Euler condition from [the stable-image Euler calculation](2026-12-02-154810-the-serre-translates-of-the-root-plane-detect-all-euler-isometries.md) therefore excludes finiteness of either regular side of the ordinary square-zero extension for *every* such transfer on these windows, including singular numerical transfers.

When n≠p in depth two, ordinary Hom and first Ext vanish. In fact the class of modules with u invertible between all layers is closed under extensions. On three layers all generators of degree one agree after identifying by u, since their central commutation equations have degree two. All remaining homogeneous relations have degree at most two, so the resulting extension is an affine module and splits across distinct generalized central supports. The nonzero Euler number p consequently forces some higher ordinary Ext between each such ordered pair. This is an explicit boundary cost of the two-horizontal-arrow presentation at depth two. All-degree separation was proved instead for the one-horizontal-arrow coefficient in depth at least three; no such conclusion at deeper two-arrow windows follows from the present calculation.
