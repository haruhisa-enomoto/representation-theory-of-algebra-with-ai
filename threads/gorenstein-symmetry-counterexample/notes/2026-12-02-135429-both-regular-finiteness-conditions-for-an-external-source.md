# A marked external source cannot create Gorenstein asymmetry

Date: 2026-12-02T13:54:29+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Status: proved/agent. Constructing agent: direct_entrance. All algebras are finite dimensional over a field. The ordinary external source in [the source construction](2026-12-02-135100-a-source-whose-primitive-injective-enters-the-cyclotomic-resolution.md) produces a primitive with the selected right syzygy while preserving all its subsequent right approximations. However its whole contribution is triangular with a new diagonal of finite global dimension. The two regular sides below describe exactly what is required for the grafted algebra.

## A finite-global-dimension diagonal

Let C have finite global dimension, A be arbitrary, and let M be a finite-dimensional A–C-bimodule. For T=[[C,0],[M,A]] in the left module convention (X_C,Y_A;M⊗_C X→Y), write iY=(0,Y), uX=(X,0), and KX=(X,M⊗X,id). Then
```
id(_T T)<∞   ⇔   id(_A A)<∞ and id(_A M)<∞,
id(T_T)<∞    ⇔   id(A_A)<∞ and pd(_A M)<∞.
```
These assertions include M=0.

For the first equivalence, i is exact, sends projectives to projectives, and is left adjoint to restriction to the A-component. Thus RHom_T(iY,T) is RHom_A(Y,A⊕M). Finite id of the left regular T implies both required left injective dimensions over A are finite. Conversely, i takes every old simple to a module whose Ext into T is eventually zero. For each simple X over C, the triangle
```
i(M⊗_C^L X) → Te_C⊗_C^L X → uX
```
has perfect middle term as C has finite global dimension. The first term has eventually zero Ext into T by the same adjunction: its old complex is bounded and A⊕M has finite injective dimension. These are all the simples of T, proving the converse.

For necessity on the right use finite right id of T in its two equivalent forms: all right projectives have finite id, and all left injectives have finite pd. Each uI with I left C-injective is left T-injective (restriction to the C-component is exact and u is its right adjoint). Inflate a finite C-injective coresolution of the left regular C. All its terms have finite T-projective dimension, hence so does uC. As 0→iM→Te_C→uC→0 is exact, iM has finite projective dimension. The derived full faithfulness of i gives finite pd_A M. To prove id(A_A)<∞, on right modules let j_R denote inflation of right A and i_R inflation of right C. The module i_R M has finite T-projective dimension: i_R is exact, carries C-projectives to right T-projectives, and C has finite global dimension. Therefore i_R M has finite T-injective dimension since every projective does. The exact sequence
```
0 → i_R M → e_A T → j_R(A_A) → 0
```
now gives finite T-injective dimension for j_R A. Inflation j_R preserves Ext between right A-modules: it is an exact right adjoint to the exact restriction Y↦Ye_A, and sends injectives to injectives. Hence A_A has finite injective dimension.

Conversely suppose id(A_A) and pd(_A M) are finite. Every left A-injective I has finite A-projective dimension, hence iI has finite T-projective dimension. For any C-module X, uX has finite T-projective dimension by the displayed triangle: M⊗_C^L X is represented by a finite complex in add(_A M), hence is perfect over A. The left T-injectives are summands of uI_C and of coinduced old injectives with old component I and new component Hom_A(M,I). The latter fit in a short exact sequence with ends iI and u Hom_A(M,I). They all have finite T-projective dimension, proving the second equivalence.

If A is Iwanaga–Gorenstein, finite A-injective dimension and finite A-projective dimension of a finite module are equivalent. This follows directly from finite coresolutions by injectives of finite projective dimension, and finite resolutions by projectives of finite injective dimension. The two equivalences above then say that T has either both regular sides finite or both infinite. More generally if T has exactly one finite regular side, the same side is finite for A and the other side of A must be infinite. Consequently an asymmetric T already has an asymmetric old diagonal.

## The external source in the ordinary endomorphism algebra

In Γ⁺ all projective terms of the new disks and the new mark P_e are copies of P_e. Every term of every old disk or old marked projective resolution is an inflated old projective. Hom_Γ⁺(P_e,jQ)=0 termwise by evaluation at the source e. Thus there are literally no strict chain maps from the entire new summand to the entire old summand in the periodic complex host. In the other direction the maps to P_e can be nonzero. The full ordinary endomorphism algebra is a triangular matrix algebra with the old marked endomorphism algebra unchanged on one diagonal and a new algebra R_e on the other; possibly take the opposite to match the block convention in the first part. The equivalences and descent conclusion are invariant under taking the opposite with the orientations interchanged.

Since End(P_e)=k, R_e is the endomorphism algebra of the regular module of the radical-square-zero oriented N-cycle together with one simple S in the marked phase. This algebra has finite global dimension. Indeed every indecomposable module over the radical-square-zero oriented cycle is a simple or a length-two indecomposable projective. For any simple other than S its projective cover remains a right approximation by the regular module plus S, since unequal simples have zero Hom. The successive kernels move around the cycle until reaching the marked simple, where the identity is a cover. Thus every module over the cycle has a finite proper resolution by the displayed generator. Over its endomorphism algebra any module has second syzygy represented by the kernel of a map between summands of copies of that generator: use a projective presentation and the left exactness and full faithfulness of the represented functor. The finite proper modules resolutions give finite projective dimension for all such second syzygies, uniformly bounded by N. This proves finite global dimension of R_e.

The new primitive entrance can therefore exhibit the chosen one-sided infinite resolution but cannot turn a symmetric old marked algebra into a counterexample. For the identity-period cubic generator and every stated modification preserving its Θ-projective right resolution, bulk-dual.md gives the independent opposite obstruction.
