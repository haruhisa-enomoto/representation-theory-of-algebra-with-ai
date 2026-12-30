# Durable claims: OpenAI homological counterexamples

### 1. Split ARC and Gorenstein-projective counterexample

Status: proved/literature

Statement: Over k=F₂(q,H₁,H₂), with algebraically independent parameters,
there are a finite-dimensional k-algebra Λ and a finite nonprojective
Gorenstein-projective left module Z such that Ext_Λ^i(Z,Z⊕Λ)=0 for every
i>0, Λ/rad Λ≅k⁸, and rad⁴ Λ≠0. All these properties persist for the
ordinary scalar-extended algebra and module over every field extension K/k.

Evidence: [Frozen source and independent proof/formal audit](notes/2026-10-07-085615-three-paper-proof-audit.md).

Dependencies: none.

### 2. Symmetric Tachikawa II counterexample

Status: proved/literature

Statement: Over k=F₂(q,H₁,H₂), there are a finite-dimensional symmetric
k-algebra A and a finite nonprojective left A-module M with
Ext_A^i(M,M)=0 for every i>0. The scalar-extended pair has the same
properties over every field extension K/k.

Evidence: [Proof audit, including the negative-degree transfer and base change](notes/2026-10-07-085615-three-paper-proof-audit.md).

Dependencies: none.

### 3. Complex finitistic dimensions can be infinite on exactly one side

Status: proved/literature

Statement: There exists a finite-dimensional complex algebra B whose little
and big finitistic dimensions are infinite on the left and zero on the
right. Its injective left modules do not generate D(B-Mod), while its
injective right modules generate D(Mod-B).

Evidence: [Infinite little-FDC construction and Cummings transfer audit](notes/2026-10-07-085615-three-paper-proof-audit.md).

Dependencies: none.

### 4. Infinite dominant dimension with explicit Nakayama and tilting failures

Status: proved/literature

Statement: For k=F₂(q,H₁,H₂) and every field extension K/k, there exists
a finite-dimensional K-algebra Γ with infinite left dominant and injective
dimensions, a nonzero simple left module S with Ext_Γ^i(S,Γ)=0 for every
i≥0, and a basic projective-injective Wakamatsu tilting left module W
with |W|<|Γ| which is not tilting. There are finite left Γ-modules C_n
with pd_Γ C_n=n for every n≥1. Here |V| counts indecomposable summand
types, and |Γ| is the number of simple types.

Evidence: [Endomorphism and consequence audit](notes/2026-10-07-085615-consequences-and-repository-impact.md).

Dependencies: 2.

### 5. Infinite finitistic dimension over every field

Status: proved/agent

Statement: For every field k, there is a finite-dimensional
k-algebra A and finite left A-modules N_m for all m≥1 such that
2m−2≤pd_A N_m<∞. Thus both little and big left finitistic dimensions of A
are infinite, including when k is any finite field.

Evidence: [Prime-order central elements and cyclic averaging over arbitrary k](notes/2026-10-07-160448-finitistic-dimension-over-every-field.md).

Dependencies: none.

### 6. Elementary Tor criterion for infinite finitistic dimension

Status: proved/agent

Statement: Let Gamma be a finite-dimensional algebra over any field, J a
finite Gamma-bimodule, A=Gamma ⋉ J, and d>=1. Suppose nonzero finite right
Gamma-modules M_m satisfy pd_Gamma M_0=d, pd_Gamma M_m<=d, Tor_i(M_0,J)=0 for all
i>=0, and, for m>=1, M_m tensor_Gamma J ~= Tor_1(M_m,J) ~= M_(m-1)
as right Gamma-modules, with Tor_i(M_m,J)=0 for i>=2; all Tor groups
are over Gamma. Then their
inflations satisfy pd_A M_m=d+2m for every m>=0, so the little right
finitistic dimension of A is infinite.

Evidence: [Supplied PDF Theorem 1.1 and independent agent audit](notes/2026-10-19-111823-gamma336-elementary-proof-audit.md#general-criterion-theorem-11-pages-24).

Dependencies: none.

### 7. Explicit 336-dimensional characteristic-zero counterexample

Status: proved/agent

Statement: Over every characteristic-zero field k, the Appendix A algebra
A_l in the audited PDF is a 336-dimensional split basic algebra with five
simple modules and Loewy length seven. It is a trivial extension of an
80-dimensional algebra of global dimension four by a 256-dimensional
bimodule. It admits a vertex-reversing anti-involution. On each side it
has finite modules of dimension 16(m+1) and projective dimension 4+2m
for all m>=0. Both little and big finitistic dimensions and both regular
injective dimensions of A_l are infinite.

Evidence: [Full proof and presentation audit](notes/2026-10-19-111823-gamma336-elementary-proof-audit.md);
[exact rational checks of the presentation and m=0,1,2](../../results/openai-homological-counterexample-audit/gamma336-verification.md);
[reflection of the defining relations and transport to the opposite side](../gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md).

Dependencies: 6.

