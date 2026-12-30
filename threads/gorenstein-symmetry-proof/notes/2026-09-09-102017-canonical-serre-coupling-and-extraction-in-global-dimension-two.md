# Serre coupling and a projective-dual extraction branch in global dimension two

Date: 2026-09-09T10:20:17+09:00
Agent: /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; independently checked and finalized by /root
Status: proved/agent; independently audited.
Origination: /root/gsc_n2 proposed the derived Serre coupling and
projective-dual extraction; the full action, splitting scope, and
all homological degrees were independently checked here.

## 1. Canonical setting and the additional hypothesis

Let A be finite-dimensional over any field, T=(D A)_A with
pd(T)=2, and W the canonical kernel of the minimal right
add(T)-approximation of the second cosyzygy Z2 of A. Write

    S=End_A(W)/[injective factorizations],
    E=Ext_A^1(W,W), alpha:A->S,
    E0=D W, F=coker(phi_E0), G=ker(phi_E0).

Assume gl.dim(S)<=2 and W is nonzero. No surjectivity of alpha
is assumed. All modules are finite; derived complexes have
cohomological grading. Thus Tor_j occurs in degree -j.

The canonical input is the full evaluation sequence

    0 -> G -> E0 --phi_E0--> E0** -> F -> 0,           (1)

together with

    F=D(S_alpha), G=D(E_right),
    Ext_A^1(F,A)=0, Ext_A^2(F,A)=G*,
    Ext_A^{>0}(G,A)=0.                               (2)

Here star means the appropriate A-dual. In (2), F and G are
left A-modules and the right action on E is restricted along
alpha. The group E is a full S-bimodule, with target pushout
on the left and source pullback on the right. The corresponding
right S-actions on F and G are checked in Section 2.

We also use the established grade and kernel properties

    Hom_A({}_alpha E,A)=0,
    pd(W)<=2, W in (D A)^{perp>0},
    Ext_A^{n}(W,Y)=0 for n>=2 and Y in (D A)^{perp>0}.

Minimal W has no injective summand. Nonzero W implies E is
nonzero, by the classical tilting completion argument recorded
in [the hereditary extraction proof](2026-09-09-091240-hereditary-canonical-endomorphisms-force-a-rigid-summand.md). The right module
E is injectively generated, so G is torsionless. Consequently
G* is nonzero.

## 2. The full S-action needed for the derived calculation

Let V=D Z2=Omega^2({}_A D A). The finite Tor calculation gives

    D F=Tor_1^A(V*,D A)=underline End_left(V).

Under duality this last vector space identifies with S. The
right A-action already tracked in the evaluation proof is

    w a=w alpha(a).

There is also an actual left S-action. A representative s in S
acts on V by D s and on V* by precomposition with D s. On a
Tor cycle h:V->V this sends

    h |-> h(D s).

Writing h=D w gives h(D s)=D(s w). Hence the identification is
an S--A bimodule identification

    D F = {}_S S_alpha,
    F = {}_alpha(D S)_S.                             (3)

Maps factoring through projectives act trivially on the Tor
quotient, so representatives of the costable action do not
introduce an ambiguity.

For G, there is a direct natural description valid before any
choice of stable representatives:

    ker(phi_(D W))=D(W/Tr_(D A)(W)).                  (4)

Indeed a functional on W belongs to this evaluation kernel
precisely when it annihilates the image of every map D A->W;
dualizing these maps identifies them with every map D W->A.
The canonical identification E=Ext^1(W,W)=W/Tr_(D A)(W) is
natural in the target copy of W. Therefore (4) identifies G
with D E as a left A--right S module, where its right S-action
is dual to the target action on E.

The evaluation sequence is natural under the actual algebra
End_A(W), acting on D W. Its evaluation kernel and cokernel
factor through S. The connecting isomorphism in (2) is therefore
equivariant for the induced LEFT S-actions after taking A-duals.
In particular the S-module H^2 occurring below is the actual
G*=Hom_A(G,A) with this action, not just an isomorphic vector
space. One can verify the connecting map from the two short
exact sequences splitting (1): its only additional vanishing
is the canonical Ext_A^1(E0,A)=0.

## 3. Derived coinduction and Serre duality

Set

    C=RHom_A({}_A S,A),
    nu=D S tensor_S^L -, K=nu^(-1) C.

The complex C is left S--right A. Since S has finite global
dimension, nu is its Serre equivalence on the bounded derived
category of finite left S-modules, with inverse RHom_S(D S,-).
Derived restriction--coinduction adjunction and (3) give

    K=RHom_S(D S,C)=RHom_A(F,A).

Because id(_A A)=2 and (2) holds, its only cohomology is

    H^0(K)=F*, H^1(K)=0, H^2(K)=G*.                  (5)

These are the actual left S-modules identified in Section 2.

Similarly, regard D E as a full S-bimodule. Its restriction on
the left to A is G. Adjunction and semi-Gorenstein-projectivity
give

    RHom_S(D E,C)=RHom_A(G,A)=G*[0].                 (6)

Serre duality, followed by finite tensor--Hom duality, gives

    RHom_S(D E,nu K)
       = D RHom_S(K,D E)
       = E tensor_S^L K.                             (7)

