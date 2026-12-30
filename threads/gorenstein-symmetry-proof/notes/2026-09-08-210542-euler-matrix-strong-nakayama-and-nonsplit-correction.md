# Euler matrices, nonsplit coefficients, and the remaining Nakayama radical

Date: 2026-09-08T21:05:42+09:00
Agent: /root/gsc_n2; audited and consolidated by /root
Status: proved/agent; independently checked

This refines the scalar Euler argument in GSC claim 68. The former
scalar-additivity entry is incorporated into that claim. It excludes left Strong Nakayama witnesses when the
Cartan matrix is nonsingular. It does not prove Gorenstein symmetry.
No publication-novelty claim is made.

## 1. Conventions and the nonsplit correction

Let A be a basic finite-dimensional algebra over an arbitrary field k,
with n = id(_A A) finite. Choose primitive orthogonal idempotents e_i,
left simples S_i, left projectives P_i = Ae_i, and right projectives
Q_i = e_iA. Put

```text
δ_i = dim_k End_A(S_i),   Δ = diag(δ_1,...,δ_r),
C_{ji} = [P_i:S_j],      d(M)_j = [M:S_j].
```

Thus C is the composition-multiplicity Cartan matrix. Since A is basic,
dim_k S_i = δ_i and dim_k e_jAe_i = δ_j C_{ji}. Composition
multiplicities, vertex k-dimensions, and dimensions over the simple
division rings must not be interchanged without these factors.

Define the integer matrix

```text
E_{ji} = sum_{q=0}^n (-1)^q dim_k Ext_A^q(S_j,P_i).
```

Every entry in row j of E is divisible by δ_j. More precisely, if
m_{qji} is the multiplicity of Q_j in degree q of the minimal right
projective resolution of D(P_i), duality and minimality give

```text
dim_k Ext_A^q(S_j,P_i) = δ_j m_{qji}.
```

Here minimality kills the differentials after applying Hom to the
corresponding right simple; duality identifies that Ext group with
Ext_A^q(S_j,P_i). Thus G = Δ^{-1}E is an integer matrix.

The old claim 68 says “basic artin algebra” while using unweighted
k-dimensions. Its proof note contains a brief instruction to weight
outside split fields, but its catalog formulas do not carry that
instruction. As written, the unweighted assertions fail already for
A = C considered as an R-algebra: C = (1), δ_1 = 2, E = (2), and
c_1 = 2, whereas the alternating projective multiplicity is 1. The
precise scope used here is finite-dimensional over k. The split-basic
case has Δ = I; k = C is an allowed special case.

## 2. The matrix identity and the Strong Nakayama consequence

For each i the function

```text
χ(M,P_i) = sum_{q=0}^n (-1)^q dim_k Ext_A^q(M,P_i)
```

is additive on short exact sequences: id P_i ≤ n, so the long exact
Ext sequence terminates. Consequently

```text
(χ(M,P_i))_i = d(M)^T E.                                      (1)
```

Evaluate (1) on P_ℓ. Since P_ℓ is projective,

```text
(C^T E)_{ℓi} = χ(P_ℓ,P_i)
              = dim_k Hom_A(P_ℓ,P_i)
              = dim_k e_ℓAe_i = δ_ℓ C_{ℓi}.
```

Hence

```text
C^T E = Δ C.                                                  (2)
```

If M is semi-Gorenstein-projective on the left, meaning
Ext_A^{>0}(M,A) = 0, then

```text
d(M)^T E = (dim_k Hom_A(M,P_i))_i ≥ 0 componentwise.             (3)
```

If also Hom_A(M,A) = 0, this row is zero. Therefore a nonzero left
Strong Nakayama witness supplies a nonzero nonnegative integer row
d(M)^T in the left kernel of E. In particular,

```text
det C ≠ 0  ⇒  det E = det Δ ≠ 0  ⇒  left Strong Nakayama holds. (4)
```

Equivalently, any such witness forces both E and C singular. More
generally, it suffices that the left kernel of E contain no nonzero
nonnegative integer vector. These are sufficient conditions: the
existence of a nonnegative kernel vector does not produce a module.

The full matrix is strictly more effective than the old scalar test.
For the split hereditary example with C = [[1,1],[0,1]],

```text
E = [[1,1],[-1,0]],   c = E·1 = (2,-1)^T.
```

The nonzero nonnegative vector (1,2) annihilates c but does not
annihilate E. Thus the scalar nonvanishing test fails while (4)
applies.

## 3. Scalar applications retained from claim 68

Put c = E·1 and δ = Δ·1. Then

