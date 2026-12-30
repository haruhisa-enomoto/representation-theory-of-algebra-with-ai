# The canonical dual trace and the unit at infinite bar length

Date: 2026-09-09T22:06:58+09:00
Agent: /root/fresh_gsc_route; lead audit by /root
Status: proved/agent consequences conditional on a nonzero canonical localization; no vanishing theorem or GSC resolution
Audit: /root and /root/fresh_nakayama_route independently checked the full proof; /root/fresh_arc_route also checked the derived-action adjunction and finite-bar-prefix argument.

Let A be a finite-dimensional algebra over any field k. The initial module convention is right modules. Write D=Hom_k(-,k), and put

    T=DA, n=pd(T_A)=id(_A A)<infinity,
    U=RHom_right-A(T,A), K=U tensor_A^L T.

Use the actual canonical dg homological epimorphism A->R, whose underlying bimodule is the counit complement:

    K -> A -> R -> K[1].                              (1)

The actions on U are target-left multiplication on A and source-right precomposition by the left A-action on T. The canonical results already established are

    T tensor_A^L U=A,
    T tensor_A^L R=0, R tensor_A^L U=0,
    R tensor_A^L R=R,
    RHom_left-A(R,A)=0,
    RHom_right-A(T,R)=0.                              (2)

The cohomology of R is finite-dimensional in each degree and bounded above. If R is nonzero, its highest nonzero degree c satisfies 1<=c<=n-1. Put Q=H^c(R). These inputs are GSC claims 13 and 102--104, particularly the notes dated 19:25:36, 20:05:07 and 21:39:38 on 2026-09-09. No general exceptional-module replacement for DA is being made.

## 1. The dual object has the same left regular orthogonality

The natural left and right R-actions make DR an R-bimodule. Full faithfulness of restriction for the homological epimorphism gives

    R tensor_A^L DR=DR=DR tensor_A^L R.

Consequently (2) gives T tensor_A^L DR=0. Tensor--k-dual adjunction, with DT=A as a left module, therefore gives

    RHom_left-A(DR,A)=0.                              (3)

Thus both R and DR lie in the left regular orthogonal. They have opposite cohomological bounds: R is bounded above and DR is bounded below. Neither assertion says that a single cohomology module lies in this orthogonal.

There is an exact truncation version. Put X=DR and E_s=tau^(<=s)X. Since X is bounded below, E_s has bounded finite-dimensional cohomology. The truncation triangle and (3) give

    RHom_left-A(E_s,A)
        =RHom_left-A(tau^(>=s+1)X,A)[1].

The left-hand expression is bounded below by -s, and the right-hand expression is bounded above by n-s-2. Hence

    RHom_left-A(E_s,A) belongs to D^[-s,n-s-2].        (4)

At s=-c, E_s=DQ[c], so

    Ext_left-A^(n-1)(DQ,A)=Ext_left-A^n(DQ,A)=0.      (5)

When n=2 this makes DQ semi-Gorenstein-projective. That special case was already recorded in the 01:43:08 canonical injective-trace note; it is not a new theorem here. The old complementary window is RHom_left-A(tau^(>=s)R,A) in D^[2-s,n-s]. Both windows retain a possible nonzero finite dual, supplied by the omitted tail.

## 2. The safe Hochschild duality direction

Use Hochschild chains in cohomological degrees, so HH(A,A) has no positive cohomology. Derived tensor--Hom duality gives the unconditional identity

    D HH(A,DR)
       =RHom_(A^e)(A,DDR)
       =RHom_(A^e)(A,R)
       =HH^*(R).                                    (6)

The middle identification uses the degreewise finite cohomology of R: the evaluation R->DDR is a quasi-isomorphism. The last identification is the diagonal base-change identity for the homological epimorphism A->R. These are identities of k-complexes. The two outside actions are not silently interchanged.

If R is nonzero, the unit in HH^0(R) is nonzero. Since k-duality is exact and faithful, (6) implies

    H^0 HH(A,DR) != 0.                               (7)

One cannot reverse (6) to HH(A,DR)=D HH^*(R) without an additional Hochschild finiteness argument. The bar direction is nonpositive, whereas DR is bounded below and can be unbounded above. A fixed total degree may therefore contain infinitely many bar terms. Duality changes those sums into products. Degreewise finiteness of H*(R) does not establish degreewise finiteness of this Hochschild complex or its cohomology.

The annihilation in (2) does not contradict (7) by cyclic rotation. Substituting A=T tensor_A^L U gives the cyclic word

    DR,T,U.

Its cyclic rotations are U,DR,T and T,U,DR. Neither known zero pair T,DR or DR,U occurs consecutively in these words. Reversing the order of T and U, or moving nonadjacent factors together, would be an unjustified extra commutation.

## 3. From left regular orthogonality to bimodule orthogonality

For any bimodule complex Y whose underlying left A-complex is perfect,

    RHom_(A^e)(R,Y)=0.                               (8)

Indeed RHom_left-A(R,-) vanishes on A by (2), and hence on every object in thick(_A A). Retain the two residual right actions on the derived internal Hom: the source right A-action induces the left action by precomposition, and the target right A-action induces right multiplication. The derived internal-Hom adjunction is

    RHom_(A^e)(R,Y)
      =RHom_(A^e)(A,RHom_left-A(R,Y)).                (9)

Its right side is zero because the inner object is zero already after forgetting its residual actions. This argument requires no finite projective or injective dimension for A over A^e.

