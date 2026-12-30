# The full radical adjunction leaves a functor-level simple summand

Date: 2026-10-24T14:00:54+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)

Status: proved/agent over every field, not independently audited or
owner-checked. This constructs the specified successor to
[`IMAGE-ADJUNCTION.md`](2026-10-24-135854-image-adjunction-retains-a-different-simple-relation.md); it is not a computation or a
search over further carriers. The host, coefficient pair, and common-channel
operation are the inputs fixed in [`RESULT.md`](2026-10-24-135854-euler-neutral-composite-and-its-surviving-simple.md).

## 1. Source maps for L=rad P2

Put X=rad P2=J2,*, and now take L=X with projective cover

```text
rho:U=P0_x⊕P0_y⊕P1_z→X,
rho(x,y,z)=vx+epsilon v y+uz,       u=z21(1).
```

Write I=ker rho, retain V=P1,D=S1,K=radP1, and form B=R semidirect
((D^vee tensor I) tensor T), E_Z=(U⊕V) tensor Z, G=R⊕E_W,
Lambda=End_B(G), H=Hom_B(G,-). The notation in this note refers to this
new construction only.

As a representation of the old directed quotient, X has spaces
epsilon A0,A0,A0. The maps a,a' are inclusion and identity; b is zero,
and c,d act by epsilon,epsilon^2. In particular Hom_R(X,S2)=0.
The annihilator of J in each old projective is its J-row together with
the terminal simple path summands (ac,ad in P0 and c,d in P1).
The latter receive no maps from X. Consequently every X→P_i map has
image in J.

An X→J1,* map is multiplication by one h in A0=k[epsilon]/epsilon^3:
the a' relation equates its last two components, and the c relation makes
them commute with the regular epsilon action. Its first component is then
forced by a. The same description gives Hom_R(X,P_i)=k^3 for every i,
and End_R(X)=A0. All X→K maps have image in J1,* and are the same three
multiplication maps. They factor through X⊂P2 followed by a':P2→K,
because their vertex-0 image remains in epsilon A0. Thus

```text
stableHom_R(X,K)=0,     Hom_R(X,K)=k^3.
```

The common-channel quotient is still End_T(W), and the old-projective
retract exclusion from RESULT applies: maps X→P_i land in J, so the
U-through-X portion of any alleged retract is radical. There are again
six split indecomposable generator summands.

The Hom matrix has blocks [H0,cw^T;wr,C_W+29ww^T], where

```text
H0=C_R^T,   c=(14,17,26)^T,   r=(8,7,6).
```

Here 29=9+3+14+3 is the sum of the four zero-intertwiner Hom-block
dimensions. Since H0^(-1)c=(2,4,-3)^T and rH0^(-1)c=26, the Schur
correction is three. Thus dim Lambda=2524 and det C_Lambda=-1.

## 2. The exact old-simple approximation

Let h be the epsilon-multiplication endomorphism of X. It has the strict
lift A:U→U

```text
A(x,y,z)=(az,x,0),
A^2(x,y,z)=(0,az,0),       A^3=0,       rho A=h rho.
```

Keep N=W0^5⊕W2 and lambda:N→k from RESULT, Section 3. The three maps
1,h,h^2 are linearly independent and form End_R(X). None factors through
old projectives: maps X→P_i and maps P_i→X both have J-valued images.

For e_j in E_N let l_j=id_U tensor lambda applied to its U-component.
The right add(G)-approximation of X is

```text
q:U⊕E_N^3→X,
q(r,e0,e1,e2)=rho(r+l_0+A l_1+A^2 l_2).
```

Old source maps lift through rho. The V-parts of new source maps do so
because V is projective, and their U-parts are supplied by the three
independent endomorphisms of X and the surjections
Hom_T(W_i,N)→D(W_i). Put Z=ker q. There is an R-module isomorphism

```text
Z ≅ I⊕E_N^3,
(r,e0,e1,e2) ↦ (r+l_0+A l_1+A^2 l_2,e0,e1,e2).       (2)
```

Under M-action the I-coordinate receives all of I through the identity
term. Thus the earlier B-linear retraction onto the vector
t=(-ac,0,d) does not extend by merely projecting (2). This particular
source-module splitting has genuinely been affected.

