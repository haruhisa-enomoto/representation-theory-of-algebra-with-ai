# The two-sided trace tensor and its first Tor

Date: 2026-09-14T01:22:44+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over any field k, W=DA, and put

    I = tr_(Aop)(W,A),       J = tr_A(W,A),
    K = D(A/I),              K' = D(A/J),
    U = W/K = DI,            V = W/K' = DJ,
    E = Hom_A(W,A),          N = W tensor_A W.

The [injective-cogenerator calculation](../../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md)
identifies K with the evaluation kernel of the left module W
and K' with that of the right module W. These are bimodule
identifications. No Ext hypothesis is used until section 3.

The two quotients U and V of W recover the ordinary square, but their
derived tensor has an explicit first-degree defect. Under the
Tachikawa hypothesis the ordinary square splits off as a
bimodule-derived summand; the first-degree defect still remains.

## 1. Ordinary compatibility of the two traces

Give E its canonical actions (a h b)(w)=h(w a)b. Finite
duality identifies h with a right-linear map h^vee:W->A by

    psi(h^vee(phi)) = phi(h(psi)).

The two evaluations are

    mu_L: W tensor_A E -> A,       w tensor h |-> h(w),
    mu_R: E tensor_A W -> A,       h tensor w |-> h^vee(w).

Their images are J and I respectively. They satisfy the
Morita-context identities

    mu_L(w,h) w' = w mu_R(h,w'),
    mu_R(h,w) h' = h mu_L(w,h').                            (1)

For the first identity, evaluate both sides on an element of
A and use left linearity of h and the displayed definition
of h^vee. For the second, evaluate the two maps in E on
psi in W and apply h' to the first identity. Consequently

    J W = W I,          I E = E J.                         (2)

These identities do not identify I with J.

The maps into N induced by either evaluation kernel vanish:

    W tensor_A K -> W tensor_A W is zero,
    K' tensor_A W -> W tensor_A W is zero.                  (3)

Indeed their finite duals are restriction of regular Hom to
the corresponding evaluation kernel. Right exactness of tensor,
first on one side and then on the other, gives a natural
bimodule isomorphism

    N -> V tensor_A U.                                    (4)

In particular (4) is not a derived-Tor vanishing assertion.

## 2. Two independent contributions to the first mixed Ext

There is a natural monomorphism of k-vector spaces

    Hom_A(U,A/J) direct_sum Hom_A(K,J)
        -> Ext_A^1(U,J).                                  (5)

This holds without any Ext-vanishing assumption. To prove it,
use the two short exact sequences

    0 -> K -> W -> U -> 0,
    0 -> J -> A -> A/J -> 0.

Every map W->A kills K and has image in J. Therefore
Hom_A(U,A)=Hom_A(W,A)=Hom_A(W,J)=E, and both the relevant
restriction and quotient maps from these Hom groups are zero.
The connecting maps give injections

    delta_t: Hom_A(U,A/J) -> Ext_A^1(U,J),
    delta_s: Hom_A(K,J)   -> Ext_A^1(U,J).

Their images are disjoint. After pushing an extension out
along J->A, delta_t becomes zero. The image of delta_s becomes
the composite of the injective map Hom_A(K,J)->Hom_A(K,A)
with the connecting map

    delta_A: Hom_A(K,A) -> Ext_A^1(U,A).

The latter is injective because Hom_A(W,A)->Hom_A(K,A) is
zero. This proves (5).

