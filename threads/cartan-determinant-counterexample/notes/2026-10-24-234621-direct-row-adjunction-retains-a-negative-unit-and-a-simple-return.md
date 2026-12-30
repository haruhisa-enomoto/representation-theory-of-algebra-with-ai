# Direct row adjunction for the triangular coefficient source

Date: 2026-10-24T23:46:21+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Status: `proved/agent`; not independently audited or owner-checked.
No computation or literature theorem beyond elementary projective resolutions
is used. This is a new coefficient source, not a transfer of an exterior-source
resolution.

The parent proposed adjoining the actual summand J_e of rad P2 before using
the balanced evaluation construction. The source and coefficient actions were
supplied by `/root/graded_realization`; the parent supplied the proposed Hom
matrix. This note constructs its Hom maps and gives an exact relative
resolution proving that the resulting negative-unit algebra is singular.
The companion coefficient construction is
`2026-10-24-234621-a-hereditary-coefficient-algebra-and-its-balanced-simple-return.md` in this directory.

## 1. The actual source and its two row summands

Let k be any field. Put

```text
T = upper triangular 2-by-2 matrices over k,
e=e11, f=e22, n=e12,
epsilon(f)=1, epsilon(e)=epsilon(n)=0,
x=e, y=n, I=ker epsilon=eT=span(e,n).
```

In particular e^2=e, en=n=nf, while ne=n^2=fe=fn=0.
The directed base has arrows a,b:0->1 and a',c,d:1->2, with
bc=bd=0 before the extension. Its remaining length-two paths are
aa',ba',ac,ad. The square-zero coefficient bimodule J_c has a copy
of T at every Peirce position except (2,0), where it has I.
Right a,a' transport coefficients identically, right b is zero,
and right c,d act by multiplication by e,n. Left a,a' are identity
transports, left b is multiplication by e, and left c,d are zero.
The two cocycle values are

```text
bc=z02(1),             bd=z02(n).
```

These are the supplied triangular-coefficient instance of the ordinary
square-zero cocycle construction. In particular R is an explicit split
basic algebra of dimension 38, J_c^2=0, and the three primitive
projectives P_i=e_iR have dimension vectors

```text
P0=(4,5,7),       P1=(3,4,6),       P2=(2,3,4).
```

Throughout, modules are right modules. Define

```text
J_e=(eT,eT,eT),      Q_f=(kf,kf,kf),      Z=(0,kf,kf).
```

On J_e and Q_f, a and a' are identity transports. On J_e, c,d act
by right multiplication by e,n; on Q_f they are zero. The module Z
has a' the identity. All three are killed by J_c and by b. The
decompositions T=eT direct_sum fT and I=eT give actual R-module
decompositions

```text
J1=e1 J_c = J_e direct_sum Q_f,
X=rad P2=(I,T,T) = J_e direct_sum Z.                 (1)
```

The inclusions and projections in (1) are left multiplication by e
and f at the coefficient positions. They commute with every displayed
right action. Thus these are module decompositions, not just dimension
identities.

## 2. Actual Hom spaces and basicness

Set G=P0 direct_sum P1 direct_sum P2 direct_sum J_e and
Gamma=End_R(G), with multiplication given by composition. Then
H=Hom_R(G,-) takes values in right Gamma-modules by precomposition.
We display source-Hom matrices, whose (i,j) entry is dim Hom(G_i,G_j).
Their determinant agrees with the Cartan determinant under either
transpose convention.

Evaluation at e_i gives

```text
dim Hom(P_i,J_e)=2,             i=0,1,2.             (2)
```

Every map J_e->P_i has coefficient-row image. For i=0, a nonzero
e0 coefficient would act nontrivially on J_c, whereas J_e J_c=0;
the other two projectives have only coefficient vectors at vertex zero.
Write the images of the source vectors e,n at vertex zero as t_e,t_n.
Commuting with a,a',c,d requires

```text
t_e e=t_e,     t_e n=t_n,     t_n e=t_n n=0.
```

In T these equations give t_e=lambda e and t_n=lambda n. The same
answer holds in I, at the (2,0) coefficient position. Consequently

```text
Hom(J_e,P_i)=k times the coefficient-row inclusion,
End(J_e)=k.                                         (3)
```

The source-Hom matrix is therefore

```text
H4 = [[4,3,2,2],
      [5,4,3,2],
      [7,6,4,2],
      [1,1,1,1]].                                   (4)
```

Its entries sum to 48. Replacing its second row by the second minus
the first minus the fourth gives (0,0,0,-1). The complementary minor
is

```text
det [[4,3,2],[7,6,4],[1,1,1]]=1,
```

so det H4=-1.

