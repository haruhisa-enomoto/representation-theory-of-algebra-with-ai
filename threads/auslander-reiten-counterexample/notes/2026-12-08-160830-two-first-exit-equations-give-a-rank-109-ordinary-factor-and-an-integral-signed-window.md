# Strict subdivision by two ordinary first exits of a delay line

Date: 2026-12-08T16:08:30+09:00
Agent: OpenAI Codex, elementary_successor.
Status: proved/agent, without independent or owner review.


The group-law picture on colligations in [the arithmetic character calculation](2026-12-08-160830-torus-characters-delay-lines-and-finite-distributions-in-the-field-uniform-construction.md) has a binary chart in which a first exit from the product of a forward and a backward line removes the whole transfer obstruction. Both the incoming and outgoing boundaries are measured in the units of a single ordinary time step; the arithmetic permutation occurs only as the change of coordinates between resampling and cascading. The chart has a strict successor, an ordinary predecessor, and explicit equations for its two root pivots.

## The finite dg chart

Let W=(r,b;c,d) be an invertible endomorphism of E⊕B, with inverse (r̄,b̄;c̄,d̄). On U=E⊕B₁⊕B₂ take R(e,s,t)=(re+bt,ce+dt,s) and C=W₂W₁, where W_i applies W to E⊕B_i and fixes the other state. Write p,p* for root inclusion and projection, and i_i,π_i for those of the states. Start with an invertible j=g⊕J on U, where the port unit g is 1 in the full chart and variable in the common chart. Normalize the comparison by A=R⁻¹j⁻¹Cj.

Adjoin Z:E→B, w:B→E, Q,P:B→B with two degree minus one equations

    Q−d̄Qd=Zb,               P−d̄Pd=c̄w.

Their outgoing column and row on each side are, respectively,

    V=Zr+d̄Qc,       w_e=b̄Q,
    v=r̄w+b̄Pd,       Z_e=Pc.

Define

    h=R⁻¹j⁻¹i₁V,      l=i₁Z_e+h,
    m_e=w_eπ₁,         m=m_e+vπ₁jR,
    𝓔=1−A−l p*−p m.

Adjoin one degree minus one relation matrix with differential 𝓔, and invert one root word

    K=1−mp.

It is the identity on all standard marks, where W=L^n shifts along a line, j is the register shuffle, g=1 and Z=w=Q=P=0. The K localization therefore preserves all marked Hom calculations. The two boundary identities p*R l=0 and m R⁻¹p=0 already hold on the free generators, since p*R i₁=π₁R⁻¹p=0 and j preserves the port.

## Why the four exits are a complement

On the pair of lines of lengths x (source) and y (target), the two linearized clocks solve uniquely because the shifts are nilpotent. In the first clock a column Z=e_j returns as V=e_(j−x) if j>x and otherwise as w_e=e_(x−j+1)*. In the second a row w=e_j* returns as v=e_(j−y)* if j>y and otherwise as Z_e=e_(y−j+1). To see this insert Q=Σ_(k≥0)d̄_y^k Z b_x d_x^k, and P=Σ d̄_y^k c̄_y w d_x^k. The forward and inverse impulses of the length-n line each have their sole nonzero return at time n, and its backward output b̄ selects the first basis state whereas c̄ selects the last.

Multiply the linearized normalized matrix by jR on the left, converting it to a gate variation between R of the source and C of the target. For a gate G with blocks a,b;c,d its transfer series is a+zb(1−zd)⁻¹c. At lines of lengths x,y the transfer variation of an arbitrary gate entry matrix M is (1,zb_y(1−z d_y)⁻¹) M (1,z(1−z d_x)⁻¹c_x)^t, a polynomial of degree at most x+y. The port entry gives degree zero, the output row at source state j gives degree j, and entries from source state j to the first target state give degree y+j. The root-to-state columns fill degrees 1,…,y. Together these give all monomials: for a degree h>max(x,y) take the first target state and source j=h−y. A state-only change of basis has zero transfer and is injective at the source, which is reachable. Over any field dimensions then show the kernel is exactly the state-gauge image, and, by Smith normal form or the displayed matrix-unit sections, the elimination is split integrally. For the comparison variation J the same elimination applies at lines 2x,2y. The remaining gate map differentiates H(z²)−H(z)² and so is T(z^j)=z^(2j)−z^(j+x)−z^(j+y) from P_(x+y) to P_(2x+2y). The first port gauge differentiates the change in transfer and gives z^x−z^y. At the comparison stage the extra δg gives ±(z^(2x)−z^(2y)).

Put s=x+y, m₀=min(x,y), l₀=max(x,y). The two exterior outputs have transfer degrees z^(2(y−h)+1) from a column Z_e=e_h, since R i₁=i₂, and z^(2y+2h−1) from w_e=e_h*, since jR sends the port through the entire target line. Together these are precisely the odd exponents below 2m₀ and above 2l₀. A remaining target column V=e_h, 1≤h≤y−x, is placed directly at the first cascade state by jRh=i₁V and contributes z^(2y−h+1). A remaining source row v=e_h*, 1≤h≤x−y, reads the first cascade's just-updated state because π₁jR=π₁Cj on marks; its transfer is z^(2y+h−1). Thus the core outputs are s+1,…,2y when y>x and 2y,…,s−1 when x>y.

