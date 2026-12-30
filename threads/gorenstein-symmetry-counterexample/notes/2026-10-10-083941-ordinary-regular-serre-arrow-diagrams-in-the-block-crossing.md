# Ordinary regular/Serre arrow diagrams in the block-crossing construction

Date: 2026-10-10T08:39:41+09:00
Agent: /root/regular_ext_construction; /root (durable record)
Status: proved/agent; constructing proof, not independently audited.

The proposed ordinary cross bimodule may have different regular and dual
regular coefficients at different encoder vertices, tied by actual
A-bimodule maps. This note decides that entire explicit diagram chart.
Its mixed arrows vanish after phantom projection as enhanced maps; when
both coefficient types occur, the actual counit cone is conservative.
Thus this chart cannot repair the section return. The conclusion is not
asserted for arbitrary ordinary cross bimodules.

## 1. Input, chart and actual finite realization

Let A=A25 over Q, let P be its right-orthogonal phantom, and use

```
j:P→Perf(A),       l⊣j⊣r,
S=S_A,            s=S_P,
q=r^R=S j s^−1,   q'=S^−1q=j s^−1.
```

Both q and q' are fully faithful. The identities used below are identities
of actual enhanced functors and their adjunctions:

```
rq=Id,        rS q'=Id,        rq'=s^−1,
rS q = U2 s^−1,       U2=rS²j.
```

The existing U2 discriminator proves U2 conservative. This is an input,
not a new calculation or an audit.

Put H=C44 and C=Perf(H⊗P). A cross bimodule M is an ordinary
(H⊗A,A)-bimodule. Equivalently it is an H-quiver diagram in ordinary
A-A bimodules. The chart considered here consists of every such M whose
component at each H vertex is a finite direct sum of copies of A and DA.
All arrow maps are arbitrary actual A-bimodule maps satisfying all seven
H relations. Multiplicities may be zero. The vertex decompositions are
part of the chart hypothesis; arbitrary extensions inside an individual
vertex are not included.

There is an ordinary finite-dimensional triangular enlargement Λ with
diagonal blocks H⊗A and A and cross bimodule M. Its category contains a
new fully faithful u:Perf(A)→Perf(Λ), with Hom(uY,X)=0 and

```
RHom(X,uY)=RHom_(H⊗A)(X,M⊗_A^L Y).
```

Both diagonal algebras have finite global dimension, and M is finite and
has finite projective dimensions. Thus Λ has finite global dimension.
Its dimension is 1125+dim_k M. No expanded algebra is required to specify
the maps or adjoints. Let i:C→Perf(Λ) be the old phantom inclusion and
let R=i^R. In this notation the cross functor is

```
β=Ru=(Id_H⊗r)(M⊗_A^L−):Perf(A)→C.
```

The full-block construction defines d=Cone(iβ→u), i'=L_d i, and

```
B=Cone(ββ^R --ε_β→ Id_C),
F=L_d i f R L_u,       f=Q44⊗Id_P.
```

Its compressed return is t=fB, with the actual counit in B; see the
canonical full-A25 crossing note cited below.

## 2. A one-sided phantom projection kills all consecutive-Serre maps

There is an acyclicity statement in the category of perfect functor
kernels, stronger than objectwise vanishing:

```
RHom(r,rS)=0.                                           (1)
```

Taking right adjoints identifies the mapping complex, with its usual
dual-functor orientation, with RHom(S^−1q,q). Write J=S^−1q=q'. Since
J is fully faithful and q=SJ, adjunction and Serre duality give

```
RHom(J,SJ) = RHom(Id_P,J^R S J)
           = RHom(Id_P,s)
           = D HH_*(P) = 0.
```

The same argument in every shifted degree proves acyclicity, not merely
vanishing of Hom⁰. The Serre identification J^R S J=s follows directly
from the Serre pairing on a fully faithful admissible image. The final
identity is the diagonal-bimodule tensor/Hom duality used in the recorded
consecutive-Serre boundary.