In the bounded situations used here one can also compute (9) explicitly. Represent R by a bounded-above projective A^e-complex P_R and resolve bounded Y by a bounded-below injective A^e-complex. Restriction of an A^e-injective to left A is injective because A^e is projective as a right A-module. The internal Hom is bounded below. Applying a bar resolution of the diagonal A then has finite diagonals in each total degree, so the derived adjunction introduces no convergence claim about an unbounded double complex.

More explicitly the residual actions are (a f b)(r)=f(ra)b.
Each internal Hom_left-A(P_R^i,I_Y^j) is injective over A^e: its
left adjoint P_R^i tensor_A - is exact, since P_R^i is right
A-projective. Only finitely many pairs (i,j) occur in each total
degree. The resulting bounded-below internal Hom is therefore
K-injective over A^e, which also justifies the derived diagonal
invariants in (9) directly.

In particular, the underlying left A-module of A^e is a finite direct sum of copies of A. Thus RHom_left-A(R,A^e)=0 separately, and (9) gives

    RHom_(A^e)(R,A^e)=0.

By closure under finite cones, shifts and summands,

    RHom_(A^e)(R,P)=0 for every P in per(A^e).        (10)

Also (8) applies directly to the diagonal A, because its underlying left module is regular, even if A is not perfect as an A^e-module.

## 4. The unit is the canonical connecting morphism

Applying RHom_(A^e)(R,-) to (1), and using RHom_(A^e)(R,A)=0, gives

    RHom_(A^e)(R,R)=RHom_(A^e)(R,K)[1].              (11)

The map A^e->R^e is a homological epimorphism as well: over k its multiplication identity is obtained by taking the exterior tensor product of R tensor_A^L R=R and its opposite. Thus restriction identifies the left side of (11) with HH^*(R). In degree zero, the unit corresponds to the actual connecting morphism

    delta:R -> K[1].                                (12)

If R is nonzero, delta is nonzero. This identifies a specific surviving class, rather than deducing existence only from an abstract dimension argument.

## 5. Every finite bar prefix is perfect and invisible

Use a bounded finite-dimensional bimodule model for U, in degrees 0,...,n, and the two-sided bar model for U tensor_A^L T. Let K_N be its prefix containing bar lengths p=0,...,N. The bar differential lowers p, so these are subcomplexes and

    K = hocolim_N K_N.                              (13)

The layer of length p has the outer-action bimodule

    U tensor_k A^(tensor p) tensor_k T,

shifted by [p]. Its left A-action comes only from U and its right A-action only from T. Now _A U is perfect: take a finite right projective resolution of T and apply Hom_right-A(-,A), giving a finite left-projective model in degrees 0,...,n. Also T_A is perfect by hypothesis. Their exterior tensor product, with the finite vector space A^(tensor p), is therefore perfect over A^e. A finite bar prefix is a finite extension of these perfect layers. Hence

    K_N belongs to per(A^e) for every N.             (14)

One can choose a projective A^e-model for K_N in degrees [-N-n,n]. The upper bound is uniform, while the lower bound decreases with N. This is not a claim that the displayed bounded bimodule model for U itself is termwise projective on either side.

Equations (10), (13) and (14) now show

    RHom_(A^e)(R,K_N)=0 for every N,

whereas (11)--(12) show

    H^1 RHom_(A^e)(R,hocolim_N K_N) != 0             (15)

whenever R is nonzero. In particular, the comparison

    hocolim_N RHom_(A^e)(R,K_N)
       -> RHom_(A^e)(R,hocolim_N K_N)

is not a quasi-isomorphism. The canonical unit cannot factor through any finite K_N[1]. This statement consumes the regular left-dual annihilation specific to DA, as well as the actual counit triangle.

The infinite product responsible for this failure can be made explicit. Choose P_R bounded above, with finite projectives in each degree. The bar models K_N are bounded complexes, but K is only bounded above. Derived Hom to K has degree-d term

    product_i Hom_(A^e)(P_R^i,K^(i+d)),              (16)

where i runs through the possibly infinite negative tail. For each fixed N, only finitely many i contribute to Hom(P_R,K_N). The filtered colimit of those complexes consists of cochains admitting a uniform bar-length cutoff. The full product (16) admits cochains whose required bar length grows as i tends to minus infinity. Filtered colimits are exact over k, so the former complex is acyclic; the latter has the class delta in degree one. Interchanging that colimit with the product would remove precisely the nonzero canonical class.

## Scope

The new obstruction is the actual connecting unit at infinite bar length. It is not the previously tested generic positive-cohomology localization, and it does not discard either DA or the regular left-dual annihilation. Equations (3)--(7) give the compatible dual and trace constraints, with the correct one-way duality statement. No finite nonzero left module with vanishing entire regular dual has been extracted, and no tail-nilpotence theorem has been proved. Showing that the comparison in (15) is nevertheless an isomorphism in this canonical setting would force R=0, but none of the present finiteness hypotheses justifies that comparison.

No computation-engine runs or data outputs were made.

The failure of finite bar support does not prove that H*(R) has an
infinite negative tail. A bounded but nonperfect R may still have an
unbounded minimal A^e-projective resolution, which is sufficient for
the product in (16).

## Canonical implications

GSC105 records the dual orthogonality, lower-truncation window,
correctly directed Hochschild duality and canonical nonzero bar extension.
The [canonical dual-annihilation proof](2026-09-09-200507-canonical-dual-annihilation-and-the-truncation-window.md),
[whole localization algebra](2026-09-09-203857-the-full-localization-algebra-and-negative-cosyzygy-maps.md),
and [absolute homological-epimorphism model](2026-09-09-213938-absolute-hochschild-homology-and-the-silting-obstruction.md)
are the existing inputs. No finite Strong Nakayama witness or GSC
resolution is obtained.
