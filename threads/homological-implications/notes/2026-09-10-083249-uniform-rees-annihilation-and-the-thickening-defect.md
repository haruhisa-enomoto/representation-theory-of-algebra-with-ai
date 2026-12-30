# Finite injective dimension gives a uniform Rees annihilator

Date: 2026-09-10T08:32:49+09:00
Agent: /root/fresh_nakayama_route; independently audited and consolidated by /root and /root/fresh_arc_route
Status: proved/agent; /root and /root/fresh_arc_route independently audited the full proof and reported passes. This does not resolve Strong Nakayama or Gorenstein symmetry.

## 1. Statement and module sides

Let A be a finite-dimensional k-algebra over any field and assume id(_A A)=n<infinity. Write J=rad A, S=k[t], and

    R=sum_(d in Z) J^d A t^(-d) subset A[t,t^(-1)],

where J^d A=A for d<=0. Then R is finite free over S and R[t^(-1)]=A[t,t^(-1)]. All modules below are LEFT modules unless a side is specified. Put

    omega=Hom_S(R,S),
    (r f)(x)=f(xr).

There exists an integer a>=0, depending only on A and this Rees algebra, such that

    t^a Ext_R^i(L,R)=0 for i>n+1                    (1)

for every left R-module L. For finite S-free left R-modules L, the same a gives the sharper assertion

    t^a Ext_R^i(L,R)=0 for i>n.                     (2)

More precisely there is a bounded complex T, in cochain degrees 0,...,n, whose terms are finite direct sums of direct summands of omega, and maps in D(R-Mod)

    R --f--> T --g--> R,   gf=t^a id_R.            (3)

Thus t^a id_R is zero after quotienting the derived category by thick(omega). The actual factorization (3), rather than that quotient phrase alone, is the input for (1)–(2).

## 2. Lifting the finite generic injective resolution

Choose a finite injective resolution of the LEFT regular A-module

    0 -> A -> I^0 -> ... -> I^n -> 0.

Each finite injective I^i is a direct sum of modules D(e_j A), for primitive idempotents e_j of A. Every e_j belongs to R because the degree-zero part of the extended Rees algebra contains A. The bimodule omega has its usual right action

    (f r)(x)=f(rx).

Consequently omega e_j is a left R-module and, after inverting t,

    (omega e_j)[t^(-1)] = D(e_j A) tensor_k k[t,t^(-1)].

Let T^i be the corresponding finite sums of omega e_j. The differentials of the generic resolution are morphisms between their localizations. For finite presented modules over the noetherian ring R, localization of Hom at the central element t agrees with Hom after localization. Multiplying each differential by a suitable nonnegative power t^(b_i) therefore lifts it to a map

    d^i:T^i -> T^(i+1).

The composite d^(i+1)d^i is zero after inverting t. The target is S-torsion-free, so the composite is already zero. The different scalings of the successive differentials change the generic complex only by degreewise multiplication by powers of t: choose successive exponents with differences b_i. They therefore preserve its generic exactness.

Similarly a suitable scalar multiple of the generic augmentation lifts to a map f:R->T^0. Its composite with d^0 vanishes after localization and hence vanishes over R, again by S-torsion-freeness. We have obtained an actual chain map f:R[0]->T. Its generic localization is a quasi-isomorphism.

This construction uses the LEFT injective resolution of A throughout. It makes no assumption on the opposite injective dimension and does not impose a bimodule structure on the chosen resolution or on its lifted differentials.

## 3. A bounded torsion cone has a derived annihilator

Let C=cone(f). It is bounded with finitely generated S-modules as terms, and C[t^(-1)] is acyclic. Each of its finitely many cohomology modules is therefore annihilated by a power of t.

For clarity, a finite collection of cohomological annihilators yields an annihilator of the whole derived object. If U->V->W->U[1] is a triangle, t^b id_U=0, and t^c id_W=0, then t^(b+c) id_V=0: t^c id_V factors through U by the triangle's Hom exact sequence, and multiplying the factorization by t^b makes it zero. Applying this observation to a finite Postnikov tower shows that

    t^a id_C=0 in D(R-Mod)