Each P_i is split indecomposable because R is split basic. Equation (3)
shows that J_e is split indecomposable. Their total dimensions are
16,13,9,6, so they are pairwise nonisomorphic. Thus Gamma is an actual
basic four-simple algebra of dimension 48 and Cartan determinant -1.
No quiver presentation of Gamma is needed to specify it: R and these
four explicit modules, with composition of their R-linear maps, give
the finite-dimensional ordinary endomorphism algebra.

## 3. Two full covers and a literal second-kernel return

Let S2 be the old simple at vertex 2. Since a' is onto on J_e,

```text
Hom(J_e,S2)=0.                                      (5)
```

The usual quotient P2->S2 is therefore a full right add(G)
approximation: old projective maps lift by projectivity, and (5)
handles the only new source. Its kernel is the actual X in (1).

There is an R-epimorphism

```text
rho_Z:P1->Z,       e1 |-> f at vertex 1.             (6)
```

It sends a' to f at vertex 2, and kills c,d and all of J1.
The two directed vectors c,d are annihilated by rad R: they have
no further directed products, and their left action on J_c is zero.
Their span has zero intersection with J1. Hence

```text
ker rho_Z=J1 direct_sum kc direct_sum kd
         =J_e direct_sum Q_f direct_sum S2^2.        (7)
```

Every map J_e->Z is zero. Indeed its vertex-zero map is zero, then
the surjectivity of a and a' on J_e forces its remaining components
to vanish. Thus (6) is also a full right add(G) approximation.

Combining (1), (6), and (7) gives the following exact sequence of
right Gamma-modules, with both middle terms projective:

```text
0 -> H(J_e) + H(Q_f) + H(S2)^2
  -> H(P1) + H(J_e)
  -> H(P2)
  -> H(S2) -> 0.                                   (8)
```

Here + denotes direct sum. Before applying H, the middle differential
is the map P1+J_e -> P2 whose first component is rho_Z followed by
Z->rad P2 and whose second is J_e->rad P2. Fullness of (6) and of
P2->S2 proves exactness after H at every displayed position; no
right-exactness of H is assumed.

The module H(S2) is the one-dimensional Gamma-simple at the P2 label:
it has zero components at P0,P1,J_e and one-dimensional component at
P2. It is not projective. The epimorphism H(P2)->H(S2) has nonzero
kernel H(X), and H(P2) is indecomposable. If this epimorphism split,
that indecomposable would have a nontrivial direct-sum decomposition.

If d=pd_Gamma H(S2) were finite, the second kernel in (8) would be
projective when d<=1, and would have projective dimension at most d-2
when d>=2. It contains H(S2)^2 as an actual direct summand. Either
possibility contradicts the nonprojectivity and projective dimension
of H(S2). Therefore

```text
pd_Gamma H(S2)=infinity,        gldim Gamma=infinity. (9)
```

This is an explicit relative-resolution obstruction for this new
triangular source. It does not use any exterior-coefficient return.

## 4. The specified additional Z adjunction

For completeness, the further actual adjunction G+Z has a singular
Cartan matrix. Evaluation gives Hom(P_i,Z) dimensions (0,1,1), and
Hom(J_e,Z)=0 as above.

A map Z->P_i is determined by a coefficient t at vertex 1 satisfying
te=tn=0, hence t belongs to span(n,f). There are no additional
directed images: for P0, a combination lambda a+mu b annihilates
J_c only if (lambda 1+mu e)T=0, forcing lambda=mu=0; for P1 its
directed top does not annihilate J_c. Thus Hom(Z,P_i) has dimension
two for every i. The same calculation inside eT gives

```text
Hom(Z,J_e)=k,       End(Z)=k.                       (10)
```

The five-object source-Hom matrix is

```text
H5 = [[4,3,2,2,0],
      [5,4,3,2,1],
      [7,6,4,2,1],
      [1,1,1,1,0],
      [2,2,2,1,1]].                                 (11)
```

It has total dimension 58 and determinant zero: its rows satisfy
row2-row1-row5+row4=0. The added Z is a split indecomposable of
dimension two, distinct from the other four. Hence this is a basic
five-simple ordinary algebra. It also has infinite global dimension:
finite projective resolutions of all simples would express their
classes as integral combinations of the projective classes, giving
an integral inverse to the Cartan matrix, contrary to (11).

The direct negative-unit source and the specified Z completion are
therefore both closed. No conclusion is drawn about other generators
or about the separate balanced construction over this coefficient
algebra.

## Canonical implications

This closes the specified triangular-coefficient operation at its stated
scope. It does not constrain arbitrary coefficient algebras or other
generators. The campaign remains open. The constructing-agent argument is
not independently audited or owner-checked.

Source provenance: frozen scratch SHA256 `9b308b706a30633f9ce829b2570502647baef203e7a7a94e7ee9b7591058f185` before date, link, and
record normalization.
