# Admissible extension and an exact ordinary tilting-transfer criterion

Date: 2026-10-10T08:56:21.886075+09:00
Agent: /root/adjoint_construction
Status: `proved/agent`; not independently audited or owner-checked.

All categories and functors are enhanced; adjoints and kernels are compact
where used. An eventual counit for F dashv R means F^a epsilon is an
isomorphism for some a>=0; the opposite test is R^b eta for some b>=0.
The ordinary square-zero criterion is canonical claim 2.

## 1. A defect-free extension of a phantom adjunction

Let j:P->D be an admissible fully faithful inclusion of smooth proper
categories. Write r=j^R and k=r^R. Then rj=Id and rk=Id, with their
actual adjunction isomorphisms. For a perfect adjunction F dashv R on P,
define

    T=j F r,             G=k R r.

These are actual adjoints T dashv G. Their powers and their composite
are

    T^n=j F^n r,       G^n=k R^n r       (n>=1),
    TG=j F R r,        GT=k R F r.

The counit is the actual composite

    j F R r --j epsilon_F r-> jr --epsilon_j-> Id_D.

The unit is the actual composite

    Id_D --eta_r-> kr --k eta_F r-> k R F r.

After applying T^a, a>=1, the second arrow of the counit is an
isomorphism because r epsilon_j is. The first becomes j F^a epsilon_F r.
Likewise after G^b, b>=1, the first arrow of the unit is an isomorphism
because r eta_r is, and the second becomes k R^b eta_F r.
Consequently

    T has an eventual counit iff F does;
    G has an eventual opposite unit iff R does.       (1)

Necessity follows by evaluating on j(P) and using faithful j or k;
sufficiency follows from the displayed actual maps. Exponents zero can
be replaced by one. This is the case of the admissible-image criterion
where the complementary-input term vanishes identically, not merely on
selected witnesses. It provides a perfect ambient kernel with no extra
adjunction obstruction.

## 2. The positive ordinary-conversion criterion

Let D be a smooth proper enhanced category over a perfect field, and T
a perfect endofunctor with right adjoint G. Suppose there is a tilting
generator P of D and one integer s such that

    Hom_D(P,T(P)[i])=0 for every i different from s.   (2)

Here tilting means P generates and Hom(P,P[i])=0 for i!=0. Set
C=End_D(P)^op, with left-module conventions. It is a finite-dimensional
algebra of finite global dimension: the tilting equivalence identifies
D with Perf(C), and smoothness of the ordinary finite C is equivalent
to finite global dimension in this setting.

Under the enhanced tilting equivalence, the kernel of T is a perfect
C-bimodule complex Q. Condition (2) says that its underlying cohomology
is concentrated in degree s. The standard truncation in D(C^e) gives

    Q is isomorphic to N[-s],       N=H^s(Q),

for an actual finite ordinary C-bimodule N. Its two actions are those
transported by the enhanced equivalence; they are not inferred from
object values alone. Form the ordinary algebra

    Lambda=C semidirect N,             N^2=0.         (3)

Then

    id(Lambda_Lambda)<infinity iff T has an eventual counit;
    id(_Lambda Lambda)<infinity iff G has an eventual unit. (4)

Thus an asymmetric adjunction satisfying (2) produces a finite-dimensional
GSC counterexample by the single further construction (3). Its dimension
is dim C+dim N. There are no omitted auxiliary regular-module seeds.

For clarity, (4) follows directly from claim 2. For the ordinary tensor
functor H=N tensor_C^L -, let N^R=RHom_C(N,C). Its left evaluation cone
in claim 2 is

    Cone(N tensor DN -> DC)
      = Cone(N tensor N^R -> C) tensor DC.

Since DC generates, mortality of this cone is exactly H^a epsilon_H.
Dualizing the other cone gives

    D Cone(DN tensor N -> DC)
      = Cone(C -> RHom_C(N,N))[-1],

the unit cone at the regular generator. Dualizing its product with N^a
applies (H^R)^a, giving the other test. Tensor powers, adjoints and actual
maps transport through the tilting equivalence. Finally replacing a
functor by its common cohomological shift changes neither eventual
invertibility condition: the shifts on a counit or unit and its iterates
cancel to a common shift on source and target.

## 3. A compulsory change before using the positive criterion

Suppose P is a phantom with zero K0 image in D, and F is nonzero. The
ambient extension T=jFr from section 1 is nonzero but T_*=0. It cannot
satisfy (2) for any tilting generator, even after any Morita change or
overall shift. Indeed a nonzero ordinary C-bimodule N has Ne_i!=0 for
some vertex projective Ce_i. The finite ordinary module Ne_i has nonzero
class in K0(C), identified with its nonnegative simple multiplicities.
Thus its tensor functor cannot act by zero on all of K0(C).

Accordingly, merely embedding the phantom in a larger smooth proper
host and choosing a different tilting object does not finish the
construction. The host action itself must change: it needs nonzero
numerical action on the complement, with actual compatibility maps to
the phantom. Orthogonal direct sums only retain the old obstruction.

The positive criterion is intentionally conditional on (2). No theorem
here asserts that arbitrary finite perfect kernels become ordinary after
a finite sequence of embeddings, and no ordinary tilting structure is
inferred from a semi-exceptional collection. The identified Orlov host
theorem supplies an enhanced fully faithful host; it does not supply (2).
For a smooth phantom the inclusion is admissible, so section 1 does apply.
The next construction datum is a coupled complement action which retains
the actual tests and admits such a simultaneous tilting generator.

## Canonical implications

Claim74 retains the complete ordinary square-zero conversion criterion. A direct phantom-only extension cannot meet its one-degree tilting condition; a coupled complement action is required.
