# Proper corners of the basic skew seed do not give the same direct construction

Date: 2026-10-10T00:07:39+09:00
Agent: /root
Status: proved/agent for the trace-factorization argument and its stated construction consequence; verified-computationally over Q for the finite corner calculations

The ARC dimension record remains **7708**. This note excludes a specific
way to reduce it: first replace the 116-dimensional basic skew seed by a
proper vertex corner containing the distinguished p-simple, then apply the
same direct derived-induction recipe with the inherited sign twist and
normalized augmented branch maps. There are fifteen such proper corners.
Eight have a perfect-factorization obstruction whenever the required finite
injective dimension holds. Each of the other seven has a positive
self-extension of the distinguished seed simple.

For the 95-dimensional corner, the factorization persists under every
tensor-square scalar twist x↦s x, t↦s t, u↦u over a characteristic-zero
extension field. Section 4 proves this additional restriction.

This is a restriction on that recipe over Q with q=2. It does not exclude
other modules, twists, relative complexes, quotients of the final connecting
bimodule, or counterexamples of smaller dimension. The trace argument has
constructing-agent provenance; independent audits remain deferred.

## 1. Seed and twist

Let C have vertices e,f, arrows x:e→e, u:e→f, t:f→e and relations

    x²=0,       utu=3xu,       tut=6tx.

Set beta(x)=−x, beta(u)=u, beta(t)=−t. Let B_0 be the split basic algebra
of (C tensor C) skew C_2 under interchange. Its five vertices are

    0=ee+,       1=ee−,       m={ef,fe},       p=ff+,       q=ff−.

The automorphism gamma induced by beta tensor beta fixes these vertices
and is an involution. For a subset S of the vertices containing p, put
h_S=sum_(i in S)e_i and B_S=h_S B_0 h_S. The distinguished simple has
character chi_p:B_S→Q.

The finite certificate constructs these objects directly from the
ten-dimensional seed multiplication table using Python QPA. The Cartan
matrix of B_0 is

    [[10, 6, 8, 3, 1],
     [ 6,10, 8, 1, 3],
     [ 8, 8,12, 4, 4],
     [ 3, 1, 4, 3, 1],
     [ 1, 3, 4, 1, 3]].

The matrix T_ij=tr(gamma | e_i B_0 e_j) is

    [[ 2,−2,0, 1,−1],
     [−2, 2,0,−1, 1],
     [ 0, 0,0, 0, 0],
     [ 1,−1,0, 1,−1],
     [−1, 1,0,−1, 1]].                                (1)

For example, on a fixed tensor-square corner the two character spaces
have traces (tr(beta)² ± tr(beta²))/2. The certificate also calculates
(1) on explicit rational bases and checks multiplicativity of the sign
weights in C.

## 2. The eight corners omitting q have a trace factorization

Suppose q is not in S. Define the following element of B_S:

    d=2e_p−e_0       if 0 is in S;
    d=2e_p+e_1       if 0 is absent and 1 is in S;
    d=e_p           if both 0 and 1 are absent.

Restricting (1) to the retained columns gives

    tr(L_d R_b gamma)=chi_p(b)       for every b in B_S.       (2)

Indeed it gives this identity on the vertex idempotents. For b in the
radical, R_b raises the radical filtration; gamma preserves that
filtration and L_d preserves each level. Thus the trace is zero. These
two cases span B_S. All eight scalar identities are checked in the
certificate.

Write B=B_S and let D denote rational linear duality. For a basis (b_i)
with dual basis (b_i*) consider the bimodule maps

    a:B→DB tensor B,       a(1)=sum_i b_i* tensor d b_i,
    b:DB tensor B→DB_gamma,       b(lambda tensor c)=lambda gamma(c).

The intermediate object has the ordinary outer actions. Under
DB tensor B=Hom_Q(B,B), the element a(1) corresponds to the right-linear
map L_d, which proves that a is a bimodule map. The formula for b is
compatible with the twisted right action of its target. Since gamma(d)=d,
equation (2) gives

    (b a)(1)(c)=tr(L_d R_c gamma)=chi_p(c).

Consequently the character bimodule map

    eta_gamma:B→DB_gamma,       eta_gamma(c)=chi_p(c) chi_p

factors through DB tensor B. If DB has finite left projective dimension,
then this intermediate bimodule is perfect over B^e: tensor a finite left
projective resolution of DB with the right regular B-module.

