# Evaluation operators with nonprojective coefficient modules

Date: 2026-10-24T23:55:31+09:00
Agent: /root/field_reductions
Recorded by: /root
Status: `proved/agent`, over Q for the specified source; the abstract
operator theorem holds over any field. Not independently audited or
owner-checked. No computation, module census, or matrix search is used.

The parent assigned the operator comparison after replacing the coefficient
algebra by the five-dimensional Auslander algebra. The actual source,
strict tensor sequence, ordinary pushout decompositions and Tor calculations
are constructing inputs of `/root/graded_realization` in
[`2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md`](2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md),
SHA256 `ab7c2f53675d25e86894e199820333db5bbbc5ffcafeef0311082306a3afb141`.
The split-inclusion proof idea was independently proposed within this
construction by that agent; the general theorem, exact boundary and
basicness corollary below are developed here. No earlier proof is audited.

The central point is precise: projectivity of the left coefficient
modules is unnecessary. A regular summand in X together with a split
embedding of X into copies of K suffices. Free summands in X and K
alone do not suffice.

## 1. A general operator theorem

Let T be a finite-dimensional k-algebra and let X,K be finite left
T-modules. Assume

    T is a direct summand of X,
    X is a direct summand of K^m for some finite m.           (1)

For finite right T-modules C,D, consider pairs of k-linear maps

    sigma:C tensor_T X -> D tensor_T X,
    tau:C tensor_T K -> D tensor_T K

such that, for every left-T map phi:X -> K,

    tau (1_C tensor phi)=(1_D tensor phi) sigma.              (2)

Then there is a unique right-T map h:C -> D for which

    sigma=h tensor id_X,   tau=h tensor id_K.                (3)

Neither X nor K nor C nor D is required to be projective or flat.

To prove the statement, replace K by K^m when necessary. Conditions
(2) for all maps to K imply the conditions for all tuples of maps
to K, with tau acting componentwise. Thus we may choose split
inclusions i_X:T -> X and i_K:T -> K, with projections p_X,p_K,
and a split inclusion i:X -> K. All these choices are left-T linear.
The argument will descend to the original K components.

The test phi=i_K p_X shows that tau preserves the selected copy of
C tensor T and defines a k-linear map h:C -> D. On identifying
C tensor T with C, it also gives

    h=(1_D tensor p_X) sigma (1_C tensor i_X).

For t in T, use phi=i_K R_t p_X, where R_t is right multiplication
by t on the regular left module T. These tests give h(ct)=h(c)t,
so h is right-T linear.

For every left-T map kappa:T -> K, the test kappa p_X evaluated
on C tensor i_X gives

    tau (1_C tensor kappa)=(1_D tensor kappa)h.

The images of all kappa span K, and the tensor images span C tensor K.
Consequently tau=h tensor id_K. Finally use the components of the
split inclusion X -> K^m in (2). They give

    (1_D tensor i)(sigma-h tensor id_X)=0.

Tensoring preserves this split monomorphism, regardless of flatness,
so sigma=h tensor id_X. Its restriction to the regular summand
proves uniqueness. This proves (3).

## 2. Application to actual balanced modules

Let R be a finite-dimensional algebra and let

    0 -> K -> U --rho-> X ->0                               (4)

be an exact sequence of T--R bimodules which splits as a sequence
of left T-modules. Assume (1). Put M=Hom_T(X,K), with the usual
R-bimodule action by precomposition and postcomposition, and B=R
semidirect M. For a right T-module C write U_C=C tensor U, and
similarly K_C,X_C. Sequence (4) stays exact after tensoring by C.

The balanced right B-module is

    E_C=U_C(first)+U_C(second),
    (u,v)theta=((1_C tensor theta)rho_C(v),0).               (5)

Because T is a summand of X, the images of Hom_T(X,K) span K;
after tensoring they span K_C. Condition (1) also makes the family
of maps C tensor X -> C tensor K jointly injective. Hence

    E_C M=K_C(first),
    ann_M(E_C)=U_C(first)+K_C(second),
    E_C/E_C M=X_C(first)+U_C(second).                        (6)

