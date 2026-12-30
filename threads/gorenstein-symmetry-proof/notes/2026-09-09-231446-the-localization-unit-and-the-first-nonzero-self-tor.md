# The localization unit and the first nonzero self-Tor

Date: 2026-09-09T23:14:46+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; no GSC resolution
Provenance: this agent found the unit-filtration argument, its direct top-projection proof and the c=1 multiplication-kernel sequence. /root independently checked them and proposed the general top-gap formulation proved below. /root/fresh_arc_route independently audited the complete unit, gap, filtration, multiplication and bimodule-splitting proof.
Full-text audit: /root checked Sections 1--5, including the general gap, direct fiber proof, action-correct direct summand and convergence; no correction requested.

Let A be finite-dimensional over an arbitrary field k. Retain the actual canonical setup

    T=DA, n=pd(T_A)=id(_A A)<infinity,
    U=RHom_right-A(T,A), K=U tensor_A^L T,
    K -> A --eta--> R -> K[1].                       (1)

Here A->R is the canonical dg homological epimorphism, not a chosen graded cohomology quotient. U retains target-left and source-right actions. The actual multiplication and unit satisfy

    mu:R tensor_A^L R -> R is an isomorphism,
    eta tensor id and id tensor eta are its inverses. (2)

The cohomology of R is finite-dimensional in each degree and bounded above. When R is nonzero, put

    c=sup H*(R), 1<=c<=n-1,
    Q=H^c(R), S=H^0(R).

The tensor conclusions below use the genuine unital homological epimorphism in (2). They hold for any such homological epimorphism from an ordinary algebra with the same cohomological bound. The DA input supplies exactly this object and the stated range in the GSC application; no arbitrary partial-tilting object is substituted for it.

## 1. The square of the actual top projection is zero

Take the canonical highest-cohomology projection in D(A^e),

    pi:R -> Q[-c].

Its composite with eta is zero, because A and Q are ordinary bimodules and

    Hom_D(A^e)(A,Q[-c])=Ext_(A^e)^(-c)(A,Q)=0.

Since eta tensor id is an isomorphism by (2), it follows that

    pi tensor pi:R tensor_A^L R
          -> (Q tensor_A^L Q)[-2c]
    is the ZERO morphism in D(A^e).                 (3)

This uses the map from the unit, not just an abstract isomorphism between the two objects in (2).

Set Y=R[c], so Y is in D^(<=0), and let V be the fiber of Y->Q. Then V is in D^(<=-1). Factoring

    Y tensor Y -> Q tensor Y -> Q tensor Q

shows that its fiber F lies in D^(<=-1): the two individual fibers are V tensor Y and Q tensor V. Thus the map is an isomorphism on H^0 and a surjection on H^(-1). It is zero by (3). Consequently

    Q tensor_A Q=0,
    Tor_1^A(Q,Q)=0                                  (4)

for EVERY c>0, including c=1<n-1. All tensor products without an L in (4) are ordinary, and Tor uses the right action of the first Q and the left action of the second.

This settles the first-self-Tor boundary deliberately left open in GSC claim 105. No assumption that the canonical top comes from the highest Ext of T is needed.

## 2. The functorial bar filtration is exhausted in degree zero

There is a useful stronger filtration statement. The two-sided A-bar construction has term

    R tensor_k A^(tensor p) tensor_k R

at bar length p>=0, placed in cohomological shift [p]. Filter its direct-sum total complex by bar lengths at most p. The internal differential preserves length and the bar differential lowers it. Taking internal cohomology and then bar homology gives

    E2_(p,q)=direct_sum_(i+j=q)
                 Tor_p^A(H^i R,H^j R)
        => H^(q-p)(R tensor_A^L R),
    d_r:(p,q)->(p-r,q-r+1).                         (5)

