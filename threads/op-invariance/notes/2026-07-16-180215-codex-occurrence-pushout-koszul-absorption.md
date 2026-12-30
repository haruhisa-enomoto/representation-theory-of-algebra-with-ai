Date: 2026-07-16T18:02:15+09:00
Agent: codex
Type: proof
Strand: representation-directed AR transport
Campaign: representation-directed graded OP
Related strands: Boolean layer gates; Iyama occurrence ladders; signed cancellation

# Occurrence-pushout Koszul absorption

## Outcome

The nonminimal D4 comparison of
`2026-07-16-175617-codex-d4-target-gate-incidence-comparison.md` is the
two-toggle instance of a general, characteristic-free, number-free lemma.
Whenever a mesh occurrence map `A:T->P` meets a Boolean target window, one
must push out only the terminal term of the Boolean Koszul complex along `A`.
The resulting source complex maps canonically to the Boolean complex on `P`
by `A` on every proper face and the identity on the unminimalized terminal
occurrence module.

If `A` is injective, its effective terminal debt `coker A` is moved by the
quotient comparison into the opposite parity.  This is an exact signed
absorption mechanism for an arbitrary number of toggles.  It does not prove
that all directed AR packets admit a disjoint covering by such windows, nor
that the categorical Q/S coordinate complexes realize the occurrence maps;
those remain the OP-strength gates.

## Boolean Koszul convention

Let `R` be a commutative ring and `U` a nonempty finite toggle set of size
`m`.  Put `E_U=R^U` and choose the standard primitive vector
`w=sum_(u in U)e_u`.  Let

    K_U(M) = (M tensor_R Lambda^bullet E_U, d)

be the Boolean Koszul complex, with the usual orientation signs chosen so
that `d` is exterior multiplication by `w`.  It has terms

    K_U^j(M) = M^(binomial(m,j)),     0 <= j <= m.

The vector `w` extends to an `R`-basis of `E_U`, so exterior multiplication
by `w` is contractible.  Hence `K_U(M)` is exact for every `R`-module `M`.
For two ordered toggles it is, up to the harmless global orientation choice,

    0 -> M --[1;1]--> M^2 --[1,-1]--> M -> 0.

## Occurrence-pushout complex

Let `A:T->P` be an `R`-linear map.  Define `C_U(A)` by retaining
`K_U(T)` in degrees below `m`, replacing its terminal copy of `T` by `P`, and
replacing the terminal differential `d_T` by `A d_T`:

    C_U(A)^j = K_U^j(T)  for j<m,
    C_U(A)^m = P.

This is a complex because `(A d_T)d_T=A d_T^2=0`.

There is a canonical chain map

    F_A:C_U(A) -> K_U(P)

given by

    F_A^j = A tensor id_(Lambda^j E_U)  for j<m,
    F_A^m = id_P.

All lower squares commute by naturality of the Koszul differential.  At the
terminal square,

    d_P (A tensor id) = A d_T = id_P (A d_T).

Thus the identity on the occurrence module—not a chosen splitting of
`coker A`—is forced at the top.

## Exact absorption and parity shift

Assume now that `A` is injective and put `C=coker A`.  Since the terminal
Koszul differential onto `T` is surjective, `C_U(A)` is exact below degree
`m` and

    H^m(C_U(A)) = P/A(T) = C.

The comparison `F_A` is termwise injective.  Its quotient has terms

    (K_U(P)/C_U(A))^j = C tensor Lambda^j E_U  for j<m,
    (K_U(P)/C_U(A))^m = 0,

and the inherited Koszul differentials in degrees below `m-1`.  It is the
terminally truncated Boolean Koszul complex on `C`.  Exactness of the full
Koszul complex therefore gives

    H^j(K_U(P)/C_U(A)) = 0          for j != m-1,
    H^(m-1)(K_U(P)/C_U(A)) = C.

The connecting morphism identifies the terminal source class `C` with this
one-degree-shifted quotient class.  Hence the occurrence-pushout comparison
reverses its parity while preserving the occurrence cokernel itself.  This is
precisely the signed absorption needed when a negative characteristic wave is
carried by a later Boolean occurrence window.

All statements are valid over `Z` and commute with arbitrary base change.
If a group acts on `T` and `P` and `A` is equivariant, the entire construction
is equivariant.  It is also natural in commutative squares of occurrence maps.
Restriction to Boolean faces and decomposition into disjoint toggle sets use
the standard exterior/Koszul signs, so no new local sign choices are needed.

## D4 specialization

For claim 105, `m=2`, `T=Z`, `P=Z^2`, and `A=[1;1]`.  The source complex is

    T -> T^2 -> P,

with terminal homology `Sign=P/A(T)`.  The target is the two-channel Boolean
complex

    P -> P^2 -> P.

The comparison is `A`, `diag(A,A)`, `id_P`, exactly the matrices certified in
the D4 experiment.  Its quotient is

    Sign -> Sign^2 -> 0,

whose only homology is one copy of `Sign` in the opposite parity.  The failed
anti-diagonal lift was an attempted splitting of the terminal cokernel before
forming this pushout.

## Consequence for the uniform AR route

The linear-algebra problem inside one occurrence window is now closed for any
toggle number and occurrence multiplicity.  A complete Iyama ladder supplies
candidate maps `A` before positive-part cancellation; claim 102 supplies the
Boolean layer cubes.  The exact remaining tasks are structural:

1. realize the occurrence-pushout diagram inside the categorical Q/S
   coordinate-resolution or gate complexes;
2. show that later characteristic credit decomposes into enough marked
   occurrence windows, without double ownership of overlapping states;
3. use naturality and the mesh homotopies to totalize overlapping windows;
4. identify the reverse-minimal quotient with the opposite packet complex and
   verify the common-core partial-inverse equations.

These tasks are independent of `|ind A|`; they depend only on the finite
directed AR ladder attached to the packet.

## Proposed ledger changes

- Add claim 106: the occurrence-pushout Koszul comparison, its exact homology,
  parity-shifted quotient, equivariance, base change, and naturality are
  `proved/agent`.
- Record claim 105 as the `m=2`, `A=[1;1]` D4 realization.
- Replace local occurrence-matrix construction in O12/O14 by the structural
  covering/overlap and categorical-realization gates listed above.
