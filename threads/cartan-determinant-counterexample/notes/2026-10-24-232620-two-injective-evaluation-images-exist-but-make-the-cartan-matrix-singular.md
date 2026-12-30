# Two disjoint evaluation images exist, but this successor has singular Cartan matrix

Date: 2026-10-24T23:26:20+09:00
Agent: /root/graded_realization

The independent-image replacement was proposed by /root, who also identified its incoming-pairing change. This note constructs the actual module and proves split-localness.
Status: `proved/agent`, over Q, not independently audited or
owner-checked. No computation or source search is used.

This construction replaces W42; it does not retain W42 as another
generator summand. It uses the same evaluation bimodule and the same
one-appended-N coefficient objects. The two new action images are
disjoint copies of N in the replacement module.

## 1. Fixed source and the two quotient maps

Use the W42 source in
[`2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md`](2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md).
Write it as W0. Its action image is an embedded N_p isomorphic to the
twelve-dimensional N. The ambient algebra is

```text
B=R semidirect (M plus L),
L=dual_k(Z) tensor_k N=Hom_k(Z,N),
M^2=L^2=ML=LM=0.                                    (1)
```

The old W0 action on L is the p evaluation only. The quotient
W0/N_p is the inflated Etrunc plus V5. The actual R-epimorphism
eta:W0->R0 sends p to a, q to b and the kernel vectors to zero.

There are independent R-maps

```text
sigma_p,sigma_q:W0 -> R0 -> Z,
sigma_p(p)=z1, sigma_p(q)=0,
sigma_q(p)=0,  sigma_q(q)=z1.                        (2)
```

Both kill N_p. The maps R0->Z send a and b independently to the
top of Z; their a' images give the terminal vector. All coefficient
products and c,d products map zero. The pair in (2) is onto Z^2.

## 2. The actual replacement module

Let N_q be another inflated copy of N and put

```text
Wdagger=W0 plus N_q as R-modules.                    (3)
```

Its dimension is 54. Keep the old M action on W0 and make M zero
on N_q. Extend both sigma maps by zero on N_q. Define the new L
action, for theta in Hom_k(Z,N), by

```text
w theta = n_p(theta(sigma_p(w)))
          + n_q(theta(sigma_q(w))),                 (4)
```

where n_p,n_q are the two actual inclusions of N.

This is a right B-module. R-balancing follows from R-linearity of
sigma_p,sigma_q and the evaluation bimodule structure: left R on L
is precomposition and right R is postmultiplication. The old M image
lies in N_p, and both sigma maps kill both N copies. Hence
(WM)L=0 and L^2 acts zero. Conversely the two N copies are killed
by M, so (WL)M=0. These are exactly the mixed-product conditions in
(1).

The two L-image copies are independent and full. Evaluate at p or q
and vary theta(z1) arbitrarily. Thus

```text
Wdagger L=N_p plus N_q,
Wdagger(M plus L)=N_p plus N_q,
Wdagger/(N_p plus N_q)=Etrunc plus V5.                (5)
```

The original qJ=p(xt)+h1 relation does not identify the two images.
The coefficient ideal acts trivially on the left of L, so this
relation forces h1 L=0, which (4) satisfies. Likewise qc and qd
force the corresponding h2 products to vanish because cL=dL=0.
The entire identity chain Qa has zero tensor product with L:
Hom_R(Qa,Z)=0. Thus the h2 vanishing is compatible at every vertex,
not just on its terminal vector. The new V5 channel is also set to
zero in (2). There is no tensor relation equating the p and q
augmentation-chain maps.

## 3. Both actual coefficient intertwiners have injective image maps

Keep each coefficient object F_i=F_i_old plus N with exactly one
appended N. Let r_p:F3->W0 and r_q:F3->W0 be the actual p and q
operators of the W42 source. Their appended-N maps are respectively
the identity into N_p and zero. Their quotient maps satisfy

```text
sigma_p r_p=pi_3 rho_3,   sigma_q r_p=0,
sigma_p r_q=0,           sigma_q r_q=pi_3 rho_3.       (6)
```

The first and second old-coordinate formulas are unchanged. Define

```text
r_p^dagger=(r_p,0),
r_q^dagger=(r_q, identity from appended N to N_q).    (7)
```

They are actual B-maps. Old-M compatibility is inherited; old M
never has an appended-N output in the source. New-L compatibility
is exactly (4) and (6). Therefore their maps on the single appended
source copy are the two injections