```text
c_i = δ_i sum_{q,j} (-1)^q m_{qij},
C^T c = Δ C·1,
dim_k Hom_A(M,A) = d(M)^T c       for semi-GP M.                (5)
```

In the first formula j indexes the indecomposable summands P_j of A;
equivalently sum_j m_{qij} is the multiplicity of Q_i in degree q of
the minimal projective resolution of D(_A A). If d^T c is nonzero
for every nonzero d in N^r, then left Strong Nakayama holds. In
particular, positivity of all entries of c is sufficient. Every
semi-GP M satisfies all the inequalities (3), which strengthen the
single half-space d(M)^T c ≥ 0.

The correct equal-dimension statement is c = δ, rather than c = 1:
then Hom_A(M,A) and M have equal k-dimension for every semi-GP M.
Vertexwise equality dim_k Ae_i = dim_k e_iA is equivalent to

```text
C^T δ = Δ C·1.
```

If det C ≠ 0, this equality forces the actual Euler vector c to be
δ by (5). Without nonsingularity it only says that δ is a solution
of the equation for c. Separately, the exact perfect-Grothendieck
group equality

```text
[D(_A A)_A] = [A_A] in K_0(K^b(proj-A))
```

is equivalent to G·1 = 1, hence to c = δ. It is not an automatic
consequence of vertexwise dimension balance for singular C. For a
basic self-injective algebra c = δ directly, since each indecomposable
injective occurs once in the regular module, up to permutation.

The old syzygy recursion remains valid with composition multiplicities:
if t(M) is the multiplicity vector of the simple top of M, then

```text
d(ΩM) = C t(M) - d(M),
g_{m+1} = sum_i (dim_k e_iA) t_i(Ω^m M) - g_m,
g_m = dim_k Hom_A(Ω^m M,A) ≥ 0
```

for semi-GP M. This is a corollary of (5), rather than independent
new information.

For the existing Auslander-bridge application, the exact sufficient
additional hypothesis is that every right module N and i > n have

```text
Ext_A^j(Ext_{A^op}^i(N,A),A) = 0  for 0 ≤ j < i.
```

The usual appropriate grade hypothesis gives this. Finite left
injective dimension kills the remaining j > n, making the inner Ext
module a left Strong Nakayama witness. Any matrix or scalar condition
above excluding those witnesses therefore gives id(A_A) ≤ n under
this additional grade hypothesis. Neither det C ≠ 0 nor left Strong
Nakayama alone is claimed here to imply Gorenstein symmetry.

## 4. What the derived Nakayama functor adds numerically

There are two side conventions to distinguish.

On right perfect complexes, ν_R = D RHom_{A^op}(-,A) sends Q_i to
D(P_i). Each D(P_i) has finite right projective dimension because
pd D(_A A)_A = n. Hence ν_R is a fully faithful endofunctor of
K^b(proj-A): it is the usual equivalence from bounded projective to
bounded injective complexes, followed by their fully faithful
embedding into the derived category and the inclusion into perfect
complexes. It is a right Serre functor. Its K_0 matrix in the basis
[Q_i] is exactly G = Δ^{-1}E by the resolution calculation in §1.

The Euler Gram matrix in this basis is

```text
H_{ℓi} = dim_k Hom_{A^op}(Q_ℓ,Q_i)
        = dim_k e_iAe_ℓ,
H = C^T Δ.
```

Equation (2) becomes

```text
H G = H^T.                                                    (6)
```

The full-faithfulness/isometry identity follows already from (6):
transpose (6) to obtain G^T H^T = H, whence

```text
G^T H G = H.                                                  (7)
```

Thus Euler isometry is not a new constraint beyond the matrix identity.
In particular, it does not prove det G is nonzero for singular C.

Here is its exact remaining numerical obstruction. Work over Q. If
v is in ker H^T, then v^T H = 0; multiplying by G in (6) shows
v^T H^T = 0, or Hv = 0. Equality of nullities yields

```text
K := ker H = ker H^T = ker C.
```

Equation (6) makes K G-invariant. The bilinear form H descends to a
nondegenerate form on Q^r/K, and the induced operator Gbar obeys the
same identity. Taking determinants on the quotient gives

```text
det Gbar = 1,
det G = det(G restricted to K).                               (8)
```

Every possible loss of rank of the Nakayama operator is confined to
the Euler radical K. We have no argument forcing injectivity there.

For example, the formal split matrices

```text
C = H = [[1,1],[1,1]],   E = G = [[2,2],[-1,-1]]
```