For the last identity take a bounded finite projective model
for K; finite global dimension guarantees that one exists.
The right S-action on the input D E makes the output in (7)
a left S-module, exactly the left action on the tensor factor
E. Thus (6)--(7), with C=nu K, prove

    E tensor_S^L K = G*[0] in D(S-left).              (8)

The unsplit identities are also natural for the remaining
right A-actions. The conclusions below need only their stated
left S-module structure.

## 4. The truncation splitting and its precise scope

The truncation triangle from (5) is

    F* -> K -> G*[-2] -> F*[1].

Its connecting map belongs to Ext_S^3(G*,F*)=0. Hence it splits
in the derived category of left S-modules:

    K = F* direct-sum G*[-2].                        (9)

This splitting is not asserted to preserve the right A-action.
Global dimension two for S does not, by itself, give a splitting
in the derived category of S--A bimodules. Forgetting that right
action is sufficient for all the following statements.

Substitute (9) into (8). The first tensor summand has cohomology
Tor_j(E,F*) in degree -j. The second has Tor_j(E,G*) in degree
2-j. Since (8) is concentrated in degree zero, this proves

    Tor_0^S(E,G*)=Tor_1^S(E,G*)=0,
    Tor_j^S(E,F*)=0 for every j>0,
    G* = (E tensor_S F*) direct-sum Tor_2^S(E,G*)      (10)

as left S-modules. The degree-zero isomorphism depends on the
choice of splitting. No claim of an S--A bimodule splitting is
made.

## 5. F* is projective over S

The actual bimodule structure in (3) gives an elementary exact
sequence of left S-modules

    0 -> F* -> Hom_k(D S,A)
      --d--> Hom_k(A tensor_k D S,A),
    d(f)(a tensor x)=f(a x)-a f(x).                   (11)

Its kernel is exactly the space of A-linear maps. The right
S-action on D S commutes with its restricted left A-action,
so d is left S-linear. The two Hom spaces are finite free left
S-modules: they identify with

    S tensor_k A,    S tensor_k Hom_k(A,A),

respectively. Thus F* is a second syzygy over S. Global
dimension at most two forces it to be projective. This proves
more than the Tor vanishing concerning F* in (10).

Let J_S=H^0(C)=Hom_A(S,A). Applying nu to (9) and taking
degree-zero cohomology gives a left S-module decomposition

    J_S = nu(F*) direct-sum Tor_2^S(D S,G*).          (12)

Here nu(F*)=D S tensor_S F* is an injective left S-module,
because F* is projective. If F* is nonzero, this injective
summand is nonzero as well.

## 6. Extraction when F* is nonzero

By the canonical target grade and ordinary adjunction,

    Hom_S(E,J_S)=Hom_A({}_alpha E,A)=0.

Suppose F* is nonzero. Choose an indecomposable injective
D(e S) occurring in the nonzero injective summand nu(F*) of
(12), where e is primitive in S. Then

    Hom_S(E,D(e S))=D(e E)=0,

so the entire target row e E is zero.

The ideal of injective factorizations in End_A(W) is inside
its radical: an invertible map of a noninjective indecomposable
factoring through an injective would make that indecomposable
injective. The usual matrix-block description extends this to
all summands and multiplicities. Hence the primitive e lifts
across this nilpotent ideal to a primitive idempotent of End(W).
It determines an actual noninjective indecomposable summand W_e
of W, with

    Ext_A^1(W,W_e)=e E=0.

The canonical higher-Ext vanishing supplies

    Ext_A^n(W,W_e)=0 for all n>0,
    pd(W_e)<=2, W_e in (D A)^{perp>0}.               (13)

In particular W_e is self-orthogonal. No positive Hom from G
to the particular injective summand in (12) is needed: every
primitive idempotent of S already corresponds to a nonzero
noninjective summand of the minimal canonical W.

Thus a nonzero canonical W with gl.dim(S)<=2 and F* nonzero
gives the same finite-pd Boundedness and left ARC witnesses as
the preceding hereditary extraction theorem.

## 7. The exact remaining derived alternative

If F*=0, (9) and (8) reduce to

    K=G*[-2],
    E tensor_S^L G* = G*[2],                         (14)

where G* is nonzero under the standing nonzero-W hypothesis.
Equivalently, Tor_0(E,G*)=Tor_1(E,G*)=0 and
Tor_2(E,G*) is isomorphic to G* as a left S-module.

This is an actual canonical coupling, with specified module
actions and degrees. It is not claimed to force G*=0 or to
be realizable by a nonzero canonical W. The splitting and
projectivity arguments require gl.dim(S)<=2; no conclusion
about finite injective dimension of E0** is used or asserted.

All statements hold over the original field. This note supplies
a conditional extraction branch and a precise residual derived
identity, not a resolution of a classical conjecture.

## Canonical implications

Claim 97 extends extraction to stable endomorphism algebras of global
dimension at most two when the actual evaluation cokernel has nonzero
A-dual. The other branch retains the specified canonical G* and its
bimodule provenance; replacing it by an arbitrary module satisfying a
derived tensor return would discard necessary hypotheses. Claim 91 gains
the full right-S action on the evaluation cokernel and the equivariant
second-Ext identification. No nonzero canonical occurrence or additional
classical resolution is asserted. No algebra computation or data output
was used.
