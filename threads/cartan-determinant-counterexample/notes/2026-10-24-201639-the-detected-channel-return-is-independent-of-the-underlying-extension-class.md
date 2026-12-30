# The detected-channel return is independent of the underlying extension class

Date: 2026-10-24T20:16:39+09:00
Agent: /root
The projective-lift mechanism is joint development with
`/root/field_reductions`; its fixed-action construction is recorded in
`2026-10-24-201639-a-nonsplit-evaluation-pushout-has-an-extension-class-independent-return.md`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation is used.

This extends the detected-channel theorem in
`2026-10-24-194142-a-detected-first-action-channel-forces-a-coefficient-row-return.md`. Its balanced B,
G16, actual R0=rad P0 presentation, and source-map calculations are
constructing inputs. The larger statement permits arbitrary underlying
R-extension classes, not only induced-image quotients.

## 1. The action and the arbitrary extension

Let q:A->N_a and t:A/IA->N_b be arbitrary right-R quotient maps.
The induced tensor description gives the actual surjection

    mu:R0 tensor_R M=A_a plus (A/IA)_b -> N_a plus N_b=N.

Suppose q, q L_x, q L_y are linearly independent over Q as maps A->N_a.
For any ordinary R-extension

    0->N --i--> W --pi--> R0->0,                  (1)

define its B-action by w m=i(mu(pi(w) tensor m)). This is associative:
mu is balanced and right-R linear, and its values lie in N, on which
the new ideal acts by zero. Surjectivity gives WM=N and W/WM=R0.
The assertion is

    gldim End_B(G16 plus W)=infinity              (2)

for every extension class in (1).

## 2. The projective lift removes the extension class from the next kernel

The old full map P0 plus X->J1 stays full: any W map into its inflated
target factors through R0, and every R0->J1 has image in X. Its kernel
is R0. The other old cover p:P1²->R0 has exactly one new-source defect,
represented by pi, because Hom_B(W,D)=Hom_R(R0,D) for all inflated D.
Thus (p,pi):P1² plus W->R0 is a full approximation.

Choose an R-lift ell:P1²->W of p, which exists by R-projectivity. Its
kernel is R-isomorphic to P1² plus N through

    (v,n) |-> (v,i(n)-ell(v)).

In these coordinates its exact M-action is

    (v,n)m=(0,-mu(p(v) tensor m)).                (3)

In particular the extension class of (1) does not occur in the actual
kernel's B-action. Negating N identifies (3) with the induced split-case
kernel. It splits into the two channel modules E_a(q) plus E_b(t), with
underlying R-modules P1 plus N_a and P1 plus N_b.

The linear independence assumption gives

    ann_M E_a(q)=J1 plus N_a,
    E_a(q)/ann_M E_a(q)=P1/J1.                    (4)

As in the constructing detected-channel proof, every balanced F_i map
into E_a(q) has zero operator quotient, because every X_i->P1/J1 is
zero. Inflated sources plainly land in its annihilator. A map W->E_a(q)
induces R0->P1 on M-quotients, and every such map has coefficient-row
image. It too lands in (4). Hence for H=Hom_B(G16 plus W,-),

    H(E_a(q))=H(J1) plus H(N_a).                  (5)

The two full approximations imply

    Omega² H(J1) is stably isomorphic to
      H(J1) plus H(N_a) plus H(E_b(t)).           (6)

## 3. Nonprojectivity without an R-splitting

The quotient R0 is split indecomposable. The same is true of W: any
decomposition induces one of R0, and a summand with zero M-quotient
equals its M-product and vanishes since M²=0. The endomorphism map
to End_R(R0) has square-zero kernel and local image with residue Q.
The quotient R0 also distinguishes W from the old F_i, whose M-quotients
have the specified nontrivial decompositions.

The annihilator of W contains pi^(-1)(J0). Indeed the coefficient row
J0 annihilates M in R0 tensor M. This preimage has dimension
12+dim N>12; its R-sequence need not split, and no splitting is used.
Restricting a putative projective decomposition of H(J1) to the old
inflated R therefore rules out the W-projective by dimension. The same
dimension argument rules out all F_i-projectives, and the remaining
inflated sources do not include the indecomposable J1. Thus H(J1) is
nonprojective. Equation (6) forces infinite projective dimension and
proves (2).

The result strengthens the earlier quotient theorem. Changing the
underlying R-extension class while keeping these two action channels
and their detection condition cannot remove the coefficient-row return.