In the core [2m₀,2l₀] the two endpoint columns of T agree at −z^s. With the lower half removed, the columns m₀+i, 0<i<|x−y| pivot on their largest remaining exponent s+i with coefficient −1. With the upper half removed the same columns pivot on their smallest exponent 2m₀+i, also with coefficient −1. The untouched singleton edge is 2l₀ or 2m₀ respectively, and z^(2x)−z^(2y) fills it over any ring. Outside the core the smallest exponent 2j for j<m₀ and the largest exponent 2j for j>l₀ are unit pivots after the exterior odd rows have been removed. At equality the central column is −z^(2x). The root gauge z^x−z^y generates the unique kernel at inequality before introducing g. All these eliminations are integral and split. Thus the full marks have H⁰=k at equality and H²=k at inequality, with other groups zero. The common ones have H⁰,H¹=k at equality and no groups off the diagonal.

## The whole diagram is strict under insertion

For W'=L∘W on E⊕(B⊕E), let i,π denote the inclusion/projection of the old state and τ,ρ those of the new state port. Write

    U_+=(d,b)^t,   c_+=(c,r)^t,   U_-=(d̄,c̄),   c_-=(b̄,r̄).

The two frames (U_+,c_+) and (i,τ) are both isomorphisms B⊕E→B', and (U_-,c_-) is inverse to the first in that order. The blocks of W' are r'=0, b'=ρ, c'=c_+, d'=U_+π and r̄'=0, b̄'=c_-, c̄'=τ, d̄'=iU_-.

Use

    Z'=U_+ Z,     w'=w U_-,
    Q'=U_+Zρ+iQπ,     P'=τwU_-+iPπ.

Both clock residuals are sent to their literal old inclusions i(−)π. Their four outputs satisfy V'=iV, w'_e=w_eπ, v'=vπ and Z'_e=iZ_e without using their equations.

Order the new U' coordinates as (e,s,t,u,v), with s,t the two old states and u,v their new delay ports. In that order R'=F²R. Here F²D on a gate D sends (e,s,t,u,v) to (v, the state outputs of D(e,s,t), the port output of D(e,s,t), u). The state change

    T(e,s,t,u,v)=(e,s,cu+dt,ru+bt,v)

conjugates C' to F²C; this is moving the first added delay through the second old gate. Put j'=T⁻¹(j⊕g⊕g). Then A'=A⊕1⊕1. Indeed the two common final delays cancel upon forming (j'R')⁻¹C'j', and the ordinary source coordinates remain the old U, followed by u,v.