An actual B-map E_C -> E_D restricts on the action images and
induces on the annihilator quotients a pair (tau,sigma) satisfying
(2). By Section1, that pair comes from a unique h:C -> D. The
canonical map h tensor id_U on both copies of U is an actual
B-map and realizes this operator. Subtracting it gives exactly
an R-map from E_C/E_C M to ann_M(E_D). Thus there is the split
vector-space description

    Hom_B(E_C,E_D)
      = Hom_R(X_C+U_C,U_D+K_D) + Hom_T(C,D).                 (7)

The zero-operator summand in (7) contains all four blocks:

    X_C -> U_D,  U_C -> U_D,
    X_C -> K_D,  U_C -> K_D.                                (8)

In particular a reverse first-to-second block is not silently omitted.
For any finite coefficient list, taking operators is an algebra
epimorphism on its balanced endomorphism algebra, split by the
canonical tensor maps. Its kernel is the zero-operator ideal (8).
No nilpotence of that ideal is part of the abstract theorem.

For inflated R-modules V the actual cross-Hom descriptions are

    Hom_B(V,E_C)=Hom_R(V,U_C+K_C),
    Hom_B(E_C,V)=Hom_R(X_C+U_C,V).                            (9)

These equations give the required Hom-matrix framework without
assuming that the annihilator functor is full or faithful.

## 3. What free summands alone fail to control

Suppose only that T is a summand of both X and K. For a right
T-module D define the actual missing-evaluation submodule

    Delta_D = intersection over phi in Hom_T(X,K)
                  of ker(1_D tensor phi) in D tensor X.      (10)

If X,K have commuting right R-actions, Delta_D is an R-submodule:
precomposition of phi with any right R-action on X is another
left-T map and is included in the intersection.

The same regular-summand tests still force tau=h tensor id_K.
Equation (2) then says precisely that

    sigma=h tensor id_X+psi,
    image psi is contained in Delta_D.                      (11)

Conversely every such psi gives a compatible pair. For R-linear
pairs the extra space is Hom_R(X_C,Delta_D). This statement is
about evaluation-compatible pairs; lifting a general extra pair
through U requires a separate ordinary-map argument.

At the module level the exact annihilator is now

    ann_M(E_D)=U_D(first)+rho_D^(-1)(Delta_D)(second).         (12)

Thus a nonzero Delta changes the quotient used to define the operator;
one cannot keep (6) and merely append extra operator dimensions.
Condition (1) kills every Delta_D by a split-monomorphism argument.

Here is a concrete boundary example. Take the upper triangular
2-by-2 algebra T, and let L be its left simple at the bottom-right
vertex. Then Hom_T(L,T)=0: if a vector v in T is to be the image
of that simple, the bottom idempotent forces v in kf, while nv=0
forces v=0. Put X=T+L, K=T. Both contain a free regular summand,
but Delta_T=L. The pair sigma=projection onto L, tau=0 satisfies
(2) and is not induced by a right-T endomorphism of T.

This is realizable as an actual balanced defect, not only a formal
pair: take R=k and U=K+X with its split projection onto X. The
second L is annihilated by the whole evaluation ideal and splits
off from E_T; its projection realizes the displayed pair. This
example is a boundary to the free-summand hypothesis, not a new
CDC source or a module search.

## 4. The Auslander coefficient pilot satisfies the stronger theorem

For the specified coefficient algebra,

    T=k(e --s-> f --t-> e)/(st),
    epsilon(e)=1,  x=f,  y=s+t,

the source note proves

    X=T^2+I,    U=T^19+I^3,    K=T^17+I^2,
    pd_T I=1,

as left T-modules, and proves (4) is left-T split. In particular
X is a split summand of K despite being nonprojective. Sections1--2
apply to every finite right coefficient family. Therefore

    every actual balanced operator is h tensor id,
    Delta_C=0 for every right T-module C.                   (13)