In particular every ordinary bimodule map A→DA becomes zero after r,
as an enhanced transformation on the whole Perf(A) input. No restriction
of that input to j(P) is being silently imposed.

## 3. All relation and homotopy data in the chart split after projection

The recorded nine-pair rational certificate gives Hom_A(DA,A)=0, hence
Hom_(A^e)(DA,A)=0. Also

```
End_(A^e)(A)=k=End_(A^e)(DA).
```

For A this is its center: commuting with the primitive idempotents makes
a central element diagonal, since the quiver is directed; commuting with
the nonzero arrows on the connected quiver makes the three scalars equal.
The DA statement follows by duality.

Consequently all same-type arrow blocks are scalar matrices and all
DA→A blocks vanish. The DA vertex summands form an H-subrepresentation,
and M has an actual short exact sequence of ordinary bimodules

```
0 → W⊗DA → M → V⊗A → 0                              (2)
```

for ordinary H-modules V,W. Their arrow matrices inherit the defining
H relations from the diagonal blocks of those for M. The mixed arrow
matrices encode the actual extension in (2).

After derived tensor and phantom projection, the corresponding extension
class belongs to

```
RHom_H(V,W) ⊗ RHom(r,rS)[1] = 0.
```

The factorization is the external-product mapping-complex formula; V,W
are perfect because H has finite global dimension. Equation (1) therefore
gives an enhanced splitting

```
β ≅ g_V r ⊕ g_W rS,      g_T(X)=T⊗X.                 (3)
```

This step retains the coherent extension class, including all relations
and choices of nullhomotopies. It does not infer a splitting from the
separate objectwise vanishing of the mixed arrows. Nor does it say that
the ordinary sequence (2) itself splits.

## 4. With both types present, the actual counit cone is conservative

Assume V,W are both nonzero. The right adjoint of (3) is

```
β^R = q g_V^R ⊕ q' g_W^R,
g_T^R(Z)=RHom_H(T,Z),
```

where the Hom retains the P coefficient. Suppose ε_β(Z) is invertible.
Set A0=g_V^R Z, B0=g_W^R Z and

```
X=β^R Z=q A0 ⊕ q' B0.
```

Applying β^R to the alleged isomorphism gives β^RβX≅X. We show that
the left side is isomorphic to X⊕Y with Y nonzero whenever X is nonzero.
This contradiction can be detected by total ordinary A-cohomology.

Since V,W are nonzero, each finite complex RHom_H(V,V), RHom_H(W,W)
contains k in degree zero as a direct summand in D(k): its identity is
nonzero in H⁰. Expanding the direct sums in β^Rβ(q A0), one obtains

- q(RHom_H(V,V)⊗A0), which contains q A0;
- q'(RHom_H(W,W)⊗U2 s^−1 A0), which is nonzero if A0≠0.

