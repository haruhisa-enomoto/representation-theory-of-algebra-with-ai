# Induced self-orthogonality and the two-orbit obstruction

Date: 2026-09-12T23:22:35+09:00
Agent: /root
Status: proved/agent; the classical conjectures remain open
Scope: finite-dimensional algebras over an arbitrary field k; finite left modules except for the explicitly designated dg model

## 1. Conclusion and notation

The mixed extension groups in the two-fold trivial-extension construction
can be described without assuming Gorenstein-projectivity. For a module X
satisfying the full Auslander–Reiten hypothesis, they are dual to stable
maps from X to its later syzygies. Independently shifting the two members
of the Nakayama orbit cannot remove any nonzero mixed group. A finite dg
model shows that positive self-orthogonality and the relevant Serre
duality alone do not force these groups to vanish.

These are obstruction results, not a proof or counterexample to any of
the five equivalent universal conjectures. No literature novelty is
asserted for the elementary Tor identity below.

Write D=Hom_k(-,k), X*=Hom_Gamma(X,Gamma), and underline Hom for morphisms
modulo those factoring through finite projective modules. Syzygies are
formed from finite projective resolutions. The stable syzygy functor is
independent of the choices up to its usual natural isomorphism.

Let Lambda=T_2(Gamma)=[Gamma,DGamma;DGamma,Gamma], with products of two
off-diagonal entries zero, and let e be the first diagonal idempotent.
Put F=Lambda e tensor_Gamma(-). The
[two-fold transfer theorem](2026-09-12-225259-two-fold-transfer-proof-audit-and-publication-assessment.md)
proves that F preserves stable Hom on all finite modules. When
Ext_Gamma^{>0}(X,Gamma)=0, it induces a projective resolution of FX and
preserves its positive self-Ext. Lambda is self-injective; its Nakayama
functor nu exchanges the two diagonal blocks and satisfies nu^2≅id.
In its stable category [1]=Omega_Lambda^(-1), and the Serre functor is
S=nu[-1].

## 2. Tor and stable syzygies without Gorenstein hypotheses

For arbitrary finite left Gamma-modules X,Z and every n>=1, there is a
natural isomorphism

```text
Tor_n^Gamma(X*,Z) ≅ underline Hom_Gamma(X,Omega^(n+1) Z).             (1)
```

There is also a natural exact sequence

```text
0 -> underline Hom_Gamma(X,Omega Z)
  -> X* tensor_Gamma Z --ev--> Hom_Gamma(X,Z)
  -> underline Hom_Gamma(X,Z) -> 0,                               (2)

ev(h tensor z)(x)=h(x)z.
```

Neither statement requires regular-Ext vanishing, a complete resolution,
or Gorenstein-projectivity of either variable.

To prove them, choose a projective resolution P_bullet->Z. For every
finite projective P, evaluation identifies X* tensor_Gamma P with
Hom_Gamma(X,P). These isomorphisms commute with the differentials. For
n>=1 the cycles at Hom_Gamma(X,P_n) are exactly maps
X->Omega^(n+1)Z. The boundaries are those that lift through the
epimorphism P_(n+1)->Omega^(n+1)Z. They are exactly the maps through finite
projectives: one containment is immediate, and a factorization through
any projective Q lifts along that epimorphism. Taking homology proves
(1). This computes Tor using the second variable; no resolution of X*
has been assumed.

Right exactness of tensor identifies X* tensor_Gamma Z with the cokernel
of Hom_Gamma(X,P_1)->Hom_Gamma(X,P_0). The kernel of its map to
Hom_Gamma(X,Z) is therefore Hom_Gamma(X,Omega Z) modulo maps through
projectives, by the same lifting argument. The image consists exactly of
the maps X->Z through projectives: any Q->Z lifts to P_0. This proves
(2). The evaluation maps and comparison maps of projective resolutions
also prove naturality in both variables, so the identities retain their
endomorphism actions.

The Gorenstein-projective version in the
[negative canonical quotient note](2026-09-10-170058-mixed-tor-and-the-negative-canonical-quotient.md)
is consequently a special case. Its complete-resolution interpretation
as Tate Ext still requires its stated hypotheses.

## 3. The complete self-Hom and mixed-Hom tables

Assume now

```text
Ext_Gamma^n(X,X direct_sum Gamma)=0 for every n>0,                  (3)
```

and put M=FX. Define finite-dimensional vector spaces

