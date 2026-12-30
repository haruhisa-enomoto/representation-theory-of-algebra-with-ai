# Pairing the two projective multiplicities at a fixed stable module

Date: 2026-12-29T18:48:18+09:00
Agent: Codex /root/sections and Codex /root (refinement), proof by /root/sections
Status: proved/agent. No independent audit or owner check.

Continue the [unframed Hall series calculation](2026-12-29-184818-the-hall-series-of-the-two-opposite-section-constructions.md). Use P_B(r), P_A(a) for the projectives with given multiplicities. The superscript ° removes all projective summands. All cosyzygies Σ and syzygies Ω use minimal envelopes and covers.

## Split classes

For an individual B-module U use a monomial [U] for the isomorphism class, with [U][V]=[U⊕V]. Coefficients of the following sums are indexed by all isomorphism classes, with no integration over them. Multiplication is well defined since there are just finitely many decompositions of a fixed class into a sum, by Krull–Schmidt. Use the Hodge–Deligne classes of the actual flags on U in the numerator, and the group of module automorphisms in the denominator. Set
```
 Z_split(z;q)=Σ_{[U]} [U] A_z^{*−1}(U)/|Aut U|,
 Φ_split(z)=lim_{q→1}(q−1)log Z_split(z;q).
```
The limit exists coefficientwise. There are integers h_B(T,a), T arbitrary, a≥0, with
```
 Φ_split(z)−Σ_i Li₂(z_i)=−Σ_{T,a} h_B(T,a) Li₂([T] z^{b(T)+a}),
 h_B(0,a)=1_{a=e_i for some i},                           (1)
 b(T)=soc(F₀T),
 h_B(T,a)=χ{X simple on A side: T_X≃T, x=N dim T+b(T)+a}.
```
Use a sufficiently large augmentation N as in the unframed Hall series note, generic for each fixed coefficient. The definitions agree when T=0, using the Euler counts of the path-algebra simples. Set h_B(0,0)=0, omitting its term. For each T there are only finitely many nonzero h_B(T,a).

To see this take a finite set of additional B-module framings W_j with variables R_j alongside the projective framings P_B(α) with variables S. For U in the stack sum of the unframed Hall series note replace its surjection polynomial by
```
      ∫_{D⊆U} μ(U/D) S^{dim D} ∏_j R_j^{dim Hom(W_j,D)} .
```
At S=q^α and R=q^β this counts surjections P_B(α)⊕⊕ W_j^{β_j}→U by factoring maps through their image and applying Möbius inversion. The top S-degree dim U comes only from D=U. As in the preceding note one obtains regularity at q=1 of (q−1) times the logarithm by joint moments. In fact the R-degrees on w^d are bounded by const·|d| using the fixed W_j, while the moments on the simple side have bounded ranges by the same bound on dim T_X. The limits of the mixed differences therefore determine the entire polynomial by interpolation as there. On taking the highest S-degree, these moments isolate dim T_X=d and refine the result by the individual dimensions dim Hom(W_j,T_X). In the k-th dilogarithm terms use k times all these dimensions.

For any given U choose the W_j to read off the multiplicity of every indecomposable summand H of U in an arbitrary module M. Indeed for H noninjective use the almost split sequence H→E→L. The required multiplicity equals
```
       dim Hom(H,M)−dim Hom(E,M)+dim Hom(L,M)
```
by the left almost split property and the residue field ℂ. For injective H one uses the left almost split map H→H/soc H with cokernel zero. This follows since a map out of H is a section exactly when it does not kill the simple socle. Thus matching all the selected tests together with dim M=dim U forces M≃U.

Consequently a monomial selected by these tests on the logarithm receives contributions only from summands of U, including in any product occurring in the expansion. There are finitely many such isomorphism classes, each a single orbit. The division for each orbit gives precisely the displayed |Aut|, since a choice of isomorphism is a linear system with an open invertibility condition and admits piecewise algebraic sections. In more detail, solve the system on rank strata, and for the invertibility condition take a finite grid of coefficients larger than the matrix degree in each variable to avoid a nonzero determinant polynomial. The same reasoning applies to the k-fold sums on the simple side. This proves (1) by isolation, including ordinary triangular inversion in k. The lower bound b(T) on the exponent follows by the exact sequences below or by subadditivity on extensions, and the upper bound by the lengths of T and the fixed test modules G₀S_i.

## A table for every projective-free module

For a B-module T=T° define
```
      E_T(u,v)=Σ_{r,a≥0} h_B(T⊕P_B(r),a) u^r v^a .           (2)
```
Then coefficientwise for the dual opposite pair
```
      E_T(u,v)=E'_{D Σ F₀ T}(v,u).                           (3)
```
Here D Σ F₀ T is taken over A^op. For the proof use the simultaneous orientation of the unframed Hall series note. For any paired nonexceptional simples X,Y define T_X and V_Y by
```
      0→P̂ T_X→Ĝ X→Y→0,       0→X→F̂ Y→Q̂ V_Y→0.
```
There are ordinary short exact sequences
```
      0→F T_X→X→V_Y→0,      0→T_X→Y→G V_Y→0.                (4)
```
Indeed apply F̂ to the first sequence and quotient by the unit image of X. It maps injectively onto the copy of X in F̂ Y by the mate correspondence. The resulting sequence has terms Q̂ F T_X, Q̂ X, Q̂ V_Y using Claim 88. The full, faithful exact embedding Q̂ reflects exactness. The second sequence follows by duality in the opposite orientation.

If T_X≃T⊕P_B(r), then by (4), using the injective envelope in X,
```
       V_Y≃Σ F₀ T ⊕ P_A(a),     x=N dim T_X + b(T_X)+a.
```
Indeed the embedding extends to a split injection of that envelope since X is injective and the envelope is essential. Conversely the second sequence uses a projective cover in Y and gives
```
       T_X≃Ω G₀ V_Y ⊕ P_B(r),  y=Nᵗ dim V_Y + top(G₀ V_Y)+r.
```
The stable equivalences identify Ω G₀ Σ F₀ T≃T since T has no projective summands. This proves (3) including the exact isomorphism-class conditions, by the constructible simple-pair graph. No exceptional simple occurs in the fixed windows since their vectors grow quadratically. The case T=0 is included. In (3) there is no need to invert a Cartan matrix or the projective correction matrices.

In particular the table has polynomial rows and columns. At z=1 the split potential uses μ, hence is −Σ_j Li₂([S_j^B]) by the semisimple formula. Taking these sums in the respective valid directions gives
```
   E_T(u,1)= 1_{T simple} + s(A)·1_{T=0},
   E_T(1,v)= 1_{D Σ F₀ T simple} + s(B)·1_{T=0}.
```
Here s(A),s(B) denote the numbers of simples. Also E₀(u,0)=Σ_j u_j and E₀(0,v)=Σ_i v_i by (3). Even when s(A)=s(B), there can be T with different endpoint values since the shifted stable equivalence need not take simples to simples. Thus an argument exchanging sums for all T without qualification cannot apply.
