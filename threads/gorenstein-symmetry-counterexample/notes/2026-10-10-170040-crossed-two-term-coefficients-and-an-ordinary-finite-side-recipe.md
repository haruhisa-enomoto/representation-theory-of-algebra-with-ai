# Crossed two-term coefficients and an ordinary finite-side recipe

Date: 2026-10-10T17:00:40+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked; no novelty claim
Scope: finite-dimensional algebras over any field k; right modules unless specified

This note develops the nonzero-pairing alternative after the
[regular-support descent and zero-pairing obstruction](2026-10-10-165910-regular-support-descent-and-zero-pairing-bridge-obstruction.md).
It gives an ordinary realization with a protected infinite right regular
side, and identifies one specific module whose finite perfect model would
supply the finite left side. That perfect model is NOT constructed here.
The two-term differential is part of the construction, not a disposable
replacement by its cohomology or Euler class.

## 1. Input and the ordinary algebra

Let S be a finite-dimensional symmetric k-algebra. Let _S M_S be a finite
bimodule, projective on the left and faithful on the right. Choose an
S-bimodule homomorphism

    h:M->S

satisfying the crossed identity

    m h(n)=h(m)n             for all m,n in M.          (1)

Form the ordinary vector space and multiplication

    C=C(S,M,h)=[[S,S],[M,S]],

    [[a,b],[m,d]] [[a',b'],[m',d']]
      =[[aa'+b h(m'), ab'+bd'],
         [ma'+dm', h(m)b'+dd']].                       (2)

Bimodule linearity of h and (1) give precisely the Morita-context
associativity identities. Thus (2) is a unital finite-dimensional algebra,
with

    dim_k C=3 dim_k S+dim_k M.

Let p and f be its upper and lower diagonal identities. Its forward
bridge pCf is the REGULAR S-bimodule. The reverse bridge is fCp=M.

This is also the actual smaller corner of the earlier bridge
[[End_S(S+N),S+N],[V,S]]: there M=Vp and h is the restricted pairing.
No original nonprojective self-orthogonal N is needed for the construction
(2) itself.

## 2. An independent obstruction on the right regular side

If M_S is nonprojective, then

    id(C_C)=infinity.                                 (3)

Indeed, finite id(C_C) would make the LEFT C-module DC perfect.
Restriction X->pX sends left C-projectives to left S-projectives because

    pC=S direct_sum S

is projective as a left S-module. It would therefore make

    p(DC)=D(Cp)=D(S direct_sum M)

perfect on the left over S. Finite projective dimension over the
self-injective algebra S is zero. Hence DM would be left S-projective,
and M_S would be injective and therefore projective, a contradiction.
This argument is independent of h and does not use a conjectural symmetry.

## 3. The actual finite-side presentation

Fix a symmetrizing identification DS=S and set

    delta:DM tensor_S M -> DS,
    delta(lambda tensor m)(a)=lambda(ma),
    K=ker(delta).                                     (4)

The map delta is surjective: its vector-space dual is the faithful action
of S on M, interpreted as S^op->End_(_S)(M). The right S-module DM is
projective because _S M is projective and S is symmetric.

The symmetrizing pairing identifies the right injective D(Cf) with pC.
The other right injective has the actual projective presentation

    0 -> j_p K -> DM tensor_S fC -> D(Cp) -> 0.         (5)

Here j_p K is supported at p; the map at f is the identity on DM and
the map at p is delta. It is the induction counit at D(Cp), so is a
C-module map with the actual pairings retained. Its middle term is
projective.

In particular K h(M)=0, so j_p K really is a C-module. This can also be
checked directly. For x=sum(lambda_i tensor m_i) in K and n in M,
use (1) to obtain

    x h(n)=sum(lambda_i h(m_i)) tensor n.

The functional beta=sum(lambda_i h(m_i)) on M vanishes: for m in M,

    beta(m)=sum lambda_i(h(m_i)m)
           =sum lambda_i(m_i h(m))
           =delta(x)(h(m))=0.

This proves the required annihilation without assuming that arbitrary
S-modules inflate through a nonzero context.

It follows from (5) and D(Cf)=pC that

    id(_C C)<infinity  iff  pd_C(j_p K)<infinity.       (6)

This does not replace the actual kernel by a dimension vector or by an
arbitrary module annihilated by h(M).

## 4. A two-term differential algebra realizing the entire support category

Define the finite nonpositive dg algebra

    A_h^0=S,             A_h^(-1)=M,
    d(m)=h(m),           M M=0.                       (7)

The S-actions on M are the given actions. The only nontrivial Leibniz
condition is exactly (1):

    d(mn)=h(m)n-m h(n)=0.

