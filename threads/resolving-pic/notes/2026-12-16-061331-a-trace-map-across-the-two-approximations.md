# A trace map across the two approximations

Date: 2026-12-16T06:13:31+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ with basic finite-dimensional A and a complete hereditary pair
(C,V) on finite left modules, with basic core T. Put h=(|T|−s(A))/2,
c=rank of the ordinary dimension vectors of the T-summands, and d=rank of
the ordinary Cartan matrix C_A. Write D for vector-space duality.

Choose [exact special approximations](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    0 → G → F → Id → 0,         0 → Id → E → H → 0

with F,H valued in C and G,E in V. Write ε:F→Id, η:Id→E and π:E→H
for the indicated arrows. Identify exact functors with their tensor
bimodules, with composition denoted by juxtaposition. Consider

    a:G → F → F E,             b:F E → E → H,                    (1)

using Fη and εE. The composite b a is zero.

For a bimodule L write Tr L=L/[A,L] and Z L for its central vectors.
There is a natural map

    N_L: Tr L → Z(L DA),       [x] ↦ Σ_j a_j x ⊗ a_j*,

using a basis of A and its dual. Call an external bimodule a sum of
M ⊗ₖ e_i A with M a left module and e_i primitive vertex idempotents.
For W=F E the map N_W is invertible. The trace map

    Π : Z(G DA) → Z(W DA) → Tr W → Tr H                          (2)
          Z(a DA)      N_W⁻¹    Tr b

has rank **h+d−c**. When C_A is nonsingular this is h.

There is a single class q of A-linear maps G DA→H modulo commutators
with the right A-actions which gives (2) by precomposition with
A→G DA. The class has a representative factoring through add T. It
vanishes on forgetting left A-linearity, and more generally under
every additive ℂ-linear vector-space-valued test exact on C or on V.
For a normalized counterexample the class must survive before any
of these tests, even on precomposition with the indicated bimodule
maps. The results used below from other notes are at proved/agent level.

## Computation of the rank

The formula for N_L is independent of basis. Centrality and the
commutator relation follow by transposing left and right multiplication
on A against DA. For M ⊗ₖ e_i A it identifies e_i M with
Z(M ⊗ₖ e_i DA). Indeed the latter consists of the left-linear maps
A e_i→M under the ordinary tensor–Hom identification, and evaluation
at e_i gives the inverse.

For general L its rank is dim L_L(DA) in the
[character notation](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md).
In detail, every linear functional r on L DA gives the A-map
f:L DA→DA with f(v)(a)=r(a v), and every such map arises this way.
The pairing of r with N_L([x]) is the trace on DA of
φ ↦ f(x⊗φ), by evaluating on the dual basis. In particular rank N_A=d.
Indeed these last characters are traces on DA of the action of x
composed with an A-endomorphism. Decomposing that endomorphism into
generalized eigenspaces gives combinations of ordinary characters of
injective summands, and projection to each summand realizes its
character. Their rank is d.

Both W and G H are external with all M in add T. Indeed F takes V
into add T and G takes C into add T by the special sequences. Apply
the rigidity argument for exact functors with core values from the
exact approximation note. The map ρ=εE:W→E has kernel G E, with a
split bimodule sequence

    0 → G → G E → G H → 0.

For the splitting, Ext¹ over Aᵉ from M ⊗ₖ e_i A to G equals
Ext¹_A(M,G e_i)=0 by resolving M. The inclusion of G in W here
is a by naturality. All these short exact sequences split on the
right by right projectivity, so they remain exact after tensoring
with DA.

The preimage of ker N_E under Tr ρ is carried by N_W onto
Z((G E) DA), by naturality and left exactness of Z. The summand from
G H contributes zero under Tr b after inversion by N_W, since N
is invertible on that external summand and b kills it. As Tr ρ is
onto, this proves

    im Π = (Tr π)(ker N_E).

Now ker(Tr π)=im(Tr η), whose image under N_E has dimension d.
Indeed on this subspace N_E is computed from N_A by the injection
η DA. Right exactness of Tr gives

    rank Π = dim Tr H − dim L_E(DA) + d
           = dim L_E(T) − c − dim L_E(DA) + d
           = h + d − c.

The last two steps use the
[Hochschild dimension](2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md)
and the character comparison cited above, which also give c=s(A)
when C_A is nonsingular.

## A class before forgetting linearity

For bimodules R,S give Hom_A(R,S) its A-bimodule structure by
precomposition with right multiplication on R for the left action,
and right multiplication on S for the right action. Let

    W = ⊕_i M_i ⊗ₖ e_i A,        P_i=A e_i,        I_i=DA e_i.

By the two ordinary tensor adjunctions a and b in (1) correspond to

    u_i : G I_i → M_i,           v_i : M_i → H P_i.

In fact u_i is obtained from a DA on G I_i by evaluation of the
i-th DA factor at e_i, and v_i evaluates b on M_i ⊗ e_i. Define

    q = [Σ_i v_i u_i]    in Tr Hom_A(G DA,H),

using the diagonal blocks and zero elsewhere. For any z in Z(G DA)
write z also for the bimodule map A→G DA taking 1 to z. Then

    Π(z) = [Σ_i v_i u_i z(e_i)].

This is precisely precomposition with z followed by evaluation at 1.
It follows by the explicit inverse to N_W. In particular q suffices
to compute Π without having to identify any character spaces.

## Vanishing after additive tests

Let L:mod A→mod ℂ be an additive ℂ-linear functor to finite vector
spaces. It sends q to a class in

    Tr Hom_ℂ(L(G DA),L(H)) = L(H) ⊗_A D L(G DA).

We show this class is zero if L G or L H is exact. This covers every
test exact on V or on C, respectively. The same vanishing holds
with a further postcomposition by a natural map from the test on
the target to any other additive test.

First suppose L G exact. Then L(G DA) identifies with
L(G) ⊗_A DA and L(G) is projective on the right. Thus the displayed
tensor identifies with

    Hom_(A^op)(L(G),L(H)).

Under this isomorphism the sum of the tested diagonal blocks gives
the composite L(b) L(a) evaluated at A. Indeed L(W) is the sum of
L(M_i) ⊗ₖ e_i A. The map to it from L(G) is given by the dual-basis
adjoints of L(u_i), and the map out is given by L(v_i). Here one
uses the standard comparison L(G) ⊗_A X→L(G X), an isomorphism by
exactness of L G, and its naturality for the map into L W.
So the composite is zero.

If L H is exact, L(H) is right projective, so the same tensor
identifies instead with

    Hom_(A^op)(L(G DA), L(H) ⊗_A DA).

This time the tested blocks give the composite evaluated at DA.
The first map into the sum of L(M_i) ⊗ₖ e_i DA has components
given by L(u_i) by evaluation at e_i. The second is L(b) at A
tensored with DA, by exactness of L H and naturality. Again the
composite is zero. In both computations the identifications for a
right projective follow by checking e_i A and taking sums.

In particular the forgetful test kills q. The class also maps to
zero under every covariant Hom from a C-object and every dual Hom
into a V-object. Importantly, each conclusion is in the commutator
quotient after applying the test. It supplies no general injectivity
on the original commutator quotient.

## Canonical implications

By the [normalization](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md),
vanishing of (2) for nonsingular-Cartan bases suffices for resolving
PIC over ℂ. It would suffice to separate just the indicated class q
by the additive tests in those cases. No separation theorem or
unconditional count is obtained.