These are distinct summands of that expansion. Likewise the expansion of
β^Rβ(q' B0) contains

- q'(RHom_H(W,W)⊗B0), which contains q' B0;
- q(RHom_H(V,V)⊗s^−1 B0), which is nonzero if B0≠0.

The extra summands are nonzero by the conservativity of U2, the equivalence
s, the full faithfulness of q,q', and Künneth over k. All remaining terms
are further direct summands; there is no differential between these
summands after the enhanced splitting (3). Thus β^RβX contains X and an
additional nonzero direct summand for X≠0. Bounded finite-dimensional
A-cohomology rules out β^RβX≅X.

It follows that X=0. The isomorphism ε_β(Z):βX→Z then gives Z=0.
Therefore

```
Cone(ε_β) is conservative.                            (4)
```

This is an actual counit calculation. It does not assert that every cone
of an arbitrary map ββ^R→Id has the same property.

The section f is conservative and not essentially surjective, by the
radical-quotient doubling detector in the canonical one-exceptional
crossing note. Hence t=fB is conservative and not essentially surjective.
A conservative endofunctor with a right adjoint and an eventual counit is
an equivalence, so t has no eventual counit. The admissible-image transfer
then excludes one for F.

## 5. The one-type and zero cases are also closed

If exactly one of V,W is nonzero, then the actual counit aa^R=Id for
a=r or rS identifies

```
B = Cone(g_T g_T^R→Id_C)
  = Cone(T⊗RHom_H(T,−)→Id_(Perf H)) ⊠ Id_P.
```

Here T is the surviving H-module. It need not be exceptional. Put v=[T]
and h=χ_H(T,−), so the ordinary cone has integral matrix E=I−vh and its
section return has matrix 2E. If an eventual counit existed at exponent
n≥0, with integral right-adjoint matrix U, it would imply

```
2 E^(n+1) U=E^n.                                      (5)
```

Modulo2, E acts as the identity on ker(h). This kernel has dimension at
least2 in the three-dimensional projective-basis vector space over F2.
Thus E^n is nonzero modulo2 for every n≥0, contradicting (5). This also
covers T=0 by taking E=I. Tensoring a nonzero value of the actual ordinary
counit cone with a nonzero phantom object keeps it nonzero by Künneth.
Therefore no one-type or zero case has an eventual counit either.

## 6. Complete complementary-input seed

The calculation above already excludes the intrinsic compressed counit,
so it does not require an inferred mortality statement about omitted
inputs. For completeness the full finite seed of the outer crossing is
as follows. Let T_Λ be the ordinary regular projective generator, and put

```
r'=(i')^R=R L_d^R,
K'=Cone(i'r' --ε_(i')→ Id_(Perf Λ)),
A'=f R L_u,
W_comp=A' K'(T_Λ).
```

All adjoints and evaluation maps here are those of the specified finite
perfect kernels. In particular

```
F^R=L_u^R R^R f^R R L_d^R.
```

The category ker(r') is thickly generated by K'(T_Λ), because K' takes
values there and restricts to its identity. Consequently the complete
complementary-input condition is

```
t^b(W_comp)=0 for some b≥0.                           (6)
```

Together with the actual eventual counit of t, condition (6) is equivalent
to the eventual counit of F by the admissible-image theorem. This finite
multicone recipe retains the entire complementary-input seed; no selected
old vertex or localization cone is substituted for it. This note does not
claim that W_comp itself is zero or mortal. Failure of the required
compressed test has already decided every member of the stated chart.

## Scope and recorded inputs

The exclusion covers every ordinary H-quiver diagram whose individual
vertex bimodules are direct sums of A and DA, with arbitrary multiplicities
and actual A-bimodule arrow maps satisfying the relations. It allows
nonsplit ordinary cross-arrow extensions. It does not cover a vertex
bimodule outside those direct sums, arbitrary extensions within a vertex,
higher Serre kernels, or arbitrary coupled cross bimodules M.

Inputs used without independent audit:

- `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-075500-full-a25-block-crossing-and-nonconservative-correction.md`: block-crossing identity and ordinary gluing.
- `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-074900-admissible-image-counit-transfer.md`: the actual compressed-counit and complementary-input criterion.
- `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-074900-single-exceptional-crossing-of-the-section-return.md`: conservativity and non-surjectivity of f, from its actual radical reduction.
- `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-000152-central-phantom-coupling-boundaries.md`, §1: the diagonal tensor/Hom duality and HH_*(P)=0.
- `threads/gorenstein-symmetry-counterexample/notes/2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`, §§3,7: projection conventions, q, and the exact U2 conservativity discriminator.
- `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-072535-ordinary-regular-serre-extensions-and-the-syzygy-boundary.md`, §1, with its rational nine-pair certificate: Hom_A(DA,A)=0.

No new computation, data output, expanded dg endomorphism algebra, or
ordinary GSC counterexample is claimed. The one-sided enhanced vanishing,
coherent diagram splitting, and counit-summand argument are the new
constructing results of this note.