One may replace R for this construction by its bounded-above smart truncation as an A-bimodule complex; c>=0 ensures that eta factors into this truncation. It is not necessary to claim that this truncation is a dg subalgebra. Inclusion into the original dg algebra identifies its derived tensor and the multiplication on cohomology. With both coefficient complexes bounded above by c, each total degree has only finitely many bar lengths. On E2, q<=2c, so a fixed q-p has finitely many p; for fixed q, the pairs i+j=q with i,j<=c are finite too. Thus this filtration converges with a finite filtration in each abutment degree, even when R has unbounded negative cohomology. No product totalization is substituted for the bar realization.

The unit eta on the first coefficient induces a filtered map

    Bar(A,A,R) -> Bar(R,A,R).                        (6)

The source E2 page is concentrated at p=0, since Tor_p^A(A,H^qR)=0 for p>0. Its abutment filtration is therefore entirely F_0. On underlying derived tensors, (6) is the isomorphism eta tensor id of (2). Functoriality forces F_0 of the target abutment to contain its whole cohomology. Therefore

    E_infinity_(p,q)=0 for every p>0.               (7)

In particular, the permanent top Tor_1 entry vanishes without imposing a positive total-degree condition. This independently proves the new part of (4).

## 3. The general top-gap theorem

Let 1<=g<=c and suppose

    H^(c-1)R=...=H^(c-g+1)R=0.

This condition is empty for g=1. Put P=H^(c-g)R. Then

    Tor_i^A(Q,Q)=0 for 0<=i<=g,                     (8)

and there is an exact sequence of A-bimodules

    0 -> Tor_(g+1)^A(Q,Q)
      -> P tensor_A Q direct_sum Q tensor_A P
      --multiplication--> H^(2c-g)R -> 0.           (9)

The last map is the sum of the two actual cohomology products. The first map is the d_(g+1) edge in (5), with compatible choices of the usual spectral-sequence signs.

To prove this, the gap implies that every internal row strictly between 2c-g and 2c is zero. The entries Tor_i(Q,Q) at (i,2c), for 1<=i<=g, therefore have neither an incoming differential nor a possible nonzero outgoing differential. They vanish by (7); i=0 vanishes because total degree 2c exceeds c. The entry at (g+1,2c) has just one possible nonzero outgoing differential, to (0,2c-g), and no incoming one. Equation (7) says that this d_(g+1) is injective. There are no other possible incoming differentials to (0,2c-g). Its quotient is the entire abutment in degree 2c-g, again by (7). The p=0 edge followed by mu is precisely ordinary multiplication of the cohomology classes. This proves (9), with both outer A-actions retained.

There is also a direct fiber proof of the vanishing and exact sequence. Now V=fib(Y->Q) lies in D^(<=-g). The fiber F of Y tensor Y->Q tensor Q is the homotopy pushout of V tensor Y and Y tensor V over V tensor V. Since the overlap is in D^(<=-2g),

    F belongs to D^(<=-g),
    H^(-g)F=P tensor_A Q direct_sum Q tensor_A P.

Use the zero map (3) in the fiber triangle. Its cohomology sequence gives (8) and

    0 -> Tor_(g+1)(Q,Q) -> H^(-g)F
       -> H^(-g)(Y tensor Y) -> 0.

The last cohomology is H^(2c-g)R by (2). Choosing the standard shift identifications, or using the p=0 edge in (5), identifies the last map with that in (9). No injective-dimension or flatness assertion over A^e is used.

If g<c, then 2c-g>c, and (9) simplifies to

    Tor_(g+1)^A(Q,Q)
       = P tensor_A Q direct_sum Q tensor_A P.      (10)

In particular, with no further gap assumption, c>=2 gives

    Tor_2^A(Q,Q)
       = H^(c-1)R tensor_A Q
           direct_sum Q tensor_A H^(c-1)R.

These are isomorphisms furnished by (9), not ordinary products identified with a Tor group without a connecting morphism.

## 4. The c=1 return, and the isolated positive-degree case