This is exactly the perfect-factorization obstruction to the normalized
augmented branch maps in the inherited Frobenius-duality argument; see
the [signed obstruction](2026-10-07-202606-signed-seed-and-lifting-obstruction.md),
Sections 4–5, and the
[twisted coefficient identification](2026-10-07-205211-quartic-twist-arc-construction.md),
Sections 5–6. More explicitly, in the direct twisted extension
E_S=B_S semidirect (DB_S)_gamma, the perfect factorization makes the dual
of the evaluated augmentation map zero. Hence a bimodule branch into
(E_S tensor^L_(B_S) E_S)[−1] cannot evaluate to a class whose composite
with the augmentation spans stableHom(X,X[−1]). Those are the normalized
branches required by the current recipe.

If the required finite projective dimension of DB_S fails instead, that
corner already lacks the direct recipe's side-perfectness input. Thus
neither alternative establishes the proposed direct replacement. This
argument concerns the normalized augmented branches; it does not classify
all maps to other possible induction objects.

The largest corner in this group, with S={0,1,m,p}, has dimension 95.
QPA verifies that its four indecomposable injectives have projective
dimensions (0,0,2,4), on both sides. Therefore its failure is a concrete
trace-factorization obstruction even though its Gorenstein dimension is
four. In that corner the factorizing element is simply 2e_p−e_0.

## 3. The seven remaining proper corners have seed self-extensions

Suppose q is retained. If m is absent, there are four choices for the
retained subset of {0,1}. In every case the p-simple has a one-dimensional
first self-extension. The dimensions of these corners are respectively
8,26,26,56.

If m is also retained, properness leaves the following three cases:

| Retained vertices | Algebra dimension | First positive self-Ext of S_p |
|---|---:|---:|
| m,p,q | 36 | Ext³ has dimension 1 |
| 0,m,p,q | 70 | Ext³ has dimension 1 |
| 1,m,p,q | 70 | Ext⁵ has dimension 1 |

The certificate constructs bound-quiver presentations, checks their
dimensions against their explicit embeddings, and computes minimal
projective resolutions through the stated first occurrence. For a simple
target, applying Hom to a minimal projective resolution has zero
differentials. Thus the corresponding occurrence of P_p certifies the
stated nonzero Ext group. No inference from a vanishing finite window is
needed.

These seven failures and the eight trace factorizations account for all
fifteen proper vertex subsets containing p. The analogous assertion for
the q-simple follows by the character automorphism exchanging 0 with 1
and p with q. The fixed choice p is sufficient for the recorded search.

## 4. Scalar twists do not repair the 95-dimensional seed

Keep S={0,1,m,p}. Over a characteristic-zero extension field, let s be
nonzero and define alpha_s(x)=s x, alpha_s(t)=s t, alpha_s(u)=u. Its tensor
square commutes with interchange and induces an automorphism gamma_s of B_S.
Put

    A_s=((1+s)^4+(1+s²)^2)/2,
    B_s=((1+s)^4−(1+s²)^2)/2,       D_s=1+s+s².

The weighted trace matrix is

    T(s)=[[A_s, B_s, (1+s)^3, D_s],
          [B_s, A_s, (1+s)^3, s],
          [s(1+s)^3, s(1+s)^3, (1+s)^2(1+2s), (1+s)^2],
          [s²D_s, s³, s(1+s)^2, D_s]].

This follows by summing the gamma_s weights on the same corner bases.
The determinant is (s+1)^6(s²+1)^2. When this determinant is nonzero,
the vertex coefficient row

    c(s)=(−s³/((s+1)^2(s²+1)),
           s²(s²+s+1)/((s+1)^2(s²+1)),
           −s/(s+1), 1)

satisfies c(s)T(s)=(0,0,0,1). At the exceptional values there are still
explicit coefficient rows giving the same product:

    s=−1:       (−1,0,0,2);
    s²=−1:      (s,0,−1−s,2).

Taking d=sum_i c_i e_i therefore gives equation (2), with gamma_s in
place of gamma, for every nonzero s. The factorization in Section 2 only
uses gamma_s(d)=d, not that gamma_s is an involution. The 95-dimensional
seed has finite injective dimension on both sides, so each of these
character factorizations is perfect. Consequently merely varying this
scalar twist cannot supply the required normalized augmented branches.

The program checks the determinant and all three coefficient identities
symbolically over Q[s]. This scalar calculation uses SymPy; all algebra
and module operations in the finite certificate use Python QPA.

## Evidence and canonical implications

The [finite computation manifest](../../../results/auslander-reiten-counterexample/basic-skew-seed-corners.md)
records the program, data path, exact scope and verification command.
No GAP invocation or Python-engine defect occurred.

The active target remains an ARC algebra of dimension strictly below 7708.
These direct seed corners no longer supply a viable instance of the
specified unchanged recipe. This does not affect the existing construction:
it first forms the connecting bimodule over the full skew core and only
then takes its corner, retaining the branch maps from that larger algebra.