Dualizing (5) yields the jointly surjective map

    Tor_1^A(V,U)
      -> (K' tensor_A U) direct_sum (V tensor_A K).         (6)

Here D Ext_A^1(U,J)=Tor_1^A(DJ,U), and the duals of the
two Hom groups in (5) are the displayed tensor products.
Thus (6) is stronger than two unrelated quotient maps.

If A is local and not self-injective, I and J are both
nonzero proper ideals. Nonzeroness follows by composing a
simple top quotient of W with a simple submodule of the
regular module, on each side. If either trace were all of A,
a surjection from a finite sum of W onto the corresponding
regular module would split and make A self-injective.

Consequently K,K',U,V are all nonzero in this case. Between
any two nonzero finite modules over a local algebra there
are at least dim_k(A/rad A) independent maps: use a simple
top quotient of the source and a simple submodule of the
target. Applying this to the two groups in (5) gives

    dim_k Ext_A^1(DI,J) >= 2 dim_k(A/rad A),
    Tor_1^A(DJ,DI) != 0.                                 (7)

This is an unconditional local-algebra statement, not an
example satisfying the Tachikawa hypothesis.

## 3. The exact remaining first-Ext quotient

Now assume just Ext_A^1(W,A)=0. Set

    rho: Hom_A(K,A) -> Hom_A(K,A/J),      postcomposition,
    sigma: Hom_A(W,A/J) -> Hom_A(K,A/J),  restriction.

There is an exact sequence of k-vector spaces

    0 -> Hom_A(U,A/J) direct_sum Hom_A(K,J)
      -> Ext_A^1(U,J)
      -> im(rho) intersect im(sigma) -> 0.                 (8)

Under this first-Ext hypothesis, delta_A from section 2 is
an isomorphism. Push an extension xi in Ext_A^1(U,J) out
along J->A and write its image uniquely as delta_A(f),
where f:K->A. Map xi to rho(f). Naturality and the two long
exact sequences show that rho(f) belongs to im(sigma).
Indeed delta_(A/J)(rho(f)) is zero, and the kernel of
delta_(A/J) is exactly im(sigma).

Conversely, if rho(f) belongs to im(sigma), then delta_A(f)
maps to zero in Ext_A^1(U,A/J), so it lifts to a xi. This
proves surjectivity onto the intersection. If rho(f)=0,
then f lands in J, and subtracting delta_s(f) leaves an
element in im(delta_t). Section 2 proved that the two
subspaces are disjoint. This verifies all of (8).

Equation (8) determines the first mixed Ext by finite Hom
spaces and ordinary restriction maps. It does not make that
group vanish under all-degree Tachikawa vanishing.

## 4. The degree-zero summand splits in the bimodule-derived category

Assume now Ext_A^{>0}(W,A)=0, equivalently
Tor_{>0}^A(W,W)=0. Then there are isomorphisms in the derived
category of A-bimodules

    V tensor_A^L U ~= N direct_sum T,       H^j(T)=0 for j>=0,
    RHom_A(U,J)   ~= E direct_sum DT,      H^j(DT)=0 for j<=0. (9)

These are existence statements for compatible splittings,
not a choice-free functorial splitting of all complexes.

Here is a proof retaining both actions. The complex
W tensor_A^L K is nonpositive. Its map to
W tensor_A^L W=N has zero H^0 by (3), and therefore is zero
in the bimodule-derived category. We use the standard
t-structure fact that a map from a nonpositive complex to
an ordinary module is determined by its map on H^0.
The triangle obtained by tensoring K->W->U consequently splits:

    W tensor_A^L U ~= N direct_sum (W tensor_A^L K)[1].     (10)

Let alpha:K' tensor_A^L U -> W tensor_A^L U be induced by
K'->W, and project (10) onto N. The composite has zero
H^0: its ordinary tensor map factors through the second
zero map in (3), using the surjection W->U. Its source is
nonpositive, so the same t-structure argument makes this
composite zero as a bimodule-derived morphism.

The cone of alpha is V tensor_A^L U. Since alpha has zero
component in N under (10), its cone splits as N plus the
cone of its other component. Call the latter T. That other
component has nonpositive source and target concentrated
in degrees at most -1, so its cone has no cohomology in
degrees at least zero. This proves the first line of (9).
Finite k-duality and tensor-Hom adjunction, with DV=J,
give the second. Its degree-zero identification
Hom_A(U,J)=E also follows directly from the two trace
factorizations in section 2.

The bimodule assertion can be computed using resolutions
by finite projective A-bimodules: they are projective on
either restricted side, and all cohomological bounds above
hold before forgetting either outer action. No lift of an
action to a minimal one-sided resolution is assumed.

## Canonical implications

The two-sided calculation strengthens the trace description:
the degree-zero square is a genuine bimodule-derived summand,
and (5)--(8) identify unavoidable first-degree contributions
of the two evaluation kernels. For a local non-self-injective
algebra, passing to the two trace pieces cannot yield an
ordinary derived tensor product, by (7). Under a hypothetical
local Tachikawa counterexample, this nonzero negative part
would coexist with the split degree-zero summand in (9).

No argument here forces either evaluation kernel, either
trace quotient, or T to vanish. The universal proof still
needs an independent argument; the ordinary Morita-context
identities and the splitting do not supply it. No new
literature inputs, computation engine, data files, manuscript
edits, or novelty claim are involved.