If g=c, the only positive cohomology of R is Q in degree c. Then P=S and H^(2c-g)R=Q, so (9) becomes

    0 -> Tor_(c+1)^A(Q,Q)
      -> S tensor_A Q direct_sum Q tensor_A S
      --(s tensor q,q' tensor s') |-> s q+q' s'--> Q
      -> 0.                                        (11)

In particular (11) always applies when c=1, irrespective of n. Thus the remaining c=1<n-1 case now has both first-Tor vanishing and an exact description of second self-Tor.

The kernel in (11) contains a canonical direct A-bimodule summand isomorphic to Q. Its inclusion is

    q |-> (1_S tensor q, -q tensor 1_S),             (12)

and multiplication of the first component maps the kernel back to Q and retracts this inclusion. Both maps are A-bilinear: balancing identifies alpha(a) tensor q with 1 tensor a q, and q tensor alpha(a) with q a tensor 1, for the actual map alpha:A->S. No surjectivity of alpha is needed. Transporting (12) through the injection in (11) proves

    Q is a direct A-bimodule summand of
    Tor_(c+1)^A(Q,Q).                               (13)

Since Q is nonzero, its first nonzero self-Tor is exactly degree c+1 in this isolated-positive-degree case. In particular, at c=1 the second self-Tor cannot vanish.

Finite-dimensional duality also gives

    Ext_left-A^i(_A Q,D(Q_A))=0 for 0<=i<=g.

When g=c, Ext_left-A^(c+1)(Q,D(Q_A)) contains DQ as a direct summand, with the dual outside actions. This uses Q's right action to form the LEFT module D(Q_A), and does not exchange the two regular A-duals.

## 5. The first Hochschild group also vanishes in top degree one

This refinement was proposed by /root and independently audited by
/root/fresh_gsc_route and /root/fresh_arc_route. Write B for the ordinary
base algebra. Suppose there is an ordinary finite-dimensional algebra E
and the actual unit-induced trace triangle

    HH(E) -> HH(B) -> Tr_B(R).

This is the trace triangle established for the canonical DA localization,
and for the full finite-pd Wakamatsu localization in HI105. If H=H^c(R)
with c>0, then

    HH_0(B,H)=HH_1(B,H)=0.

In particular the first-group assertion includes c=1.

Use a bounded-above B-bimodule representative of R and filter its coefficient
bar complex by bar length p. The spectral sequence has
E2_(p,q)=HH_p(B,H^qR), total degree q-p. Its diagonals are finite since
q<=c and p>=0, and the unit respects its increasing filtration.
The source HH(B) has coefficient degree zero only. Its total-degree-zero
homology is therefore entirely in filtration F_0. Since E is ordinary,
H^1 HH(E)=0, so the displayed triangle makes H^0 HH(B)->H^0 Tr_B(R)
surjective. Hence the latter homology is also entirely F_0.

The (0,c) entry is permanent, and the trace triangle makes its positive
abutment degree vanish. This gives HH_0(B,H)=0. The (1,c) entry is also
permanent: an outgoing higher differential would have negative bar length,
and an incoming one would have coefficient degree greater than c. For
c>=2 its total degree is positive and vanishes. For c=1 it is the
filtration-one associated graded piece of H^0 Tr_B(R), which is zero by
the unit-induced surjectivity above. This proves the strengthened assertion.

A nonpositive Hochschild bound alone does not supply that surjectivity.
The conclusion is over B; transfer of HH_1 to H^0(R) requires a separate
argument. The ordinary-algebra trace triangle and its two-algebra bar proof
are in [the Wakamatsu trace note](../../homological-implications/notes/2026-09-09-224608-wakamatsu-localization-and-highest-self-extension-traces.md),
sections 2--3, with its checked Iyama--Yang and Keller source locators.
No new literature ingredient is used here.

## 6. The earlier coefficient example fails the new return at A=S

This refinement was proved by /root/fresh_gsc_route and independently
checked by /root against the explicit injective resolutions below.

