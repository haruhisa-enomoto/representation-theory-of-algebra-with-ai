# A six-dimensional canonical rigid top with nonzero second self-Ext

Date: 2026-09-10T18:41:36+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; full independent proof audits by /root and /root/fresh_arc_route
Scope: every field, including characteristic two; actual canonical DA construction

Let A=kQ/(ba), where the arrows are

    a:1→2,    b:2→3,    c:1→3.

Products are composed RIGHT TO LEFT: ba means first a and then b.
LEFT A-modules are therefore covariant quiver representations.
The relation says that the composition along 1→2→3 is zero.
The basis of A is e₁,e₂,e₃,a,b,c, so dim_k A=6.

Put T=DA, U=RHom_right-A(T,A), U₁=H¹U, and
V=Ext_right-A²(T,A), with its TARGET-LEFT action. The actual
canonical modules satisfy

    V≅N²,       U₁≅N⊕L⊕P₁,
    Ext_A¹(V,V)=0,     Ext_A²(V,V)≅Mat₂(k)≠0,
    Hom_A(U₁,V)≅k⁴,                                     (1)

where N=(k,0,k) has c=id, L=(k,k,0) has a=id, and P₁=Ae₁.
The identification Ext_A²(V,V)≅Mat₂(k) is an identification of
k-vector spaces, not an assertion of an algebra structure on Ext².
The direct-sum identifications in (1) concern LEFT modules;
they do not discard or replace the actual canonical right action
on the bimodule V when a tensor involving V is considered.

The algebra has global dimension two and its canonical localization
R is zero. Thus this disproves universal vanishing of
Hom_A(H¹U,V), even with the full DA construction. It does not
decide a proposed vanishing restricted to R≠0.

## 1. The projective and injective modules

The indecomposable LEFT projectives and injectives are

    P₁=Ae₁: (k,k,k),   a=id, c=id, b=0,
    P₂=Ae₂: (0,k,k),   b=id,
    P₃=Ae₃: (0,0,k),

    I₁=D(e₁A): (k,0,0),
    I₂=D(e₂A): (k,k,0), a=id,
    I₃=D(e₃A): (k,k,k), b=id, c=id, a=0.

Their projective path bases are

    P₁=(e₁,a,c),       P₂=(e₂,b),       P₃=(e₃).

Write r_a:P₂→P₁, r_b:P₃→P₂ and r_c:P₃→P₁ for RIGHT
multiplication by the indicated arrow. Thus r_a has image the
simple S₂ in P₁ and kernel r_b(P₃); both r_b and r_c are
monomorphisms. Composition satisfies r_a r_b=0.

On injectives use the maps

    α:I₂→I₁,  projection at vertex 1,
    β:I₃→I₂,  identity at vertex 2 and zero elsewhere,
    γ:I₃→I₁,  projection at vertex 1.

All are morphisms of the displayed representations, and αβ=0.

The left simples have projective resolutions

    0→P₃ --(r_b,0)--> P₂⊕P₃ --(r_a,r_c)--> P₁→S₁→0,
    0→P₃ --r_b--> P₂→S₂→0,
    S₃=P₃.

They prove global dimension at most two. The first resolution
is minimal and has nonzero last term, so pd S₁=2 and global
dimension is exactly two. The usual equality of finite left
and right global dimensions also follows here directly by the
anti-isomorphism swapping vertices 1 and 3, swapping a with b,
and fixing c, while reversing products.

## 2. The actual minimal injective cores of the left projectives

The following are exact minimal injective coresolutions:

    0→P₁→I₂⊕I₃
       --[[-α,γ],[0,β]]--> I₁⊕I₂
       --(0,α)--> I₁→0,                                 (2)

    0→P₂→I₃ --γ--> I₁→0,                                (3)

    0→P₃→I₃ --(γ,β)--> I₁⊕I₂
       --(0,α)--> I₁→0.                                 (4)

For (2), the embedding at vertex 1 is the diagonal k→k²,
at vertex 2 it is x↦(x,0), and at vertex 3 it is the identity
into the I₃ summand. Its cokernel is S₁⊕S₂, embedded as the
socle of I₁⊕I₂. The latter quotient is S₁=I₁, giving exactness.

For (3), embed P₂ by the identities at vertices 2 and 3; its
quotient in I₃ is S₁. For (4), embed P₃ as the socle of I₃;
its quotient is S₁⊕S₂, with the same next essential embedding
as in (2). Every displayed embedding into an injective contains
the entire socle of that injective, so it is essential. These
are therefore minimal injective coresolutions over every field.

Their direct sum is the actual minimal injective resolution of
_A A. Its nonzero degree-two term proves id(_A A)=2. Dualizing
gives a finite RIGHT projective resolution of T=DA of length
two, with no inferred change of module side.