The source note also proves Tor_1^T(S_e,I)=k and records the actual
R-module extension associated with its tensor calculation. These
nonzero Tor groups do not contradict (13). They concern a different
exact sequence, while (4) and the separating inclusion X -> K are
split as left-T maps. No vanishing of coefficient Tor is inferred.

More concretely, with mu_C:C tensor I -> C, the supplied pushout
construction gives

    U_C = P0^(rank mu_C)
          +Y^(dim ker mu_C)+P1^(dim coker mu_C),
    ker mu_C=Tor_1^T(C,k_epsilon),
    X_C has spaces (C tensor I,C,C),
       with a=mu_C, a'=identity, b=0.                        (14)

Thus Tor_1(C,k_epsilon) records the Y summands in the ordinary
source. It does not create an additional evaluation operator.
Tor_1(C,I), which may also be nonzero, is not that multiplicity.

## 5. Basicness can still be proved without projectivity of I

For this particular R, the maps needed for a nilpotent correction
ideal follow from (14). First

    rho_D Hom_R(X_C,U_D)=0 for every C,D.                    (15)

Indeed X_C is killed by J_R and its a' map is an isomorphism. For
a map into P0, a possible directed vertex1 part alpha a+beta b
would multiply a coefficient-row vector t by (alpha+beta f)t.
The independence of 1 and f in T forces alpha=beta=0. The same
coefficient-annihilation test excludes the directed identity of P1.
The a' equation excludes independent terminal c,d outputs. The
remaining images in P0 or P1 are coefficient-row valued, and rho
kills those rows. A map X_C -> Y has zero top image because
X_C b=0 whereas the top of Y has nonzero b image. It therefore
lands in rad Y, which rho also kills. This proves (15) for every
summand in (14).

Second, rho_C:U_C -> X_C induces an isomorphism on ordinary tops.
At vertex0 both tops are C tensor I; at vertex1 both are
C/im mu_C; there is no vertex2 top. These identifications are the
natural maps in the supplied pushout, not only equal dimensions.
Consequently

    K_C is contained in U_C rad R.                          (16)

For a finite coefficient list, a zero-operator map (8), modulo
ordinary radicals, now has only its second-to-first block. This
uses (15) for its first-to-first block and (16) for both blocks
landing in K_D. Hence a product of two such maps lands in the
ordinary radical. R-linearity implies that a product of 2L is zero
whenever (rad R)^L=0. The zero-operator ideal is nilpotent.

It follows that the balanced construction preserves and reflects
indecomposability, and preserves the residue division algebra of
each finite coefficient module. Distinct indecomposable coefficient
modules give distinct indecomposable balanced modules, since an
isomorphism would induce an isomorphism of their operators. Every
nonzero E_C is noninflated: K contains a regular T summand, so
K_C is nonzero. In particular the named coefficient modules eT,
fT,S_e,S_f,fT/kw give split indecomposable balanced modules, without
requiring a census or choosing a completed generator. Here End_T(fT)
is k[w]/(w^2), and the other four coefficient endomorphism rings
are k; for fT/kw the nonzero t arrow forces the two scalar vertex
endomorphisms to agree.

This establishes the actual operator and basicness prerequisites
for a Hom matrix. It does not compute a new matrix or infer finite
global dimension. The unbuffered return and any image completion
are separate source constructions; they are not settled by the
mere presence of nonzero Tor or by this operator theorem alone.

## Canonical implications

This construction supplies the stated coefficient-input boundary for the
balanced evaluator. The general return theorem applies to the unbuffered
generator and its X completion, not to arbitrary source multiplications
or to the further completion retaining J1. No CDC counterexample is
obtained. The arguments remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `aff273da23d130872ed8056e5b6aa61e53b9cda4878b89ba71832e2aba747760` before date, link, and
record normalization.