Each of l and m is literally in the old block: l' is l included on old U and m' is m projected to old U. Only the two core entries need checking. On a state i₁'i in the old first slot T acts as the identity, (j⊕g⊕g)⁻¹ sends it to the old bulk, and (F²R)⁻¹ sends any old output bulk vector with zero delays to its old R⁻¹ input vector with zero new delays. This computes (R')⁻¹(j')⁻¹i₁'i=I R⁻¹j⁻¹i₁, with I denoting the old U inclusion. Similarly the first old-state row of T⁻¹(j⊕g⊕g)F²R picks the old first-state row of jR followed by old projection. The exterior corrections and K follow. This proves 𝓔'=𝓔⊕0⊕0 and gives the strict substitution on all generators, relation symbols and the initial localization in both charts; g specializes to 1 compatibly.

## Root equations and ordinary deletion on all modules

The following identities hold in the free full chart, before imposing 𝓔=0. Put X=A⁻¹R⁻¹p, m₀=m(1−pp*) and γ=K−p*l−m₀l. Then

    p*R 𝓔p=r(K−r),          −(p*+m₀)𝓔X=(K−γr̄)r̄.

Indeed p*R l=0, p*R A p=r², p*X=r̄² and AX=R⁻¹p. Also (p*+m₀)(1−lp*−pm)=γp*, and (p*+m₀)R⁻¹p=K r̄ because mR⁻¹p=0. These identities give both formulas. Inverting K−r and K−γr̄ therefore forces r=r̄=0 on ordinary modules. On every inserted module these two maps equal the initial unit K.

For any such full ordinary module with r=r̄=0, split its state as ker b plus the image of W⁻¹p to write W=L∘W₀ as in [the arithmetic character calculation](2026-12-08-160830-torus-characters-delay-lines-and-finite-distributions-in-the-field-uniform-construction.md). Transform the target by T so that R=F²R₀, C=F²C₀ in their respective coordinates, and denote the comparison by J̃=Tj. Both gates have the same two delays u,v at the end. Write u,u*,v,v* for their inclusions and projections. Then R⁻¹p=v, R⁻²p=u, p*R=v*, p*R²=u*, and likewise on the transformed target.

First p*R l=0, so from A=1−l p*−p m we get p*R A=p*R and v*J̃=v*. Also mv=mR⁻¹p=0, and p*v=r̄=0, hence Av=v, X=v and J̃v=v. Applying v* to the unnormalized relation J̃R−(F²C₀)J̃=J̃R(l p*+p m) gives u*J̃=u*−(u*l)p*. Since J̃ fixes the root, evaluate at p to obtain u*l=0, and then u*J̃=u*. The already proved v*l=0 leaves l supported in old U. Evaluating the same relation at u gives

    J̃u=u−J̃A⁻¹p m u.

Both J̃u and u have zero root. The map p*A⁻¹p is invertible: the old full nonroot-to-nonroot block of A is the identity, so its invertible Schur complement gives exactly this inverse root entry. Therefore mu=0 and J̃u=u. We have proved that J̃ restricts to an old j₀, fixes both delay coordinates and their covectors, and m is old too. This argument uses arbitrary modules over arbitrary base rings and works at a pair of ordinary slices with any additional commuting coordinates.

Finally write arbitrary Z',w' in the two frames as Z'=U_+Z+c_+α, w'=wU_-+βc_-. The equations express Q'=Z'ρ+iQπ and P'=τw'+iPπ with Q=U_-Q'U_+, P=U_-P'U_+; these are exactly the old clock equations. Their core outputs remain iV and vπ. The two exterior outputs are now iZ_e+τβ and w_eπ+αρ. Hence the only newly supported components in l' and m' are uβ and αu*, forcing α=β=0. All old inputs, clocks and equations are thereby recovered, and reinsertion gives the original object. All splittings are canonical and respect module maps and independent diagram coordinates. The initial K descends since l,m,h are old on this image.

## The relative mapping complex on arbitrary ordinary slices

Let X,Y be any two ordinary full modules and write their inserted modules on primed coordinates. No dimension bound or nilpotence on their old states is assumed. The absolute mapping complex has vertex gauges in degree zero, variations of all forward generators in degree one, and clock plus normalized covariance Jacobians in degree two, by the free noncommutative-differentials resolution. Matrix inverses already act on both ends and their variations are prescribed. This also computes the common presentation at any two modules whose g acts as the identity, retaining its single δg slot. The insertion map on these complexes has split degreewise injective symbols. Here is a contraction of its quotient, including its behavior as a based comparison over formal ordinary left and right rings.

First vary the gate W'. In domain coordinates (old root plus state, τE) and outgoing coordinates (new state, root), it is diagonal with entries the old invertible frame (c_+,U_+) and identity. After its old variation is removed the remaining slots are (i) the root output from the old input and from the τ input, and (ii) a new-state output from the τ input. The extra state gauges have the form iaρ+τbπ+τcρ. They hit the root output from the old state by −b, from τ by −c, and the U_+ component of the state output from τ by −a. Their other contributions to the old gate variation may be subtracted using that old slot. The two remaining slots are δr and δr̄: the former is the root output from the old root; the latter is minus c_- on the state output from τ. All frame changes are one-sided W or W⁻¹ and block permutations. Cancel these gauge pairs first, recording the two root variables to be used last. The g variation at common pairs is an old variable with identical root effect and can be removed before the quotient calculation. At fixed W' the target state change T is fixed; derivatives of T at other gate slots can equivalently be subtracted as triangular operations.

At fixed gates decompose the independent δZ',δw' by their U_+,c_+ and U_-,c_- frames. The old parts are the old δZ,δw; the new parts are α,β. Each state equation, modulo its old i(−)π output, is simply δQ'−δZ'ρ or δP'−τδw' respectively. Their own relative state variables therefore cancel with identity pivots. With these output variations zero the four residual boundary responses have old parts plus precisely w_e'=αρ and Z_e'=τβ on their extra components, as in the ordinary predecessor computation.

For the relative j slots write its variation in the retimed coordinates as δJ̃=J̃_Y φ, with φ state-only on old V=B₁⊕B₂ plus u,v, modulo the old-old block. Its contribution to the normalized defect, before root-supported variations, is

    R_Y⁻¹ φ R_X A_X − A_Y φ.

Here R_X,R_Y now denote F² of the corresponding old resampled gates, and A is old plus the identity on the two delays. The l,m variations only meet the root row and column. On the interior of the full residual the map on φ, up to sign, is therefore φ−LφN, with

    L=bulk(R_Y⁻¹),              N=bulk(R_X A_X).

Indeed the bulk-bulk block of A_Y is the identity and φ has zero root row/column. In the old V,u,v ordering, L preserves V, takes u into V and takes v to u; N takes u to v and v to zero. Therefore L² has image in V and N² kills u,v. The operation φ↦LφN preserves the old-old matrix subspace, and its square on the quotient is zero. The inverse of the displayed relative pivot is 1+(L·N). More precisely this is an integral unitriangular change of basis: filter each matrix entry by the pair of old/u/v row and column positions. L on rows drops v→u→old, and N on columns, by precomposition, drops the nonold column stages v→u→old. A coefficient can stay on an old side, but any genuinely nonold surviving slot strictly drops at least one side. This proves zero Whitehead class for this pivot even over the arbitrary ordinary enveloping ring. The preliminary J̃_Y multiplication is a one-sided invertible change on the target modules.

Once these relative bulk slots are eliminated, α,β supply exactly pαu* and uβp* in the normalized residual, up to its global minus sign. Cancel them at those two first-delay positions. Two degree-two slots remain, vηp* and pηv*. Replace them by the two formal functionals on 𝓔 in the root identities. Each vanishes on every old residual row. The first takes η on vηp* and zero on pηv*. The second takes −η on pηv* since X=v on the image and m₀p=0, and zero on vηp*. They therefore give an integral triangular row replacement after the preceding pivots. Upon differentiation their values on the two remaining gate variations are

    δr ↦ (δr)K_X,                δr̄ ↦ K_Y(δr̄).

Terms differentiating the coefficient of 𝓔 vanish since the endpoint modules are ordinary; r,r̄ vanish on both inserted endpoints. This triangular algorithm gives an actual split relative contraction on arbitrary module pairs. The proof applies to the common comparison at two full slices, since subtracting the old δg leaves precisely the full calculation. It does not require full faithfulness of the raw common insertion on all unrestricted common modules.

The based operations on rectangular coefficients are also valid on the formal pair of ordinary coefficient rings. The splittings of input/output frames multiply on the target or source by its own old W, W⁻¹ or comparison matrix, and permutations of equal summand types are separable. In the upper-triangular gate and clock changes all additional mixed terms are elementary off-diagonal additions. The nilpotent interior pivot is unitriangular in the stated flag. The final two pivots multiply by K on the source and target separately. Thus all their Whitehead classes in K₁ of the ordinary enveloping ring belong to the subgroup from the two separate sides. Root gauge at common pairs, including its effect on the two copies of the added delay in J̃, is removed by an old variable and elementary changes with identities on the diagonal.

## The root boundary, finite localization and the signed algebra

The two vertices are free over ℤ and every matrix or formal relation above is integral. The ordinary matrix-invertible graph on W,J and optionally g is the universal localization of its free path category, with the corresponding rows of the noncommutative-differentials resolution. One may equivalently start from the free graph, take its derived matrix localizations and attach the listed free degree −1 symbols. The graph is smooth, as is any finite such attachment; on a pair where W,J,g already act invertibly the relative symbol calculation above computes the derived Hom, with inverse variations prescribed. The subsequent inversion at K is a derived localization through all the marks. The two additional predecessor inversions are only used to identify the image of insertion. This is a sufficient list of three maps at the indicated stages; no minimality among alternate presentations is being asserted.

The common holonomy has a particularly short Laurent family. On the standard line take g=λ, J=λJ_n, keep W unchanged and set the four added arrows to zero. Then j=λj_n, so A=1 over ℤ[λ,λ⁻¹], and the initial K is 1. The derivative at λ=1 on the port g is a unit in every characteristic; it is the common mark's unique degree-one tangent. Insertion carries this very family to the next. The full specialization g=1 can be presented by attaching a free root degree −1 symbol η with differential g−1 on top of the common chart: the variable g and η form a free contractible pair before the subsequent covariance symbols are attached, and cell extension preserves this equivalence. If strict inverses have first been adjoined, make the attachment before the g localization, which becomes redundant once g=1. Thus on full-module pairs the full-to-common cross comparison has fiber the single root Hom group in degree two; the common localizations restrict to their full versions. All displayed strict substitutions fix g and extend by fixing η. At distinct heights the full degree-two group is exactly this boundary, since the common group vanishes. At equality the unique common degree-one class evaluates isomorphically on it. These identifications are integral, with the root identified across heights.

For the connection to the known ARC construction the following are inputs from the thread, with their scope as used here:

1. The finite weight-window theorem (`2026-12-08-093449-independent-proof-of-the-finite-window-step-for-the-arc-counterexample.md`) realizes the two-vertex finite cellular graph and its finite matrix localizations by finite directed augmented integral windows; their finite based diagonal reduces to the symbol diagonal by interval-difference unit pivots. Adjoint comparisons on the eventual signed primary window require the finite compact-gluing theorem as well.
2. Take the full d-fold product and the homotopy colimit of its proper tensor faces, for d≥2. Each ordinary module of the latter has the full action on every leaf slice: its singleton full face imposes g=1 there. The literal root-fixing relative cell, or the marked fiber computation over the faces, gives mutual orthogonality at distinct heights and endomorphism cochains of S^(2d−1) on the punctured mark at equality, as in `2026-12-08-115217-one-socle-relation-and-its-exterior-square-produce-the-three-sphere.md`. The fiber from the full product to the face mapping limit is k[−2d] by the d-fold external product of the one root boundary. Thus its map is invertible at unequal heights and zero by degree on the scalar diagonal.
3. Componentwise insertion on the full product or its proper faces has a genuine homological-localization image. On every pair of ordinary slices the relative complex just contracted is acyclic, for either a full coordinate or a common coordinate with both endpoint g=1. The calculations commute with actions in the other coordinates. Tensor-product mappings are derived invariants of those actions; proper-face mappings are their finite homotopy limit. This proves full faithfulness on ordinary full and proper-face modules. Their ordinary essential image is exactly the simultaneous local modules for K−r and K−γr̄, by the functorial splitting and reconstruction above; all reconstructions agree on face intersections because they use only W,j and its specialized g=1. The categories are connective, the substitutions preserve the vertex t-structure, products and coproducts, and the tests are degree-zero between finite sums of vertices. The truncation argument of `2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md` therefore extends this to unbounded derived modules: first use bounded triangles, then the connective truncations of each variable, taking vertexwise filtered colimits and products, which are exact. The finitely many cones of the two root tests generate the further localization kernel. This statement only invokes full/full endpoint actions on the common leaves; raw all-target common insertion by itself is unnecessary.
4. Use the finite face and signed-arrow windows of `2026-12-08-082709-finite-face-windows-and-a-direct-lift-of-the-signed-arc-arrow.md` and the signed realization of `2026-12-08-072625-turning-positive-self-extensions-into-negative-self-maps-with-two-vertices.md`. Its coefficient is assembled from the full and punctured diagonal graphs, the transposed perfect dual, both root tests, tensor products and a cofiber. Insertion fixes the root on the nose and the genuine graph counit above supplies the required equivariance. The signed marked self-Hom is the scalar plus one generator of degree 3−2d. Marked pairs at unequal heights vanish.
5. For the **unstabilized integral compact graph** use `2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md` and its cited joint-class criterion. On K₀ the leaf vertex dimensions remain (1,n), and insertion changes them to (1,n+1). Taking n=1,2 gives a unimodular 2×2 integral evaluation matrix. Independent choices in all full and punctured product coordinates give the same split integral K₀ matrices in the two signed blocks. On K₁ the formal-rectangular relative calculation above is the comparison on the finite based symbol diagonals after extension to both ordinary rings. Its torsion lies in the subgroup generated by the separate variables. The finite window link reductions contribute only their original interval pivots. If auxiliary degree-zero symbols and defining cells are used to make a polynomial presentation, eliminate their identity Jacobian pivots before the calculation; their graph changes are triangular. The introduced η compares by identity. Products, induced graphs, exchanged inverse perfect duals and the triangular cofibers preserve the separated subgroup, while coherent homotopies only occur in off-diagonal entries. The finite proper-face poset bar gives the alternating sum of precisely these comparisons on the initial faces. Thus the joint obstruction vanishes for this chart in the stated integral theorem. This proves existence of a single perfect left kernel and its genuine right adjoint on the primary finite signed window, returning the marked successors by their counit. The theorem establishes existence of this kernel over ℤ, and the constructions commute with extension to every field. It does not compute its terms or bound their ranks.
6. The scalar one-point/ordinary realization and integral model of `2026-12-08-093025-one-integral-algebra-and-augmentation-for-all-fields.md` applied at d=2 give one finite free integral ordinary algebra and scalar mark whose base change to every field is nonprojective, with all positive self-Ext and all positive regular Ext zero. For the chosen source the signed mark has scalar and just its degree −1 class. This invokes the existing transfer theorem; the present calculation changes its source diagram and supplies its hypotheses. In particular the earlier rank-145 dual factor and rank-884,206,368 three-block ordinary window were calculated from a different quadratic presentation. Those numerical ranks do not automatically apply to this source.

In raw two-vertex cell types, before ordinary matrix inversions, the common chart has 13 forward scalar-entry generators: 4 entries of W, 4 of J, the root g, two arrows Z,w, and two unary bulk entries Q,P. It has 11 relation entries: two bulk clock equations plus nine entries on E⊕B². In the full presentation replace g by 1 (12 forward entries), or retain it and add the single root relation g−1. The earlier normalized one-outgoing-return model has the same W,J,g and two arrows, with one interior matrix on B², so its common source counts 15 forward entries and 13 relation entries by the same convention. The new model inverts W,J,g and the single K initially; the inverse words of W and J in the relators are interpreted by these matrix units. The old model adds two root inversions at that stage. These counts concern the raw smooth source, and include neither the layered homogenization nor the final compact graph.

## A quadratic circuit with 25 letters

The normalized colligation formula clears its inverses on multiplying the comparison by jR. Put B₀=jR for this paragraph. Its polynomial form is

    B₀−Cj=(ji₂ Z_e+i₁V)p*+(B₀p)(w_eπ₁+vπ₁ B₀).

There is an inverse-free presentation of both clocks on W,J,g,Z and just four further structural letters D,P:B→B, w_e,v:B→E, using the three relations

    r w_e+bD=0,       c w_e+dD=Zb+Dd,       cv+dP=Pd.

In this presentation V=Zr+Dc, Z_e=Pc. To verify the equivalence after inverting W, write W(w_e,D)^t=(0,Q)^t. This is equivalent to the first relation together with Q=c w_e+dD, and recovers w_e=b̄Q,D=d̄Q. The second says Q=Zb+Dd, giving the original Q clock and its two outputs. Similarly put w=rv+bP; then the third says W(v,P)^t=(w,Pd)^t, recovering the second clock and its outputs. These operations on dg presentations first adjoin the evident named outputs and their defining cells, then use the one-sided invertible W to rewrite the two column equations, and finally eliminate Q,w with coefficient 1. Thus they preserve the entire dg chart, not just its ordinary solutions, and introduce only elementary or one-sided torsion. In particular the two clock equations admit the usual interpretation as determining the boundary of a solution to a Sylvester equation.

There are 14 structural letters: the four entries of W, the four entries Jᵢⱼ of J, g,Z,D,P,w_e,v. Add 11 further letters by these quadratic definitions:

    ζ=Pc,
    t₀=rg,       t₁=bJ₁₁,       t₂=bJ₁₂,
    a₀=gr,       a₁=J₁₁c,       a₂=J₂₁c,
    σ=J₁₁d,
    m₀=v a₁,    m₁=w_e+vJ₁₂,   m₂=vσ.

To avoid confusion with the bulk projection m(1−pp*) used earlier, m₀ in this circuit is the root coefficient mp. Here the initial root unit is simply 1−m₀. Form two 3×3 matrices

    B₀ = (a₀,  0,    gb;           Cj = (rt₀, rt₁+bJ₂₁, rt₂+bJ₂₂;
          a₁,  J₁₂,  σ;                  cg,  dJ₁₁,     dJ₁₂;
          a₂,  J₂₂,  J₂₁d),               ct₀, ct₁+dJ₂₁, ct₂+dJ₂₂).

These are the actual products in the chosen register ordering. The last nine relations are the nine entries of

    B₀−Cj = (0, J₁₂ζ+Zr+Dc, J₂₂ζ)^t p* + (a₀,a₁,a₂)^t (m₀,m₁,m₂).

All displayed words have length at most two. There are 3+11+9=23 equation entries. The full version for the single-socle model keeps all 25 letters and all 23 equations and adds the one root relation g−1. At a diagonal mark it has the same cochain complex as removing g by its newly adjoined unit pivot. The three-layer presentation makes the K inversion by the linear root word 1−m₀; the inversions of W,J,g are also on single layer steps. The two image tests from the abstract chart may be localized later on the folded source; they impose no relations on this primary ordinary window.

## The six-vertex ordinary factor and its signed window

Repeat both vertex types in three layers 0,1,2, with their four identity links and with 25 letters between each pair of successive layers. All arrow directions increase the layer. For every letter impose its link commutation square. Homogenize the 23 displayed equations to length two by padding linear or constant terms with the appropriate identity links. The full additional root equation is h=(g₀−t₀)t₁ with t here denoting the root layer links, in chronological path order. The common and full quivers thus have 54 arrows and respectively 48 and 49 relations. For the circuit itself subscripts on t refer to the three named first-gate port outputs; the root layer links are separate arrows. Localize links, W,J,g and K to recover the differential-grade chart by the finite window theorem. The strict terminal successor and its comparisons transfer through this finite presentation. For instance introduce the old auxiliary-letter equations prior to matrix localization; their Jacobian pivots on the ordinary ends come from W on a single side, and from the unit coefficients of the displayed 11 definitions and the two discarded variables. Multiplication of the normalized final relation by jR is also one-sided. These are covered by the integral clutch argument above.

Here is a check that these are actual ordinary algebras over ℤ. At the height-one diagonal mark every vertex has dimension one. The marked Hom computation above gives H²=0 for both the common diagram and the full diagram with the root relation. The Jacobians of the respective quadratic equations are therefore surjective over every field: the circuit equivalences just given only introduce split unit or one-sided W pivots and replace the normalized residual by the invertible left factor jR on its zero locus. A linear dependence of the polynomial equation vectors in the free word module would give the same dependence on all their derivative rows, hence none exists over any field. Smith normal form gives an injective integral equation lattice with free cokernel. After adding the commuting-link squares their quotient path module is freely identified with paths padded to the right: a single letter has one position after link commutation, and two-letter words already have fixed positions. The degree-two cells from the first layer to the last cannot appear in a longer nonidentity path; their independent primitive differentials thus make the dg windows quasi-isomorphic to the indicated ordinary bound quivers. In particular h is a primitive source-to-sink socle generator in the common algebra.

The structural plus auxiliary letters have target-row, source-column incidence matrix G, and the 23 ordinary circuit equations have incidence H:

    G=(5,7;5,8),          H=(4,7;5,7).

Indeed the 14 structural letters contribute (2,3;2,7); the intervening definitions for ζ, the three t's, the three a's, σ and the three m's add 1 bulk/root, (1,2;0,0), (1,0;2,0), 1 bulk/bulk and (1,2;0,0), respectively. For H the clock triple has incidence (0,1;0,2); the identical 11 definitions contribute their same letter types, and the nine residual entries contribute (1,2;2,4). The sum of entries of G² is 315. The ordinary common and full ranks are therefore 12+3·25+315−23=379 and 378. The full relation incidence is H plus a root/root entry.

The shifted-simple Koszul dual of the full ordinary window, with degrees removed by the three-layer shifts, is an ordinary six-vertex algebra D_* of rank

    6 vertices + 54 reverse arrows + 49 reverse-relator symbols = 109.

Its multiplication is explicit: if relation ρ has coefficient c_(ρ,ab) on a chronological quadratic path ab, then b†a†=Σ_ρ c_(ρ,ab) ρ†. All products with a reverse-relator symbol vanish unless they are vertex actions. In this circuit only h among the padded relations contains the pure root-link path: B₀(0,0) has no constant entry on the root, the other root/root equations also have zero constant, and any constant in a pure bulk relator would pad at the bulk. Thus u=h† is the negative product of the two reversed root layer links and is the primitive source-to-sink socle element of D_*. The ordinary quotient D_*/ℤu has rank 108. This is exactly the construction of `2026-12-08-121706-a-single-ordinary-path-relation-realizes-the-sphere-and-all-its-marks.md`, now with the present circuit and its own primitive relation.

After the shifted-simple equivalence, the ordinary D_* mark X_n has layer pairs

    (5+5n,7+7n),       (5+5n,7+8n),       (1,n).

For the first two pairs use respectively the target-size sums over the columns of H+E₀₀ and G; the third is the terminal mark itself. The link commutations give the same identity pivots yielding these cokernel coordinates on the shifted-simple resolution: remove each vertex link column first, then cancel each length-one letter column by its own commuting square. The remaining quadratic rows are the named circuit equations. The h slot is an independent direct summand, so u acts by an injective map from the terminal root line. This proves rank X_n=25+26n and identifies its actions by the preceding multiplication and the standard initial-factor evaluation of the relation coalgebra. In the square the full and punctured models D_*^⊗² and D_*^⊗²/(u⊗u) have ranks 11,881 and 11,880 on 36 vertices, and their height-one modules have ranks 2,601 and 2,600.

The three-block realization of `2026-12-08-121706-an-ordinary-three-block-algebra-carries-the-signed-orbit.md` applied to these two rings has the same 2,664 directed vertices and now has rank

    11,880·(2·11,881+7)=282,375,720.

The compact left graph and its genuine adjoint pass first from the finite face localization to the compressed tensor window, then across the shifted-simple equivalences and ordinary three-block projector, by the transfer statements in those two notes. These calculations replace the initial factor rank 145 by 109 and the three-block rank 884,206,368 by 282,375,720. They do not bound the final integral ARC algebra or its unknown compact-kernel term ranks.


## Two finite clocks remove the binary transfer obstruction

This is a new presentation of the exceptional marks and their single common-to-full boundary, independent of the previous arithmetic rectangle. The two state equations use only the old invertible gate and each correction is the transfer response of an elementary row or column.

Let W on E⊕B be an invertible colligation with matrix (r,b;c,d). Write its inverse as (r̄,b̄;c̄,d̄). The resampled gate R=R₂W and cascaded gate C=C₂W act on U=E⊕B₁⊕B₂ with

    R(e,s,t)=(re+bt,ce+dt,s),
    C=W₂W₁.

Here W_i acts on E and B_i and fixes the other state. Compare them by j=g⊕J, with J an arbitrary invertible two-by-two state matrix and g either 1 or an arbitrary invertible port map. Write p:E→U and p*:U→E for the root inclusion and projection, i_i,π_i for the state maps. Define κ=W₂i₂:B→U, ℓ=W₂p:E→U and η=π₁W₁:U→B.

Adjoin arrows Z:E→B, w:B→E, Q,P:B→B, with two degree minus one state relations

    Q=Zb+dQd,           P=cw+dP d̄.

Define the routed column and row

    V=Zr+dQc,          v=rw+bP d̄.

Impose the full matrix relation jR−Cj=K_Z+K_w by degree minus one symbols on U, where

    K_Z = j i₂ Z p* + (κ V −j i₂ V) p* R,
    K_w = C p w π₁ − p v π₁ + ℓ v η j.

All entries are finite ordinary words and sums. The graph is read as a smooth relative cellular dg category with the shown free relations. Invertible matrices can be adjoined by universal localization of the free degree-zero graph. For its derived Hom on ordinary marks the deformation complex of the free matrix presentation has one group for vertex changes, one for degree-zero generators, and one for all displayed relations. This follows from the relative free differentials resolution, with variations of an inverse determined by the forward variation. The free relations in degree minus one add their full variation groups in degree two, with the Jacobian differential.

The marks W=L^n have cyclic order root, e₁,…,e_n. R₂L^n is a delay line of length 2n with unfolded order e₁ in phase one, e₁ in phase two, e₂ in phase one, etc. C₂L^n has its first n states in the first cascade, followed by the last n in the second. Set j to the corresponding shuffle, identity on root. Set Z,w,Q,P=0.

### The derivative of the finite relators

Fix a source mark of height x and target of height y. Write s=x+y, m=min(x,y), l=max(x,y), and let H_n(z)=z^n. The raw degree-one gate variations reduce, modulo state-only changes of basis, to P_s=polynomials of degree ≤s; the comparison variations similarly reduce its full matrix residual to P_(2s). One direct verification is to evaluate a matrix perturbation K between source gate A and target gate D by

    Φ(K)=(1, z b_D(1−z d_D)⁻¹) K (1, z(1−z d_A)⁻¹ c_A)^t.

Every monomial through the sum of the two lengths occurs from a gate entry. The state-gauge map is injective by reachability and its image has the complementary dimension and zero transfer. Its kernel elimination is integral, since arbitrary monomials have literal matrix-unit sections. The root gauge at stage one maps a scalar to z^x−z^y. The variation of the raw comparison sends a polynomial A to

    T(A)=A(z²)−(z^x+z^y)A(z).

In the variable-port version the extra comparison-port variable maps a scalar to ±(z^(2x)−z^(2y)).

For the two clock relations, Q↦Q−d_yQd_x and P↦P−d_y P d̄_x are invertible on every pair of marks, since d_y and d_x are nilpotent shifts. Their variables and relations therefore give acyclic pairs after solving for Q,P. In the solved derivative, V=d_y^xZ and v=w d̄_x^y. Indeed the unique geometric sums for Q and P select respectively the moments b_xd_x^(i−1)c_x and b_yd_y^(i−1)c_y, which are 1 at i=x,y and zero otherwise. The r term handles height zero. Thus a column Z=e_j maps to V=e_(j+x) if j+x≤y, and zero otherwise. A row w=e_j* maps to v=e_(j+y)* if j+y≤x, and zero otherwise.

The placements in K have the following immediate transfer values. The target column j i₂ e_j from the resampled second phase has Φ=z^(2(y−j)+1). The column κ e_h after the active last cascade gate has Φ=z^(y−h); multiplying a column on the right by p*R adds a factor z^(2x). A row e_j*π₁ from the source first resampling phase contributes z^(2j−1); multiplying on the left by Cp adds a factor z^(2y). The source row e_h*ηj observes the state of the just-applied first cascade gate and contributes z^(h−1); ℓ adds a factor z^y. These formulas follow by walking the two indicated delay lines, or by substituting the displayed formula for Φ.

For j≤y−x the two exterior terms of K_Z cancel and its output is z^(s−j). For all other j=1,…,y, its output is z^(2(y−j)+1). For j≤x−y the two exterior terms of K_w cancel and its output is z^(2y+j−1). For all other j=1,…,x, its output is z^(2y+2j−1). Therefore the distinct correction monomials are precisely

    {odd e: 0≤e<2m or 2l<e≤2s} ∪ {2m,…,s−1}.

Either interval can be empty. This accounts for s independent vectors, including at zero and in characteristic two.

### The residual line

Quotient P_(2s) by these monomials. For h<m, the column T(z^h) has coefficient 1 at its smallest exponent 2h, with the other exponents strictly larger. Eliminate these columns in order of increasing h. For h>l its largest exponent is 2h, with all others strictly smaller. Eliminate those columns in decreasing h. Other exterior-supported columns cannot hit these pivots on their far side: for h in [m,l] all exponents lie in [2m,2l]; a high exterior column has smallest exponent h+m>s and a low exterior column has largest exponent h+l<s. Hence both exterior triangular eliminations have unit pivots and leave precisely the core. For m<l, and h=m+i with 0≤i≤l−m=d, the surviving core rows are s,…,2l. At i=0 and i=d the column is −z^s. For 0<i<d, the term −z^(s+i) is the largest surviving term, with coefficient −1 and any other surviving term of lower exponent. Thus all rows s,…,2l−1 pivot, leaving z^(2l) as a free rank-one cokernel. The polynomial z^(2x)−z^(2y) maps to ±z^(2l), since z^(2m) is a correction monomial. The full map P_s⊕k^s→P_(2s) has kernel of rank one, generated by (z^x−z^y,0), as its first core occurrence has coefficient a unit. This is exactly the first-stage root gauge. When m=l=n the single row z^(2n) is filled by T(z^n)=−z^(2n). All maps just used split over ℤ. Eigenvalues or denominators play no role.

Consequently, for root-fixed j, Hom^0(L^x,L^y)=k on the diagonal and vanishes elsewhere, Hom^1=0, and Hom^2=k at distinct heights and zero on the diagonal. For variable g there is k in degrees zero and one on the diagonal and all groups vanish off it. The derived root-fixing boundary at g=1 is the unique one-cell quotient of these charts, as in the ordinary arithmetic comparison model.

### Retiming of the two clocks

Take F(W)=L∘W, so r'=0, b'=(0,1), c'=(c,r)^t,

    d'=(d,0;b,0),         d̄'=(d̄,c̄;0,0).

Use the embeddings Z'=(Z,0)^t and w'=(w,0), and put

    Q'=(dQ,Z;bQ,0),        P'=(P,dP c̄;v,bP c̄).

Multiplication gives Q'−Z'b'−d'Q'd'=(d,0;b,0) applied to the old residual in its first column, and P'−c'w'−d'P'd̄' equals the old residual in its upper left entry. More precisely the lower left entry of the latter is zero by the definition of v and the other entries vanish identically. Hence the two successor substitutions descend exactly. They yield

    V'=(d,b)^t V,           v'=v(d̄,c̄)

even prior to using the clock equations. The first identity follows by expanding d'Q'c', the second from b'P'd̄'. Whether the *whole* corrected comparison residual transports under the usual delay moves needs a separate computation.
