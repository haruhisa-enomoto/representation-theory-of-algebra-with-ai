# A finite-global-dimension coefficient with one socle map and zero self-Euler value

Date: 2026-10-25T00:44:05+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Constructing attribution: `/root/geometric_orientation`.
The one-point extension was proposed by `/root`; its general transformation
is owned by `/root/field_reductions` in
`2026-10-25-004405-a-one-point-coefficient-extension-realizes-the-negative-unit-border.md`.
This note supplies the exact full-row source, simple-module maps, small
corners, and the resulting concrete specialization.
Status: `proved/agent`, not independently audited or owner-checked.
No computation is used.

## 1. The actual 69-dimensional source

Work over Q. Use the triangular-coefficient source and completed ordinary
generator proved in
`2026-10-25-001427-full-row-completion-gives-an-augmentation-defect-and-an-actual-finite-resolution.md`,
SHA256 `af93a9ef391a6c263a3e3eb8db2f4d6bae08803c187fb66f0e9f1ebbded591ac`.
Thus

```text
Gamma=End_R(P0+P1+P2+J_e+Z+Q_f),
dim Gamma=69,       gldim Gamma=4,       det C_Gamma=1.
```

Here Q_f is the one-dimensional-at-each-vertex chain with a,a' identities
and all other radical actions zero. Write H=Hom_R(G,-) and Pi_V=H(V).
The basic order is P0,P1,P2,J_e,Z,Q_f. The source-Hom matrix is

```text
[[4,3,2,2,0,1],
 [5,4,3,2,1,1],
 [7,6,4,2,1,1],
 [1,1,1,1,0,0],
 [2,2,2,1,1,1],
 [2,2,1,1,0,1]].                                           (1)
```

The current construction uses this actual finite-resolution source; it
does not substitute a prescribed determinant-one matrix.

## 2. The augmentation simple and all needed maps

Let f be the Gamma idempotent corresponding to Q_f, and let D be the
simple top of Pi_Qf. It is one-dimensional over Q and defines the
augmentation epsilon_Gamma:Gamma->Q. Its actual radical approximation is

```text
P0+Z --q-> Q_f,
q|P0: e0 |-> 1 at vertex zero,
q|Z: the radical-chain inclusion.                           (2)
```

The map (2) is an R-epimorphism. Its kernel is rad P0, as the graph
r |-> (r,-nu(r)), where nu sends a,aa' to the Z chain and all other
radical basis vectors to zero. Fullness and the spliced projective
resolution are proved in the source note. In the present notation the
resolution is

```text
0 -> Pi_X^2
  -> Pi_P2^2+Pi_J1
  -> Pi_P1^2
  -> Pi_P0+Pi_Z
  -> Pi_Qf
  -> D -> 0,
X=J_e+Z,       J1=J_e+Q_f.                                (3)
```

Its projective maps are the actual maps (2), (a,b):P1²->rad P0,
the coefficient graph t |-> (-et,t), and the two terminal simple
sections covered by P2. The last kernel X² lies in the P2² coordinates;
its component into J1 is zero.

Apply Hom_Gamma(-,D). The resulting cochain spaces are Q in degrees
zero and three, and zero in all other degrees. Therefore

```text
Ext_Gamma^i(D,D)=Q for i=0,3, and 0 otherwise.                (4)
```

In particular its self-Euler value is 1-1=0. Its projective dimension
is exactly four: apply Hom(-,s_Z), the simple at the retained Z vertex.
The degree-three projectives have no Z summand, while Pi_X² has two;
hence Ext_Gamma^4(D,s_Z)=Q². This also records the sharp dimension
independently of an inference from the Cartan matrix.

Crucially,

```text
Hom_Gamma(D,Gamma)=0.                                      (5)
```

For any indecomposable V in G, a map D->Pi_V, composed with the
quotient Pi_Qf->D, is represented by an R-map b:Q_f->V. It kills
the image of Pi_P0+Pi_Z. Yoneda on the retained source objects says
exactly that b q=0 for the actual map (2). Since q is surjective,
b=0. The quotient Pi_Qf->D is surjective, so the original map is
zero. Summing over V proves (5).

## 3. The concrete one-point extension

Use the right-module orientation

```text
T0 = [[Gamma,0],
      [D,    Q]],
(a,0;d,lambda)(a',0;d',lambda')
 =(aa',0;d a'+lambda d',lambda lambda').                    (6)
```

The old right projectives are unchanged. The new projective P_* has
radical D and simple quotient S_*. Thus

```text
dim T0=71,
gldim T0=5,
det C(T0)=1.                                              (7)
```

For clarity, the global-dimension statement follows from actual
resolutions. Every old simple has its Gamma-projective resolution,
which remains a T0-projective resolution. The exact sequence
0->D->P_*->S_*->0 and pd_Gamma D=4 give pd_T0 S_*=5. These are
all simple types. The Cartan matrix is block triangular with the old
Cartan and one final diagonal entry 1, proving the determinant statement.

Retain the old augmentation vertex f; do not augment at the new vertex.
The algebra augmentation is

```text
epsilon_0(a,0;d,lambda)=epsilon_Gamma(a).
```

Its simple module is still D. All its old projective resolution terms
are unchanged, so (4) remains valid over T0. In particular

```text
q=(C(T0)^(-1))_(f,f)=chi_T0(D,D)=0.                         (8)
```

Finally (5) and the new projective give

```text
Hom_T0(D,T0)=Hom_Gamma(D,Gamma)+Hom_T0(D,P_*)
            =0+End_Gamma(D)=Q.
```

Thus the second required coefficient invariant is

```text
a=dim_Q Hom_T0(D,T0)=1.                                    (9)
```

Equations (7)--(9) supply the exact coefficient input requested by
the parent: finite global dimension, determinant one, a=1, and q=0.
The later carrier's determinant and homology are separate constructions.

## 4. Small corners for the two-generator encoding

Let g be the new primitive idempotent. The actual two-by-two corner is

```text
fT0f=Q,       gT0g=Q,
gT0f=Df=Q,    fT0g=0.                                     (10)
```

There is also the concrete nonzero element

```text
h in fT0 e_P0 = Hom_R(P0,Q_f),
h(e0)=1 at vertex zero.                                   (11)
```

It is the chain quotient used in (2). These are precisely the corner
facts needed for the parent's Morita-amplification encoding. If the
augmentation projective and P_* retain multiplicity one, while other
old projectives are repeated arbitrarily, the transported augmentation
simple stays one-dimensional and (9) stays one-dimensional: by (5)
none of the repeated old projectives supplies a new D socle map.

After repeating P0 at least twice, two distinct column copies of h
are nonzero independent elements u,v in the left f row. A diagonal
generator x with f-eigenvalue zero therefore satisfies xu=xv=0.
They are off-diagonal and hence augmentation-zero. If the diagonal
generator has at least two distinct eigenvalues, 1,x,u,v are linearly
independent. The actual two-generator recovery and amplification size
belong to the parent's separate encoding proof; they are not inferred
from this list of corner dimensions alone.

## Canonical implications

This supplies the stated stage or boundary in the encoded balanced
construction. The eleven-simple outputs have determinant minus one. The original
nilpotent-action version is now excluded by a new-vertex loop; the
idempotent-action repair has open global dimension. Finite global dimension of a coefficient
input is not finite global dimension of that output. Symbolic arguments
remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `fd192c694379e76ea10ddf1ebbd83c188eb77fc440dbbf6d7f4a4f6bf5bafb95` before date, link, and
record normalization.