```text
E = underline End_Gamma(X),
K = ker(X* tensor_Gamma X --ev--> End_Gamma(X)),
V_n = Tor_n^Gamma(X*,X),   n>=1.
```

In particular (2) identifies K with underline Hom_Gamma(X,Omega X).
No restriction to E=k, or to a semisimple E, is made.

For every m>=1, dimension shifting gives
Ext_Gamma^{>0}(Omega^m X,Gamma)=0. The Tor vanishing used in the transfer
theorem therefore makes F exact on the syzygy short exact sequences.
Since it preserves projectives, it gives stable identifications

```text
Omega_Lambda^m M ≅ F(Omega_Gamma^m X).
```

Stable full faithfulness and (1)–(3) now give every entry of the first
table. Stable Serre duality gives every entry of the second:

| Degree i | underline Hom_Lambda(M,M[i]) |
| --- | --- |
| i>0 | 0 |
| i=0 | E |
| i=-1 | K |
| i<=-2 | V_(-i-1) |

| Degree i | underline Hom_Lambda(M,nu M[i]) |
| --- | --- |
| i>=1 | D V_i |
| i=0 | D K |
| i=-1 | D E |
| i<=-2 | 0 |

Indeed Serre duality, shifting both arguments, yields

```text
D underline Hom_Lambda(M,M[j])
  ≅ underline Hom_Lambda(M,nu M[-j-1]).                            (4)
```

Applying nu identifies the reversed mixed-Hom family with the displayed
one, since nu^2≅id. Thus these are all-degree descriptions in both
directions. They are not merely computations through a chosen cutoff.

For positive i, the second table recovers the mixed Tor found in
[symmetric induction](2026-09-10-170058-cyclic-symmetric-completion-retains-the-mixed-tor.md)
and in the two regular-Ext families of the
[endomorphism algebra](2026-09-10-170058-the-endomorphism-core-retains-the-mixed-nakayama-defect.md)
End_Lambda(Lambda direct_sum M)^op. Passing to that algebra does not
erase the obstruction.

## 4. Exact classification of the shifted two-member sums

Suppose X is nonprojective, so E is nonzero. For integers a,b, put

```text
P = M[a] direct_sum nu M[b],    delta=b-a.
```

Call P presilting when underline Hom_Lambda(P,P[n])=0 for every n>0.
The following conditions are necessary and sufficient:

| Difference of shifts | P is presilting exactly when |
| --- | --- |
| delta=0 | V_n=0 for all n>=1 |
| abs(delta)=1 | V_n=0 for all n>=1 and K=0 |
| abs(delta)>=2 | Never |

The two cross terms in degree n>0 are the mixed-Hom entries in degrees
n+delta and n-delta. If V_q is nonzero, one of these entries is D V_q
at n=q+abs(delta)>0. Thus no independent choice of shifts can eliminate
a nonzero V_q. If every V_q vanishes, the mixed table is supported only
in degrees -1 and 0. Since D E is nonzero, abs(delta)>=2 exposes degree
-1 in a positive cross term. Differences of size one expose degree 0,
and equal shifts expose neither. This proves the classification.

It also covers direct sums of positive numbers of copies of these two
objects. Two different shifts of M itself, or of nu M itself, already
produce a positive self-Hom containing E. It does not cover arbitrary
cones or mutations involving other objects; no such exclusion is claimed.

## 5. A finite dg test of the purely categorical argument

The proposed inference

```text
M is positively self-orthogonal and S=nu[-1], nu^2≅id
    => Hom(M,nu M[n])=0 for all n>0
```

is false in Hom-finite algebraic triangulated categories, even with
finite-dimensional graded endomorphism algebras. The following model
retains an arbitrary finite-dimensional local algebra E as End(M).

Let B=E tensor_k k[t]/(t^2), where |t|=-2 and the differential is zero.
Use cohomological shifts, C[1]^i=C^(i+1), and form the graded algebra

```text
R = [ B       DB[1] ]
    [ DB[1]   B    ],
```

with square-zero off-diagonal products and zero differential. B is
concentrated in degrees 0 and -2; DB[1] is concentrated in degrees -1
and 1. This dg algebra has dimension 8 dim_k E. In the category per R
of perfect right dg modules, let P=eR and Q=fR for the two diagonal
idempotents. Direct evaluation of their Hom complexes gives

