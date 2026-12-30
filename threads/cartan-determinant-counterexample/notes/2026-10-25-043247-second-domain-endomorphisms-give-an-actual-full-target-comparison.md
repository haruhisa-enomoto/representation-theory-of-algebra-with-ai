# Covering the second domain itself and opposite projective shifts

Date: 2026-10-25T04:32:47+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` proposed the second domain X and its
opposite-shift obstruction. The full evaluator blocks and the first
source are the supplied constructions in the companion criterion.
Status: `proved/agent` over Q, not independently audited or owner-checked.
This is a map-theoretic criterion, not a claim that every second domain
satisfies its hypotheses.

## 1. Source and an ordinary approximation of the domain

Use the notation of [EVALUATOR-LOOPS-AND-SECOND-DOMAIN-RETURNS.md](2026-10-25-043247-second-domain-maps-give-exact-evaluator-loops-and-kernel-returns.md):

```text
0 -> K -> U --q--> W -> 0,
B_D=R semidirect Hom_k(D,K),       E_D=U+D,
G0=R+Z+S2,       G_D=G0+E_D,       H=Hom_(B_D)(G_D,-).
```

Let pi:Q->D be an R-epimorphism with Q in add(G0). Suppose that
every map G0->D and every map W->D lifts pi. No lifting of the
identity of D is assumed. Define the finite-dimensional space

```text
V_pi=End_R(D)/pi Hom_R(D,Q).                            (1)
```

This is used only as a vector-space quotient. No two-sided-ideal
property of its denominator is required. Choose representatives
delta_1,...,delta_s of a basis and set L=ker pi.

Then the following is a full right add(G_D)-approximation:

```text
P:Q+E_D^s->D,
P(z,(u_j,t_j)_j)=pi(z)+sum_j delta_j(t_j).               (2)
```

The G0 maps lift pi by hypothesis. An E_D->D map factors the
inflated quotient W+D. Its W part lifts pi by hypothesis. Its D
part is a linear combination of the delta_j plus a map lifting
through pi, by (1). Those lifts are actual B_D-maps into the
inflated Q. This proves fullness on the entire generator.

If pi is not split, s is positive: otherwise its identity class
would vanish in (1), giving a section D->Q of pi. This is why
one must allow all of (1), rather than assume that the identity
alone spans the needed defect.

## 2. The literal kernel and its represented annihilator

The ordinary vector-space presentation of ker P is

```text
{(z,(u_j,t_j)) : pi(z)+sum_j delta_j(t_j)=0},
```

with evaluation action from each t_j into the corresponding K
inside U_j. It need not split as an inflated B_D-module.

Consider an actual map E_D->ker P. Its component into Q factors
the quotient W+D. Write b:D->Q for its second part. Each of its
components into E_D has the scalar operator lambda_j and a
zero-scalar first row. The second-D part of the kernel equation is

```text
pi b+sum_j lambda_j delta_j=0.
```

Independence in (1) forces every lambda_j=0. Therefore every such
map lands in the annihilator of ker P. Maps from the other,
inflated summands of G_D already do so. This is a natural
identification under precomposition, and the annihilator itself
is literally L+U^s. Consequently (2) gives the exact projective
presentation

```text
0 -> H(L)+H(U)^s -> H(Q)+H(E_D)^s -> H(D) -> 0.          (3)
```

The inclusion sends the L component into Q and the U components
into the first coordinates of the last s evaluator copies. This
is the actual kernel map after Hom, not an inference from dimensions.
Minimality of the Q part is unnecessary and is not asserted.

## 3. A precise return criterion

Suppose in addition that:

* H(D) is nonprojective;
* pi is nonsplit, so s>0;
* there is a full epimorphism P_U->U with P_U in add(G0), whose
  ordinary kernel has D as a direct summand.

Then Gamma_D has infinite global dimension. Indeed, assume finite
projective dimensions and write v=pd H(D)>=1 and u=pd H(U).
The last full sequence has a nonprojective kernel summand H(D),
so u>=v+1>=2. Now (3) has the nonprojective kernel summand H(U),
and its middle term is projective, so v>=u+1. These inequalities
contradict one another.

The argument remains valid when the full presentations are
nonminimal. Only the elementary dimension shift with a nonprojective
kernel is used. It does not identify an ordinary B_D-direct summand
of the whole kernel in Section 2.

## 4. Application inputs needed for D=X

For the fixed source, the ordinary U cover has kernel

```text
X+J_(1-f)+S2^(m-1).                                   (4)
```

Thus setting D=X supplies the required ordinary direct summand in
Section 3. The remaining map inputs are exactly:

```text
every X->U map lifts P_W->U;
q_X:U_X+Z+S2^d->X is full on G0 and W.
```

The second input is the already constructed fixed X approximation.
The first is a new source calculation for the changed domain. If
it is supplied, it proves fullness of the U cover for G_X, because
the other source maps into U already lift. It must not be inferred
solely from finite projective dimension of a coefficient module.

For completeness, H(X) is nonprojective under this generator.
The row X is annihilated by J_c and has nonzero vertex-zero space I.
Every old P_i has nonzero J_c action, while Z and S2 have zero
vertex-zero space. Hence X does not belong to add(G0). Nor can a
represented projective H(E_D) occur in H(X): an isomorphism of a
projective represented functor to H(X) lifts to an actual map from
the corresponding add(G_D) object into X. Any evaluator summand
would have its nonzero K action image in that map's kernel; the
inflated regular R detects this kernel, contradicting injectivity
of the represented isomorphism. Removing evaluator summands leaves
inflated objects, where evaluating on R recovers the ordinary
modules and would put X in add(G0), already excluded.

The same argument shows that q_X is nonsplit: its source belongs
to add(G0), whereas X does not. Therefore the defect space (1) is
nonzero for q_X. No assertion that it is one-dimensional is needed.
Once the stated X->U lifting maps are supplied, Section 3 applies.

## Provenance

Promoted by /root from the frozen constructing proof. Original SHA256: `ade904cb75bd6e0f7b3e512c89ffe7a2fbf86a4385aee9a545e90db45449dcb2`. No independent mathematical audit was performed.