Since K h(M)=0, K is a right dg A_h-module concentrated in degree zero,
with the degree-minus-one part M acting by zero.

Consider the actual right C-projective complex

    T=[ fC --a--> pC ],                               (8)

in cohomological degrees -1,0, where a is 1_S in the forward bridge pCf.
Its f-restriction is the identity complex [S->S], hence contractible.
There is an explicit quasi-isomorphism of dg algebras

    A_h -> End_C^bullet(T).                           (9)

Indeed the endomorphism complex has terms

    degree -1: M,
    degree  0: S direct_sum S,
    degree  1: S.

The first differential sends m to (h(m),h(m)); the second is the
difference of the two coordinates, up to the chosen usual Hom-complex
sign convention. The subalgebra with diagonal degree-zero copy S and
all of degree -1 is precisely (7). Its quotient is the contractible
identity complex S->S in degrees 0,1. This proves (9), retaining the
multiplication and differential, not just the cohomology groups.

For completeness, the entire derived category supported away from f is
generated by T. The inclusion

    - tensor_S^L fC : D(S)->D(C)

is fully faithful with right adjoint restriction to f. The cone of its
counit gives the projection to ker(-f); it sends fC to zero and pC to T.
Since pC and fC generate D(C), this kernel is Loc(T). The complex T is
compact. Derived Morita equivalence with (9) therefore identifies

    D(A_h) with ker(-f) inside D(C),
    perf A_h with the compact objects in that image.

For the specific module j_p K,

    RHom_C(T,j_p K)=K

with exactly the dg action specified after (7): Hom_C(pC,j_p K)=K,
Hom_C(fC,j_p K)=0, and the negative endomorphism acts trivially.
Consequently

    pd_C(j_p K)<infinity  iff  K belongs to perf A_h.  (10)

This is an actual ordinary realization, not a claim that arbitrary dg
Gorenstein asymmetry survives passage to an ordinary algebra. A finite
perfect model of THIS K, tensored with the two-term complex (8), produces
a bounded ordinary projective complex for j_p K. Splicing it into (5)
gives the promised finite side.

## 5. The resulting construction target

Combining (3), (6), and (10) gives the following sufficient recipe:

    S finite-dimensional symmetric;
    _S M projective;
    M_S faithful and nonprojective;
    h:M->S a bimodule map satisfying (1);
    K=ker(DM tensor_S M->DS) belongs to perf A_h.

Then the ordinary algebra (2), over that same field, satisfies

    id(_C C)<infinity,              id(C_C)=infinity. (11)

The last perfection condition is NOT established. It is the precise
missing finite-side construction. This is a sufficient target in a
restricted family, not an equivalence with unrestricted GSC and not a
counterexample.

The new zero-pairing theorem proves that h=0 cannot satisfy this recipe:
under the stated projectivity and faithfulness assumptions a finite
left regular side with h=0 forces C to be self-injective, hence forces
M_S to be projective. Thus the differential in (7) must do genuine work.

## 6. Two natural nonzero differentials that do not supply the input

### 6.1 The regular bimodule and a central element

For M=S and h(m)=zm with z central, (1) holds. These give honest nonzero
pairing models, including nilpotent z, but M is projective on the right,
so they do not provide the obstruction (3). They are finite examples
of the coefficient construction, not GSC candidates furnished by this
recipe. No assertion that an arbitrary nonzero h solves the problem is
made.

### 6.2 The canonical ideal multiplication

Let e be an idempotent of a symmetric algebra S, let E=eSe, and take

    M=Se tensor_E eS,       h(s e tensor e t)=s e t.    (12)

The crossed identity holds. However, if _S M is projective, M_S is
projective as well.

To see this, M is a quotient of a finite sum of copies of Se as a left
S-module. If it is projective, it belongs to add(Se). Consequently

    eM=eS

is projective on the left over E. The corner E is symmetric. Symmetric
duality D(eS)=Se now makes Se projective on the right over E. Tensoring
with eS in (12) shows that M_S belongs to add(eS_S), hence is projective.
Thus the canonical ideal multiplication cannot furnish the required
one-sided projectivity. It remains a useful baseline rather than an
untested candidate.

The missing construction must be a different crossed bimodule, with a
nonzero differential and an actual finite perfect model for K. Neither
these two natural choices nor a zero-differential replacement supplies it.
This is a substantive realization/perfection gap, not a missing routine
numerical calculation.

## Canonical implications

Record the crossed-coefficient criterion as claim84 and link it from the
active mechanism-first direction. Retain the general corner-descent result
as claim83 and the strengthened zero-pairing exclusion in claim80. The
campaign is unresolved; independent audits remain deferred. No QPA
computation, experiment, or data/ output was produced.