for some a. For example, the sum of exponents annihilating the nonzero H^i(C) is sufficient.

The triangle C[-1]->R--f->T now gives (3). Indeed t^a id_R kills the map C[-1]->R because t acts centrally and t^a id_C=0. Exactness after applying Hom_D(R)(-,R) supplies g:T->R with gf=t^a id_R. The map g is a derived morphism; it need not be an ordinary termwise map from this particular T.

## 4. Uniform high-degree annihilation

Coinduction gives, for every left R-module L,

    RHom_R(L,omega) = RHom_S(L,S)                   (4)

as complexes of S-modules. One may prove (4) by applying Hom_S(R,-) to an injective S-resolution of S: R is S-projective, and coinduction preserves injectives. Since S has global dimension one, id_R omega<=1. The same is true for its summands.

The bounded complex T in degrees 0,...,n therefore satisfies

    Ext_R^i(L,T)=0 for i>n+1.

If L is finite S-free, (4) has no positive cohomology; hence the sharper vanishing Ext_R^i(L,T)=0 for i>n holds. Applying RHom_R(L,-) to (3) proves (1) and (2), with the SAME a for all L.

The maps in (3) are left R-linear. The induced annihilation of Ext_R^i(L,R) is an actual annihilation by its central t-action. No unproved right-R-linear factorization of the entire regular-dual complex is inferred.

## 5. Full Strong Nakayama vanishing gives one exponent for every degree

Let M be a finite left A-module satisfying the complete hypothetical condition

    Ext_A^i(M,A)=0 for EVERY i>=0.                  (5)

Give it the radical filtration and let mathcal M be its extended Rees module. This is finite S-free. Set

    H^i=Ext_R^i(mathcal M,R).

Every H^i is a finite S-module whose localization at t is zero, by (5) and flat base change. Hence each is t-primary; also H^0=0 because Hom_R(mathcal M,R) is S-torsion-free. By (2), the fixed exponent a already annihilates all H^i for i>n. Only the FINITELY many remaining indices 0,...,n need be considered. Taking the maximum with their annihilating exponents gives one b such that

    t^b H^i=0 for EVERY i>=0.                      (6)

This is an all-degree bound. The earlier fixed-degree stabilization statement did not establish (6) without the finite original injective dimension assumed here.

For a precise derived refinement, apply RHom_R(mathcal M,-) to (3). Its identity multiplied by t^a factors through the bounded complex RHom_R(mathcal M,T). By (4), this intermediate complex is represented over S by the finite complex Hom_R(mathcal M,T), in degrees 0,...,n. Its generic localization is RHom_A(M,A) tensor k[t,t^(-1)], hence acyclic by (5). A finite Postnikov argument supplies t^c killing this intermediate object in D(S). It follows that

    t^(a+c) id_(RHom_R(mathcal M,R))=0 in D(S).      (7)

This gives an actual uniform derived annihilator after forgetting to S, not merely cohomological annihilation. It does not assert (7) in the derived category of RIGHT R-modules. The factorization through T generally does not preserve the regular target's right R-action: the original finite left injective resolution, and the maps f and g, were not constructed as bimodule maps. That variance distinction is load-bearing if one tries to apply regular biduality.

## 6. The finite-thickening test retains a correction

Write R_N=R/t^N R and M_N=mathcal M/t^N mathcal M. A finite free R-resolution of mathcal M has S-free syzygies, so reducing modulo t^N preserves exactness. Termwise multiplication by t^N in its regular-dual complex gives exact sequences

    0 -> H^i/t^N H^i -> Ext_(R_N)^i(M_N,R_N)
                       -> H^(i+1)[t^N] -> 0.        (8)