Use exactly the existing fixture in [the tensor-Kronecker construction](2026-09-09-102418-a-derived-tensor-return-without-the-canonical-dual-coupling.md): over C, K is the two-arrow Kronecker algebra, sigma fixes the vertices and a and negates b, B=(DK)_sigma, S=K tensor_C K, and E=B tensor_C B. The established ordinary tensor B tensor_K B is zero. This paragraph tests the new necessary summand condition E | Tor_2^S(E,E) for the attempted ordinary base A=S; it does not exclude an unrelated canonical base and action.

As LEFT K-modules, the projectives have dimension vectors P1=(1,2), P2=(0,1), and the injectives are I1=(1,0), I2=(2,1). Their resolutions are

    0 -> P2^2 -> P1 -> I1 -> 0,
    0 -> P2^3 -> P1^2 -> I2 -> 0.

The right twist of B fixes the vertex types, so the left-module structure of B tensor_K^L B is that of nu_K(DK), where nu_K=DK tensor_K^L -. Its degree-zero cohomology is zero by the established ordinary tensor vanishing. Consequently the induced maps I2^2->I1 and I2^3->I1^2 are surjective. Their kernels

    J1=nu_K(I1)[-1], J2=nu_K(I2)[-1]

have dimension vectors (3,2) and (4,3). The Serre equivalence for the finite-global-dimension algebra K preserves endomorphism rings, so End_K(J1)=End_K(J2)=C. Thus these are indecomposable modules, and Tor_1^K(B,B)=J1 direct_sum J2 as left K-modules.

The Tor Kunneth formula gives, as LEFT S-modules,

    Tor_2^S(E,E)=direct_sum_(i,j in {1,2}) J_i tensor_C J_j.

Each displayed tensor is indecomposable because its endomorphism algebra is End_K(J_i) tensor_C End_K(J_j)=C. Their total dimensions are 25,35,35,49. In contrast E as a left S-module is DS, whose four indecomposable injective summands I_i tensor_C I_j have total dimensions 1,3,3,9. Krull--Schmidt therefore gives no common nonzero summand between E and Tor_2^S(E,E). In particular E is not a left S-module summand of Tor_2^S(E,E), and hence cannot be an S-bimodule summand.

Thus the old coefficient fixture fails the new c=1 unit-return condition when A=S. Its earlier ordinary/first self-Tor and Hochschild vanishings remain valid. No exclusion for a different ordinary base A mapping to S is asserted.

## 7. Scope and comparison with the previous bound

The earlier actual-top proof used only the cohomological amplitude of R tensor R and left Tor_1(Q,Q) open at c=1<n-1. Equations (3)--(7) use the previously unused unit map and remove that gap. HI claim 88 had already established the first two self-Tor vanishings for the highest-Ext coefficient of a finite-pd self-orthogonal module. The present result works for the actual highest cohomology of R, even when it is below that highest-Ext degree, and identifies the next Tor group from the neighboring cohomology and actual multiplication.

The known three-vertex generic localization with H^0R=A, H^1R=Q and Q tensor_A^L Q=Q[2] is consistent with (11): its multiplication kernel is Q. It still lacks the canonical DA regular-dual annihilation and is not a GSC counterexample. It is only a check on the new formula, not a replacement for the canonical object in the argument.

The result does not make Q zero. In the c=1 branch it instead forces a nonzero second self-Tor containing Q itself. The complementary regular-dual windows and the bar-unit obstruction of GSC claim 105 remain in force. No finite nonzero module with vanishing entire regular dual has been extracted.

## Canonical implications

GSC106 records the unit and top-gap theorem for ordinary-base dg homological
epimorphisms. GSC104 and HI105 now include first Hochschild homology
vanishing for every positive top degree. The c=1 first-Tor boundary is
closed; the nonzero next Tor and the unresolved finite regular-orthogonal
module extraction remain. This adds no classical resolution or novelty
certification. No computation data was produced.
