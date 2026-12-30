# A nonsplit evaluation pushout and an extension-class-independent return

Date: 2026-10-24T20:16:39+09:00
Agent: /root/field_reductions and /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No module search or computation is used.

This note constructs an actual nonsplit coupling between the inflated
extension E and the evaluation image of W*. The resulting module has
the required orientation pair (1,1), and hence gives another basic
negative-unit endomorphism algebra. The coupling nevertheless preserves
an exact two-step return. More generally, this return is independent of
the R-extension class whenever the action map and action quotient are
kept fixed. The obstruction identifies what this particular pushout can
and cannot change; it makes no assertion about arbitrary changes to the
evaluation action.

The pushout construction and its sign are due to `/root/field_reductions`.
The parent and that agent independently identified the projective-lift
formula; the parent contributed the complete two-copy annihilator return.
The shared-root version developed separately by `/root/graded_realization`
has the same source-side vanishing, but is not the action map used here.

## 1. Fixed source data

Use the exterior R, balanced B=R semidirect M, and G16 from the 190733
balanced completion. All modules are right modules. Set

```text
T=Q<x,y>/(x^2,y^2,xy+yx), z=xy,
R0=rad P0, J0=e0 J_R, J1=e1 J_R,
X=rad P2, A0=Q_a=(k,k,k; a=a'=1, b=c=d=0).
```

Here J_R is the square-zero coefficient ideal, and the return products
are bc=z_02(1), bd=z_02(y). Distinguish A0 from the evaluation target

```text
Aev=K_old plus X_root plus X_x plus X_y,
M=Hom_T(X,Aev).
```

The index action on the three X copies is the T/I^2 action: x,y take
the root copy to the two child copies and kill the children. The source
and action maps are the constructing input of
[2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md](2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md).
In its notation put

```text
N_a=X_root plus X_x plus X_y,
N_b=X_b plus Z^2 plus S2^2,
N=N_a plus N_b.
```

Thus dim N=50. There is a specified surjective R-balanced evaluation map

```text
mu:R0 tensor_R M -> N.                           (1)
```

Its two channels are the projections Aev->N_a and
Aev/I Aev->N_b. On a,b and their directed translates,

```text
mu(a,theta)=(q_a(theta_1(1)),0),
mu(b,theta)=(0,q_b([theta_1(1)])),
mu(aa',theta)=(q_a(theta_2(1)),0),
mu(ac,theta)=(q_a(x theta_2(1)),0),
mu(ad,theta)=(q_a(y theta_2(1)),0),
mu(ba',theta)=(0,q_b([theta_2(1)])).
```

The coefficient row J0 acts by zero. The common annihilator of (1) in
R0 is exactly J0. In particular the retained class C* in the b-channel
S2 summand detects b,ba', and the three independent index operations
1,x,y detect a,aa',ac,ad.

## 2. The actual nonsplit pushout

The extension constructed in
[2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md](2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md)
is

```text
0 -> A0^2 -> E -> R0 -> 0.
```

It is the pushout of p=(a,b):P1_p plus P1_q->R0, whose kernel inclusion
kappa:L=J1 plus S2_c plus S2_d->P1^2 is

```text
kappa(z_1j(t))=(-z_1j(xt),z_1j(t)),
kappa(c)=(-z_12(1),c),
kappa(d)=(-z_12(y),d).
```

The defining map f:L->A0^2 sends these three sorts of generators to
epsilon(t)h1_j, h2_2, and zero, respectively.

Embed the first A0 as the coefficient z chain in X_root and the second
as the coefficient z chain in X_b. These are actual monomorphisms:
z lies in the vertex-0 radical of X and is killed on the right by x,y.
Write i:A0^2->N for their sum and phi=i f. Define

```text
W_phi=(N plus P1^2)/{(phi(v),-kappa(v)):v in L}.   (2)
```

There is an actual exact sequence

```text
0 -> N -> W_phi --eta--> R0 -> 0.                (3)
```

It is R-nonsplit. Projecting phi to X_root gives the nonzero map
J1->X_root, z_1j(t)|->epsilon(t)z_j. Every map P1^2->X_root kills the
coefficient vectors kappa(J1), because X_root J_R=0. Hence that
projection does not extend across P1^2, so neither does phi.