Nevertheless ann_M Z, as an R-module, is

```text
I ⊕ ((U⊕K) tensor N)^3.
```

As in IMAGE-ADJUNCTION, the vector t spans an S2 direct summand of I.
Write p_I:I→S2 for the d-coordinate functional in its P1_z coordinate.
It is R-linear and p_I(t)=1. Define p_ann:ann_M Z→S2 to be p_I on I
and zero on the other summands.

## 3. New-source intertwiners cannot see this retraction

We prove the precise compatibility needed to turn p_ann into a map of
Lambda-modules. Let f:E_Y→Z, with Y in add(W). Project f to the three
E_N factors. Their induced coefficient intertwiners are
g_0,g_1,g_2:Y→N, respectively, all T-linear by the common-channel Hom
decomposition.

The U-part of the equality qf=0 is

```text
rho tensor(lambda g_0)
 + h rho tensor(lambda g_1)
 + h^2 rho tensor(lambda g_2) = 0.                    (3)
```

Here is why there are no omitted terms in (3). The old U-coordinate of
f on the source U factors through X→U, whose image is in J; rho kills
that image. Every zero-intertwiner U→U block in an E_Y→E_N map also
factors through X→U and is killed after rho A^j=h^j rho. The remaining
source-V terms do not enter this U-part equation. Since rho is onto and
1,h,h^2 are independent, (3) implies lambda g_j=0 for each j.

The canonical maps id_(U⊕V) tensor g_j therefore lift simultaneously to
Z, with zero old U-coordinate. In the splitting (2), their I-coordinate
is also zero, because lambda g_j=0. Subtract this canonical lift from f.
The remainder has zero induced intertwiner in every E_N factor, so its
image lies in ann_M Z.

Finally Hom_B(E_Y,S2)=0: its two possible blocks are
Hom_R(X,S2) tensor D(Y) and Hom_R(P1,S2) tensor D(Y), both zero.
It follows that p_ann annihilates the remainder. The canonical lift has
already been seen to have zero p_ann component on maps from old
projectives. Thus for every old projective P and every alpha:P→E_Y,

```text
p_ann f alpha=0.                                    (4)
```

## 4. A genuine Lambda-direct summand and infinite projective dimension

Define a componentwise map p:H(Z)→H(S2) as follows. At an old projective
P_i use postcomposition with p_ann, identifying maps P_i→Z with maps
P_i→ann_M Z. At each new summand E_Wi set p=0; the target component is
zero anyway. This is Lambda-linear:

- old-to-old precomposition respects the R-linear map p_ann;
- a precomposition from a new object to an old one produces a B-map
  E_Wi→S2, which is zero;
- a precomposition from an old object to a new one is covered by (4);
- both-new components of the target are zero.

The B-map S2→Z placing t in the old U-coordinate and zero in every new
coordinate supplies a section H(S2)→H(Z). Its composite with p is the
identity. Hence H(S2) is an actual Lambda-direct summand of H(Z), even
though p_ann does not extend to the earlier B-module retraction Z→S2.
This is a functor-level splitting, proved directly by naturality; it does
not invoke full faithfulness of H on arbitrary B-modules.

We have H(S2)=S_2^old and rad H(P2)=H(X). The exact projective-resolution
prefix

```text
0→H(Z)→H(U⊕E_N^3)→H(P2)→S_2^old→0
```

therefore again has its nonprojective final simple as a summand of its
second kernel. Thus pd_Lambda S_2^old=infinity, and the specified
2524-dimensional determinant-negative composite is singular over every
field.

The identity map in the enlarged action does hit the old source vector t.
What preserves the recurrence is the narrower family of maps visible from
G: their independent coefficient equations force the canonical
intertwiners into ker(lambda), while all remaining new-source maps compose
trivially to S2. Any further construction must change this actual
compatibility, rather than infer termination from the larger action image.

## Canonical implications

The full source-syzygy adjunction destroys the former B-module retraction, but the induced endomorphism-algebra module still has a split simple recurrence. This closes that exact successor over every field. The [source-independent kernel criterion](2026-10-24-140054-a-source-independent-finite-dimension-kernel-criterion.md) propagates this survivor to all six simples. No further source enlargement is designated by this result.