```text
Hom(P,P[i]) = Hom(Q,Q[i]) = E   for i=0,-2, and 0 otherwise;
Hom(P,Q[i]) = Hom(Q,P[i]) = DE  for i=-1,1, and 0 otherwise.        (5)
```

There is a nondegenerate graded Frobenius pairing obtained by applying
phi(1)+psi(1) to the two off-diagonal entries of a product. It has total
degree -1 and Nakayama twist given by exchange of the two blocks.
To check nondegeneracy, each copy of B pairs perfectly with its opposite
copy of DB[1]. The twisted trace identity reduces to
(a phi)(1)=phi(a)=(phi a)(1). Nonzero traces pair an even entry with an
odd entry, so the graded interchange sign there is one.

Consequently DR is, as a dg bimodule, the block-twisted regular bimodule
shifted by -1, up to the conventional inner parity twist. That parity
twist is conjugation by diag(1,-1), since the diagonal entries are even
and the off-diagonal entries odd; it has no effect on the induced
functor. Tensoring with DR is therefore the Serre autoequivalence on
per R, with

```text
S ≅ nu[-1],   nu^2≅id,   nu P≅Q,   nu Q≅P.
```

The Serre pairings can also be read directly from (5); their extension
to finite cones and direct summands gives the same assertion on per R.
Thus P is positively self-orthogonal, but Hom(P,nu P[1])=DE is nonzero.
No independent shifts of P and Q make their sum presilting.

This construction is not an ordinary finite-dimensional-algebra module
counterexample. P and Q are perfect dg modules, not nonprojective
ordinary modules over a self-injective algebra. No realization of the
model in the required ordinary-module setting has been established.
Its role is only to disprove the indicated categorical inference.

## 6. Why ambient finite generation does not supply a contradiction

There is a further ordinary-module constraint, but it does not rule out
the configuration. Suppose X is nonprojective and V_n=0 for all
sufficiently large n. Then

```text
C=thick(M direct_sum nu M) inside stable mod Lambda
```

has finite-dimensional total graded Hom between every two objects: the
tables establish this for the two generators, and long exact sequences,
finite sums and summands preserve it in each variable. Nevertheless C
can have neither a right nor a left adjoint inclusion in the ambient
stable category.

For a direct proof, set L=Lambda/rad Lambda. The minimal projective
resolution of the nonprojective M over the self-injective Lambda never
terminates. Every differential becomes zero under Hom_Lambda(-,L), so
Ext_Lambda^n(M,L) is nonzero in every positive degree. A right adjoint r
would identify this infinite total stable Hom with Hom_C^*(M,rL), which
is finite-dimensional. A left adjoint is likewise impossible: Serre
duality makes Hom^*(L,nu M) infinite-dimensional, whereas a left adjoint
l would identify it with Hom_C^*(lL,nu M).

The radical filtration gives a finite generation bound for the ambient
stable category in terms of its simple modules. The missing adjoints
prevent transporting that bound by projection to C. Thus replacing the
mixed-vanishing problem with finite generation of its orbit subcategory
does not provide a new argument. This extends the same nonadmissibility
test previously proved for symmetric self-orthogonal objects in the
[two-degree Tate model note](2026-09-09-185059-two-degree-tate-models-and-the-stable-realization-obstruction.md).
No eventual vanishing of V_n is asserted here.

## 7. Remaining mathematical question

The initial attack has not proved or disproved that the groups

```text
underline Hom_Gamma(X,Omega^(n+1)X),   n>=1,
```

vanish under (3). These groups are not constrained by positive
self-orthogonality through Serre duality alone: that duality places them
in the mixed, not the self, positive degrees. Nor would proving this
vanishing itself finish the classical conjectures; it would make the
ordinary symmetric induction self-orthogonal and transport the problem
to the symmetric case, which would still need resolution.

A successful continuation must supply an additional property of ordinary
modules or a different way to prove projectivity. Repeating cyclic
completion, the associated endomorphism construction, or shifts of the
two Nakayama-orbit members does not supply that property. The dg model
identifies the limit of a proof using only the displayed categorical
data, rather than refuting the unproved vanishing assertion for ordinary
modules.

## Canonical implications

Claim 128 is strengthened from Gorenstein-projective pairs to arbitrary
finite module pairs in (1), and includes the shifted two-member
classification. The complete-resolution and matched canonical-quotient
statements retain their original hypotheses. Claim 27 and the universal
equivalence class are unchanged. The full-resolution objective remains
unresolved; no computation or data output is used.