For clarity, the second A0 channel alone becomes a coboundary after
embedding in X_b: its c image z and d image zero extend by -y. The
first augmentation channel still proves the claimed nonsplitting.
Thus no claim is made that both components remain independent Ext
classes after pushout.

Give W_phi the B-action

```text
w theta = mu(eta(w),theta),   theta in M,          (4)
```

where the output is inserted in N. Formula (4) is well-defined, and
it defines a right B-module. Indeed mu is R-balanced and right
R-linear, eta is R-linear, N is annihilated by M, and M^2=0. These
identities give both mixed associativity equations and kill every
product of two M-actions. No splitting of (3) is needed.

Surjectivity of mu gives W_phi M=N, so W_phi/W_phi M=R0. Also

```text
ann_M W_phi=eta^(-1)(J0).                        (5)
```

Unlike the whole R-extension, this subextension splits canonically.
The coefficient vectors in the first P1 component give the monic lift

```text
J0 -> W_phi,  z_0j(t) |-> [0,(z_1j(t),0)].        (6)
```

Its composite with eta is the identity coefficient-row identification.
Consequently ann_M W_phi=J0 plus N as actual R-modules. The dimensions
are dim W_phi=68 and dim ann_M W_phi=62.

## 3. The negative-unit orientation survives the twist

Every G16 map into W_phi lands in (5). This is immediate for inflated
sources. For a balanced F_i, an induced map

```text
X_i=F_i/ann_M F_i -> R0/J0
```

can only have image in the b,ba' chain: the a',c equations exclude the
a,aa',ac,ad part. Write its scalar as lambda. Evaluate an element theta
with theta_1(1)=C*, the retained old kernel class in the b-channel S2.
Compatibility would give lambda times that S2 generator.

The projection of N onto this S2 extends to an R-map W_phi->S2: it
kills phi(L), since phi has image in X_root plus X_b, and therefore
extends by zero on the P1^2 presentation in (2). Restricted along
F_i's first U_i, its composite with old U is zero, because old U is
a sum of P0 and P1 and Hom_R(U,S2)=0. The class C*_i comes from old U,
so lambda=0. This is the actual detector argument for the twisted
module, not an assumption that its underlying R-extension splits.

Thus inclusion gives an isomorphism of incoming functors

```text
Hom_B(G16,W_phi)=Hom_B(G16,J0 plus N).            (7)
```

Since N belongs to add G16, its incoming nullvector pairing is zero.
The known J0=J1 pairing is alpha(J0)=1, so alpha(W_phi)=1. Every map
to the inflated targets defining beta factors through W_phi/W_phi M=R0.
Hence beta(W_phi)=beta(R0)=1. The exact Cartan border therefore gives

```text
det C(End_B(G16 plus W_phi))=-1.                 (8)
```

The module is split indecomposable. The map End_B(W_phi)->End_R(R0)
has square-zero kernel: a map in it has image in N and kills N=W_phi M.
Its image is a unital subalgebra of the split local End_R(R0), hence
is local with residue Q; its kernel is nilpotent. The module is distinct
from the inflated summands by its nonzero M-action, and from F_i by
its indecomposable M-quotient R0, or by its dimension. Therefore the
endomorphism algebra in (8) is split basic with seventeen simples.

## 4. Why the corrected kernel is independent of the R-extension

The following calculation applies to any exact R-extension

```text
0 -> N -> W --eta--> R0 -> 0                     (9)
```

with the fixed action (4), not only (2). Let j:P1^2->W be an R-linear
lift of p=(a,b). It exists because P1^2 is R-projective. Consider the
actual B-map

```text
q=(p,eta):P1^2 plus W -> R0,
```

with P1^2 and R0 inflated. Its kernel is R-isomorphic to P1^2 plus N
by

```text
(t,n) |-> (t,-j(t)+n).                           (10)
```

In these coordinates its action is

```text
(t,n)theta=(0,-mu(p(t),theta)).                  (11)
```