## 3. The actual projective complex U

Applying the ordinary dual Hom_right-A(−,A) to that right
resolution gives U. Equivalently, finite k-duality identifies
this operation termwise with Hom_left-A(T,−) on (2)–(4).

For each i there is the natural LEFT-module identification

    Hom_left-A(DA,I_i)
       ≅ Hom_right-A(e_iA,A)=Ae_i=P_i.

The left action here is induced by the right action on DA;
under k-duality it is exactly the target-left action on U.
The injective maps α,β,γ induce r_a,r_b,r_c, respectively.
For example a map between the right projectives e_iA induced
by left multiplication by a path becomes right multiplication
by that path after applying Hom_right-A(−,A).

Thus U is the direct sum of these complexes in degrees 0,1,2:

    C₁: P₂⊕P₃
         --[[-r_a,r_c],[0,r_b]]--> P₁⊕P₂
         --(0,r_a)--> P₁,

    C₂: P₃ --r_c--> P₁ →0,

    C₃: P₃ --(r_c,r_b)--> P₁⊕P₂
         --(0,r_a)--> P₁.                                (5)

This determines the actual cohomology modules with the correct
left action. It is not a choice of an unrelated rigid complex.

Set

    N=P₁/r_a(P₂)=(k,0,k), c=id,
    L=P₁/r_c(P₃)=(k,k,0), a=id.

Both C₁ and C₃ have second cohomology N, while C₂ has none.
Hence V=N².

For the first cohomology of C₃, identify the kernel of its last
map with P₁⊕P₃, using r_b(P₃)=ker r_a. Its incoming image
is the graph (r_c,id) of r_c. The quotient is P₁, via
(x,z)↦x−r_c(z). In C₁ there is additionally the image
(-r_a,0), so the same quotient becomes P₁/r_a(P₂)=N.
Finally H¹C₂=coker r_c=L. This proves

    U₁=N⊕L⊕P₁.                                         (6)

One may also read H⁰U=P₃ from (5). The minus signs and graph
quotients used above are valid in characteristic two as well.

## 4. The nonzero actual self-Ext

The module N has the minimal projective resolution

    0→P₃ --r_b--> P₂ --r_a--> P₁→N→0.                    (7)

Applying Hom_left-A(−,N) uses

    Hom(P₁,N)=N₁=k,
    Hom(P₂,N)=N₂=0,
    Hom(P₃,N)=N₃=k.

Therefore

    End_A(N)=k,       Ext_A¹(N,N)=0,
    Ext_A²(N,N)=k,    Ext_A^i(N,N)=0 for i>2.

Additivity and V=N² prove the self-Ext assertions in (1).
In particular the actual canonical V is rigid but is not
self-orthogonal.

The right side of the universal formula is equally explicit.
One has Hom(N,N)=k, Hom(P₁,N)=k, and Hom(L,N)=0. For the
last assertion, a map L→N must be zero at vertex 1 because
L has c=0 and N has c=id, and the other components are then
zero. Using (6) gives

    Hom_A(U₁,V)=Hom_A(N⊕L⊕P₁,N²)≅k⁴.

Thus the nonzero term in Ext²(V,V)=Hom(U₁,V) survives in the
actual finite DA resolution. It is not an artifact of replacing
U by an arbitrary complex or of dropping its lower cohomology.

## 5. The localization and what this countertest decides

Finite global dimension makes every right projective have finite
injective dimension. Consequently A_A belongs to thick(DA_A),
and thick(DA_A)=per(A). The actual canonical DA localization
therefore has R=0. In particular its positive top is

    Q=H¹R=V⊗_A DA=0.

This is an assertion about the actual bimodule V, obtained from
its canonical localization. It does not attempt to compute the
tensor using only the LEFT decomposition V=N².

Accordingly the universally represented defect functor
Hom_left-A(Q,−) is zero in this example. Even its value at V
vanishes, although Ext_A²(V,V)≠0. The surviving self-Ext is not
a surviving second-syzygy reflexivity defect.

The example rules out forcing Hom_A(H¹U,V)=0 from finite left
self-injective dimension and the actual DA coupling alone. It
does not rule out an additional implication confined to a
nonzero canonical localization. No GSC counterexample, smaller
algebra descent, or classical resolution is claimed.

## Canonical implications

This is an all-field counterexample to strengthening the rigidity
in claim 112 to universal full self-orthogonality of the actual V.
The lead checked all projective and injective maps, the canonical
left action on U, both cohomology decompositions, and the complete
self-Ext calculation. The ARC agent independently checked all five sections at
2026-09-10T18:41:15+09:00. The argument is symbolic; it uses no
bounded algebra computation. The nonzero-localization case remains open.