satisfy (2), (6), and (7), but G kills (1,-1), has quotient determinant
1, and has the positive left nullvector (1,2). This is only a linear
algebra example. It is not claimed to be the actual Euler matrix of
any algebra of finite left self-injective dimension. Its purpose is
to show why these matrix identities alone leave the missing action
on K uncontrolled.

The left functor specifically named in the task,
ν_L = D RHom_A(-,A), is defined on D^b(A-mod), with bounded amplitude
because id(_A A) is finite. Its matrix in the basis of left simples is

```text
F = Δ^{-1} E^T = Δ^{-1}G^TΔ.
```

Indeed the i-th vertex dimension of ν_L(S_j), counted with alternating
signs, is E_{ji}; composition multiplicity is that number divided
by δ_i. Applying ν_L to the left projectives gives

```text
F C = Δ^{-1} C^T Δ,
```

the transpose and normalization of (2). This gives the same determinant
obstruction. We have not assumed that ν_L preserves left perfect
complexes, or that either functor is an equivalence. Essential
surjectivity of ν_R is precisely the missing equality between the
perfect and bounded-injective categories here; it would imply finite
right self-injective dimension. Using it would assume the target.

## 5. Independent structural content that must survive consolidation

The scalar material of old claim 68(a–j) and all of claim 70 is
subsumed by §§1–3. The evaluation-kernel and approximation statements
of old claim 68(k–m) are independent and should remain explicitly
available, because claim 69 uses them.

Here is a checked proof, valid for finite-dimensional A independently
of the finite-id assumption. Write M* = Hom_A(M,A) and let M be
semi-GP. Set K = ker(M → M**), L = M/K. Every map M → A kills K by
definition. Applying Hom_A(-,A) to 0 → K → M → L → 0 therefore gives

```text
L* ≅ M*,   K* ≅ Ext_A^1(L,A),
Ext_A^{j+1}(L,A) ≅ Ext_A^j(K,A)  for j ≥ 1.                   (9)
```

Choose a left add(A)-approximation a:M → R and put V = coker a.
Its kernel equals K: every map to A factors through a, and a itself
has target a direct summand of some A^m. Thus 0 → L → R → V → 0
is exact. Surjectivity R* → L* follows from the approximation property
and L* ≅ M*. Since R is projective, the long exact sequence and (9)
give

```text
Ext_A^1(V,A) = 0,
Ext_A^2(V,A) ≅ K*,
Ext_A^i(V,A) ≅ Ext_A^{i-2}(K,A)  for i ≥ 3.                  (10)
```

Consequently V is semi-GP if and only if K is totally A-orthogonal,
including degree zero. Under left Strong Nakayama this is equivalent
to K = 0, namely M torsionless. Minimality of the approximation is
not required for these conclusions, although it defines the usual
℧M unambiguously up to isomorphism.

This preserves the crucial limitation: a nonzero row d(M)^T E, or
Hom_A(M,A) ≠ 0, does not prove that the evaluation M → M** is
injective. The matrix criterion rules out K only after establishing
that K is totally A-orthogonal, equivalently the closure property
V in the semi-GP category. That closure is not supplied by the Euler
calculation. No GSC horn except the totally A-orthogonal one has
been removed by (4).

## 6. Canonical implications

The weighted matrix identity corrects the nonsplit scope of the earlier
scalar formula and excludes left Strong Nakayama witnesses whenever the
Cartan matrix is nonsingular. The right Nakayama operator is invertible
on the quotient by the Euler radical; its restriction to that radical
remains uncontrolled. The evaluation-kernel formulas preserve the separate
torsionlessness gap. Neither a general Strong Nakayama nor a Gorenstein
symmetry resolution is obtained.

The former scalar-additivity catalog entry is subsumed by claim 68.
Subsequent current claim coordinates are renumbered; historical notes
retain their original citations.

## 7. Comparison sources

- Current GSC claim 68 and its proof note
  `threads/gorenstein-symmetry-proof/notes/2026-08-01-004500-the-euler-vector-of-a-finite-id-algebra-and-a-free-case-of-snc.md`,
  especially Lemma P59-2, Corollary P59-5, and Lemmas P59-8/P59-9.
- The former scalar-additivity entry (claim 70 before this checkpoint) and
  `threads/gorenstein-symmetry-proof/notes/2026-08-01-004014-the-euler-barrier-why-every-dimension-count-in-this-thread-is-tautological.md`,
  Proposition P61-1: the scalar additivity already included in (1).
- Current GSC claim 67: the extra grade hypothesis in the conditional
  SNC-to-GSC application. We have stated the exact direction needed
  rather than importing its nonstandard use of “Auslander-Gorenstein”.

No numerical computation is used. Publication novelty is unchecked.