For every N>=max(1,b), equation (6) simplifies ALL these sequences simultaneously to

    0 -> H^i -> Ext_(R_N)^i(M_N,R_N)
              -> H^(i+1) -> 0, for every i>=0.      (9)

Thus all-degree stabilization is uniform in N. It is not Ext vanishing on the thickening. In particular Hom_(R_N)(M_N,R_N)=H^1, since H^0=0. More generally, the first nonzero H^q gives a nonzero Ext_(R_N)^(q-1), so a finite thickening does not turn this construction into a new Strong Nakayama witness.

The natural Rees grading has |t|=-1 and degree-zero part containing A; after taking R_N it is still not a nonnegative grading with semisimple degree zero. Applying the positive-grading Euler theorem to R_N or to a finite cover would require an additional construction. Uniform annihilation alone does not provide such a construction or eliminate the adjacent group in (9).

## 7. A sharp all-degree check: every exponent is one

/root supplied the following explicit refinement of the [five-dimensional example](2026-09-10-023442-filtered-euler-transfer-and-unbounded-rees-torsion.md), independently checked by /root/fresh_nakayama_route and /root/fresh_arc_route. For

    R=S[X,Y]/(XY,X^2-tY^3,Y^4),

let lambda:R->S take the coefficient of Y^3. The associative pairing defines the left R-linear map f:R->omega by f(r)(s)=lambda(sr). In the S-basis 1,X,Y,Y^2,Y^3 it satisfies

    f(1)=e_(Y^3), f(Y)=e_(Y^2), f(Y^2)=e_Y,
    f(Y^3)=e_1, f(X)=t e_X,

where the e's are the dual basis. The generic inverse has only one denominator t. Thus

    g=t f[t^(-1)]^(-1):omega->R

is integral and R-linear: explicitly g(e_X)=X and g sends the other four dual basis vectors to t times their paired basis vectors. It gives gf=t id_R. R-linearity follows either from the pairing or from localization and S-torsion-freeness.

For every finite S-free L, positive Ext into omega vanishes. Hence t Ext_R^i(L,R)=0 for every i>=1. Apply this to the actual Rees simple mathcal K=S. The exact computation of the number of cyclic summands in that note therefore sharpens to

    Ext_R^i(mathcal K,R)=(S/(t))^(2^(i-1))
        as S-modules, for EVERY i>=1.               (10)

The original algebra is symmetric, and every positive generic regular Ext vanishes. All positive Rees torsion exponents are one, yet the groups never terminate. Thus uniform annihilation alone cannot imply eventual cohomological vanishing. The example still has nonzero generic Hom and is not a Strong Nakayama witness.

## 8. Current significance and boundaries

The factorization (3) is algebra-dependent and does not require a hypothetical witness. It supplies uniform cohomological control in EVERY high degree and over EVERY finite S-free module. The full degree-zero and positive vanishing then supply the all-degree statements (6)–(7) for a hypothetical witness.

Section 7 makes the distinction between bounded exponents and bounded cohomological support exact in the canonical symmetric example.

The finite-thickening passage has been tested with the actual module and target. It retains the exact adjacent-cohomology correction (9), including a Hom obstruction when H^1 is nonzero. The finite-cover or regular-biduality passage remains open; no Strong Nakayama witness, Euler injectivity theorem for arbitrary ungraded A, or complete classical resolution is asserted.

No external source theorem beyond elementary localization, coinduction, and derived-category exactness is used. No algebra engine or computation data files were used. Publication novelty has not been checked.

## Canonical implications

[HI112](../CLAIMS.md) records the uniform factorization, the all-degree
bound for a hypothetical Strong Nakayama witness, and the exact
finite-thickening correction. [HI111](../CLAIMS.md) now specifies every
torsion exponent in its symmetric five-dimensional example: all are one.
The remaining transfer problem requires more than a uniform exponent;
it must remove the adjacent groups or construct a different finite witness.
No classical conjecture is resolved, and the full goal remains active.
