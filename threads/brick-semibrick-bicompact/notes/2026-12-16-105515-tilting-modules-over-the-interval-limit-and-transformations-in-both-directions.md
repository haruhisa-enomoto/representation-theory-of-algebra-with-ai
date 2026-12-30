# Tilting modules over the interval limit and transformations in both directions

Date: 2026-12-16T10:55:15+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the notation of [Claim 118](2026-12-16-104516-maps-through-every-interval-and-their-limiting-dimension.md)
over an algebraically closed field. In particular B is the
minimum model, R the original interval limit and 𝒳 the core
in B-Mod. Work near the separator θ with g upper and l lower
in the strict sectors as there. Use finite-dimensional k-duality
D in the definitions

    Q_g = R⊗_B M_g,             V_l = D N_l ⊗_B R.

The first module is on the left and the second on the right.
No escape hypothesis is made.

## Induction

The induced resolutions are projective resolutions of length at
most one. We have

    Q_g ∈ t^⊥,               V_l ∈ (D f)^⊥ on the right,
    Q_g ≅ R⊗_B fM_g,        Torᵢᴿ(V_l,Q_g)=0 for all i>0.            (1)

Consequently Q_g is precisely C_g of Claim 118, and the formula

    d_𝒳(l,g) = rank( D N_l ⊗_B M_g → D N_l ⊗_B R ⊗_B M_g )           (2)

also holds in the stationary case. Inserting the unit is extension
on maps U_l→U_g[1] in perfect complexes, under the resolution
identifications. Here U_x is the presilting of class x.

For full chambers Q_g,V_l are classical tilting modules over R
on their respective sides. Under escape they are finite projective
generators. Under stabilization neither has any nonzero projective
summand when the directions are sufficiently close to θ.

### Proof

Take the cofinal intervals of the
[trace calculation](2026-12-16-104326-recovering-the-interval-limit-from-all-modules-at-the-cut.md),
writing S_i for their algebras of operators and T=M_{u_i} for
an upper tilting generator, with V_i=Fac T and lower class L_i.
We use the
[tilting description](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md#a-quotient-between-two-tilting-equivalences)
of the interval. In particular

    S_i⊗ᴸ_B T ≅ f_{L_i} T

concentrated in degree zero. Indeed the functor on perfect complexes
computed there sends T to that module, and agrees on the old
projectives and maps between them with extension to S_i. Apply
it to the triangle of the projective resolution of T.

For fixed g and all sufficiently late i there is a coresolution

    0 → M_g → T₀ → T₁ → 0,                  T₀,T₁∈add T.

In fact N_g∈V_i^⊥ eventually, so Ext¹(M_g,V_i)=0. Take a universal
extension by copies of T as quotient, choosing enough components
to make Hom(T,T₁)→Ext¹(T,M_g) onto. The middle term belongs to
V_i by tilting and is Ext-projective there. Such objects are in
add T by the right approximation with kernel in V_i. Thus
Tor₁ᴮ(S_i,M_g)=0 and S_i⊗_B M_g embeds into a sum of f_{L_i} T.
In particular it belongs to L_i^⊥. The same argument applies
to ordinary projectives in place of M_g. Passing to the filtered
colimit gives the first assertion and Q_g∈t^⊥, since each finite
T'∈t is eventually in L_i. Apply the opposite argument to V_l.

It follows that M_g→Q_g kills tM_g, proving the isomorphism in
(1) by right exactness. The resolution of V_l uses the dual of
the injective coresolution of N_l. Tensor over R with Q_g to get

    Tor₁ᴿ(V_l,Q_g) = Hom_B(M_l,Q_g) = 0

by the same pairing, since M_l∈t. This also identifies the
degree-zero tensor with the indicated shifted Hom over R. Apply
(1) of Claim 118 and tensor duality to obtain (2).

For a full chamber Q_g lies in Gen M_g as a B-module. The image of
M_g does, and the quotient is in lim→ t since R/B belongs to that class on the
left and (R/B)⊗_B M_g is a quotient of a finite sum of copies of R/B.
Use the class Ext¹(M_g,−)=0, which contains lim→ t and is closed
under quotients and extensions. Equivalently on any fixed full
upper chamber apply its tilting torsion pair. Thus

    Ext¹_R(Q_g,Q_g) = Ext¹_B(M_g,Q_g)=0.

For full chambers the usual coresolution of B by add M_g stays
exact under extension of scalars by the Tor vanishing. This proves
tilting, and the assertion about generation as a
B-module used above follows also by applying Hom(−,Q_g) to that
coresolution before extension. For a face one may use a full
completion in the upper sector for generation by the completion.
Only full chambers will be used for statements about Gen M_g.

Under escape Hom_B(R,N_g)=0 so Ext¹_R(Q_g,R)=0 and the resolution
splits. Under stabilization write A=im(R→F), a finite stage by
Claim 95. For g sufficiently close in direction, A⊗_B U_g is
presilting and resolves A⊗_B M_g by the stage comparison of
[Claim 101](2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.md).
This last module has no nonzero projective summand. Indeed in
the old projective basis the class g evaluates strictly negatively
on the restriction of each indecomposable projective P of A, since
P∈f and the list is finite. If P were a summand then this value
would equal hom_A(A⊗_B M_g,P)>0 by presilting. Every nonzero
finite projective summand over R survives extension to A since
ker(R→A) is nilpotent. This proves the assertion for Q_g and
duality gives the one for V_l.

## Natural transformations

On 𝒳 take the two functors to vector spaces in Claim 102,

    H_g(Z)=Hom_B(M_g,Z)=Hom_R(Q_g,Z),
    E_l(Z)=D N_l⊗_B Z=V_l⊗_R Z.

The second expression extends the finite-label functor to
infinite modules using tensor. Then

    Nat(H_g,E_l) ≅ V_l⊗_R Q_g,
    Nat(E_l,H_g) ≅ Hom_R(Q_g,V_l^*),                              (3)

where V_l^*=Hom_{Rᵒᵖ}(V_l,R). The first sends v⊗q to the operation
a↦v⊗a(q). The second assigns to a map d the operation

    v⊗z ↦ (q ↦ d(q)(v) z).

For the first assertion take the embedding Q_g→Z with quotient
Z' in 𝒳 supplied by (6) of the trace calculation and (1) here.
These maps are R-linear by the same trace calculation, since
the targets are in t^⊥. Tensoring this sequence with V_l stays
exact because Hom_B(M_l,Z')=0. Thus applying a natural
transformation at this embedding gives the image of a unique
element of V_l⊗_R Q_g. For any other map to an object of 𝒳,
take the graph together with the embedding, as in the proof of
(7) there. The quotient is again in 𝒳, so the same assertion
for the graph proves the formula on every map.

For the other assertion, at a fixed q and v use evaluation on
v⊗z followed by evaluation at q. This is a natural linear
operator on the underlying vector spaces on 𝒳, hence a unique
element of R by Claim 118. Linearity over R in q and right
linearity in v follow from the action, since 𝒳 detects elements
of R. Conversely the displayed prescription is well-defined by
balancing. This proves (3).

## Canonical implications

In Claim 118 the full tensor formula now holds unconditionally.
The projected space of arrows from the original algebra in (2)
is a finite-dimensional subspace of the first space in (3).