The expression has no extension-class term. Negating N removes its
minus sign. Thus, as an actual B-module, ker q depends only on p and
mu. This identifies it with the same module K_mu obtained from the
split R-extension. Since (1) has two separate channels,

```text
K_mu=E_a plus E_b,
E_a=P1 plus N_a,  E_b=P1 plus N_b,               (12)
```

with the respective first and second evaluation actions. In particular
the R-nonsplitting of W cannot by itself couple these two pullback
summands.

The map q is full for G=G16 plus W. All old G16 maps into R0 lift p.
Every W->R0 factors eta and corresponds to an endomorphism of R0. The
radical endomorphisms lift p, while eta supplies the identity. Thus
Hom_B(G,q) is surjective. This establishes an actual projective kernel
over End_B(G), not merely an ordinary R-kernel calculation.

## 5. The whole kernel has a represented coefficient-row return

The exact annihilator of K_mu is

```text
ann_M K_mu=J1^2 plus S2_(qc) plus S2_(qd) plus N. (13)
```

For E_a the independent operators 1,x,y detect e1,a',c,d, so its
annihilator is J1 plus N_a. For E_b the quotient through Aev/I Aev
kills the c,d operations, while e1,a' remain detected by C*. This
gives its annihilator J1 plus S2^2 plus N_b and proves (13).

All maps G->K_mu land in (13). The inflated sources plainly do.
For F_i->E_a, its induced map X_i->P1/J1 is zero: the a' equation
forces the terminal image into the a' line, while c forces the
vertex-1 coefficient to vanish. For F_i->E_b, the quotient by the
annihilator is Z and the possible map is its augmentation scalar.
Evaluation at C*, followed by the R-linear projection E_b->S2_C,
kills this scalar just as in Section 3. These projections exist because
E_a and E_b have the split R-models (12).

Finally a W->K_mu map induces

```text
W/WM=R0 -> K_mu/K_mu M=P1^2.
```

Every R0->P1 has coefficient-row image, by the actual radical map
equations. Therefore the original W map lands in J1^2 plus N, which
is contained in (13), regardless of the extension class in (9).

Writing H=Hom_B(G,-), inclusion in (13) gives the natural equality

```text
H(K_mu)=H(J1)^2 plus H(S2)^2 plus H(N).           (14)
```

Both H(S2) and H(N) are projective, since their modules belong to
add G16. The old full map P0 plus X->J1 remains full after adding W:
every W->J1 factors R0, and every R0->J1 has vertex-0 image zero and
therefore factors X. Its ordinary kernel remains R0. Combining this
with the full q of Section 4 yields

```text
Omega_(End G)^2 H(J1) is stably isomorphic to H(J1)^2.   (15)
```

The module H(J1) is nonprojective. Restriction to the inflated R
summand sends it to the indecomposable R-module J1. No inflated G16
summand is J1; the twelve-dimensional P2 has a different dimension
vector. Restriction of each noninflated projective H(F_i) is its
annihilator, of dimension greater than twelve. Restriction of H(W)
is the 62-dimensional preimage of J0 in (9). None can be J1. Since
each such restriction is nonzero, Krull--Schmidt excludes a projective
decomposition of H(J1).

A nonprojective finite-pd module cannot be a stable summand of its
second syzygy. Equation (15) consequently proves

```text
gldim End_B(G16 plus W)=infinity                 (16)
```

for every R-extension (9) equipped with this fixed evaluation action.
In particular it closes the nonsplit negative-unit module W_phi from
Section 2.

## 6. Exact boundary of the operation

The pushout changes the ordinary R-extension class, and it really does
combine the augmentation relation of E with a nonzero evaluation image.
Its negative orientation is proved through actual maps. Nevertheless,
lifting the fixed projective presentation removes the extension class
from the next kernel formula (11). The action quotient remains R0 and
the two evaluation channels remain those of mu; these are the data
responsible for the return.

Thus changing only the R-extension class cannot repair this source.
A further construction must change the evaluation map, its image or
quotient, or the source family that makes (14) natural. No assertion is
made that any such change exists or retains negative orientation.

This file is scratch evidence. No canonical state or Git operation is
part of the construction.