```text
N -> N_p,       N -> N_q,                            (8)
```

with disjoint images. The F4 maps are their composites with the
existing quotient to F3. The old ha operators, which have both
sigma values zero, retain their zero appended-image maps. This
establishes the requested independent-image mechanism on actual
modules rather than on a numerical Hom table.

## 4. The annihilator change

Let V0=ann_(M+L) W0. The exact W42 annihilator has no q or qa'
augmentation-chain component, so sigma_q(V0)=0. A vector w+n in
(3) is annihilated precisely when old M kills w and both sigma
values of w are zero. The old annihilator condition already imposes
old-M annihilation and sigma_p=0, and on that subspace sigma_q=0.
Consequently

```text
ann Wdagger=V0 plus N_q.                             (9)
```

In particular the additional annihilator contribution is the whole
N module, even though N_q is not a B-direct summand of Wdagger.

## 5. Basicness is not lost

We prove that Wdagger remains split indecomposable. Write an
R-endomorphism in blocks for (3):

```text
f=[[a,b],[c,d]].                                     (10)
```

L-compatibility first implies that sigma a factors the onto map
sigma=(sigma_p,sigma_q):W0->Z^2. Since End_R(Z)=k, write the induced
map as a scalar two-by-two matrix. Comparing the two image copies
in (4), for all evaluation maps theta, gives

```text
a n_p=alpha n_p,       b=beta n_p,
c n_p=gamma id_N,      d=delta id_N,                  (11)
```

and the same scalar matrix acts on sigma a. These equalities follow
by evaluating separately on the p and q preimages of z1 and varying
theta freely.

Now a preserves N_p. Hence eta a factors W0/N_p=Etrunc plus V5.
The exact source-to-R0 calculation in
[`2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md`](2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md),
Section 2, says that such a map is a scalar multiple of eta plus
a coefficient-valued map. The latter is killed by both maps R0->Z.
Therefore

```text
sigma_p a=lambda sigma_p,
sigma_q a=lambda sigma_q.                           (12)
```

Thus alpha=delta=lambda and beta=gamma=0. In particular b=0,
d=lambda id_N and c kills N_p. Old-M compatibility together with
(11)--(12) says precisely that a is an endomorphism of the old
B-module W0. Conversely every such a and every R-map
c:W0/N_p->N define an endomorphism (10) with these blocks. We have
the exact algebra description

```text
End_B(Wdagger)=
 { [[a,0],[c,lambda(a)id_N]] :
      a in End_B(W0), c in Hom_R(W0/N_p,N) }.          (13)
```

The off-diagonal c ideal is square-zero. End_B(W0) is local with
residue k by the constructing source theorem; its residue character
is lambda, since the identity has lambda=1 and the augmentation-chain
character is a unital map to k. Formula (13) is therefore local with
the same residue field. This proves split indecomposability.

The retained host is basic, and Wdagger has nonzero evaluation action
and dimension 54. It is distinct from all inflated summands and from
the retained coefficient objects, whose dimensions are at least 68.
Replacing W0 by Wdagger thus gives an actual basic seventeen-object
generator. The following singular determinant is not an artifact of
using a redundant source list.

## 6. The exact sign boundary for this successor

The current host pairing is the constructing input in
[`2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md`](2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md),
Section 2. In its fixed sixteen-object order the left nullvector is

```text
l=(1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2).
```

In particular it has zero weights on all coefficient objects. Its
pairing with the actual incoming Hom column of N is -1. The old W42
incoming pairing is 1.

For an inflated source Y, the new annihilator formula gives

```text
Hom_B(Y,Wdagger)=Hom_B(Y,W0) plus Hom_R(Y,N).          (14)
```

Since l is supported on precisely these inflated sources, no
uncomputed coefficient-source Hom dimension is involved. Equations
(9) and (14) give the exact new incoming pairing

```text
alpha(Wdagger)=alpha(W0)+l u_N=1-1=0.                (15)
```

The host has corank one. Its bordered determinant consequently
vanishes, independent of the outgoing row or the new diagonal entry.
By Section 5 this is the actual basic Cartan matrix of the replacement
endomorphism algebra:

```text
det C_End(G16 plus Wdagger)=0.                       (16)
```

Thus the independent-image construction is genuinely implementable,
and it removes the old zero q-image premise. This particular direct
image extension simultaneously adds the annihilator contribution
which makes its Cartan determinant zero. It supplies a precise
construction and sign boundary, not a negative-unit counterexample
or a claimed homological termination argument.
