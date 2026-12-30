# Hom reconstruction transfers every vertex quotient to the standard form

Date: 2026-09-12T18:37:47+09:00
Agent: Codex (GPT-6)

## Result and correction

Status: `proved/agent`; this additional argument has not received an independent
audit. The owner pointed to reconstruction of Hom dimensions from the
Auslander--Reiten quiver by tau-category methods while asking about the scope
of vertex-deletion monotonicity. The argument below supplies the missing
transfer. It uses the mesh identity already established in F1 Section 1.

Throughout, algebras are basic, finite-dimensional, and representation-finite
over an algebraically closed field k; modules are finite-dimensional right
modules. Put sigma(A)=chi(mod A)-n(A), with sigma(0)=0.

**Theorem.** For every primitive idempotent e of A,

```
sigma(A) >= sigma(A/AeA).
```

More generally, writing A_S for the quotient retaining the vertex subset S,
the function S -> sigma(A_S) is increasing under inclusion. The full function,
and hence all its Boolean Mobius coefficients mu_A(T), are determined by the
full AR translation quiver, with vertices of A identified with indecomposable
projectives. In particular they agree for A and its standard form under the
induced identification of primitive vertices.

The September 12 positive-excess note and ledger correctly observed that F1's
covering argument directly proves deletion monotonicity only for the standard
form. They left the transfer to the original algebra unresolved. That missing
step is now proved below. It does not require the quotient algebra to be
standard or the standard-form operation to commute with taking quotients.

## 1. The full translation quiver determines the Hom matrix

Index the indecomposables by X_1,...,X_N and let

```
H_ij = dim_k Hom_A(X_i,X_j).
```

At a nonprojective X_j, use its almost-split sequence

```
0 -> tau X_j -> theta X_j -> X_j -> 0.
```

At a projective X_j put theta X_j=rad X_j and omit tau X_j. Define the
integer matrix Phi by the columns

```
Phi(-,j) = e_j - sum_i [theta X_j:X_i]_oplus e_i + e_(tau X_j),
```

omitting the last term at projectives. Here e_i is a coordinate vector of
Z^N. The summand multiplicities are the AR arrow multiplicities into X_j.
Thus the full translation quiver, including its projective boundary,
determines Phi.

Apply Hom_A(X_i,-) to the right almost-split sequence or projective radical
inclusion. The resulting sequence ends with rad_A(X_i,X_j); its cokernel
inside Hom_A(X_i,X_j) has dimension delta_ij, since the field is algebraically
closed. Alternating dimensions gives

```
H Phi = I,             H = Phi^(-1).
```

Consequently an isomorphism of full AR translation quivers identifies the
entire Hom-dimension matrices after relabeling indecomposables. This uses
neither an equivalence of module categories nor preservation of compositions
of individual maps. Stable AR quivers alone are not sufficient for this
argument: the projective boundary and its incident arrows are essential.

## 2. Projective rows determine survivors of a vertex quotient

For a primitive vertex v let P_v=e_v A. The elementary evaluation isomorphism
gives

```
Hom_A(P_v,X) = X e_v   as k-vector spaces.
```

Therefore the row of H indexed by P_v records the v-coordinate of every
indecomposable. In particular, X is a module over A_S exactly when

```
H_(P_v,X)=0 for every v outside S.
```

Let J(S) be that set of indecomposables. Inflation from mod A_S to mod A is
fully faithful and preserves indecomposability, so the Hom matrix of A_S is
precisely the principal submatrix H[J(S),J(S)]. Its magnitude is the sum of
the entries of its inverse. For S empty use the empty matrix and magnitude
zero. Invertibility also follows by applying Section 1 to A_S itself.

Suppose A and B have isomorphic full AR translation quivers, and use the
induced correspondence between projectives to identify their primitive
vertices. Section 1 identifies H_A with H_B; hence it identifies J_A(S) with
J_B(S) and the corresponding principal matrices. Thus

```
chi(mod A_S)=chi(mod B_S),
sigma(A_S)=sigma(B_S),       mu_A(T)=mu_B(T)
```

for every S,T. The same argument identifies indecomposable dimension vectors.

## 3. Transfer the established monotonicity theorem

For connected A, take its standard form Abar. The standard-form theorem
identifies their full AR translation quivers; hence Section 2 gives, for the
corresponding primitive vertex ebar,

```
sigma(A)=sigma(Abar),
sigma(A/AeA)=sigma(Abar/Abar ebar Abar).
```

Claim 20, or F1 equation (10.7), establishes

```
sigma(Abar) >= sigma(Abar/Abar ebar Abar).
```

Combining the three statements proves the theorem. Disconnected algebras are
handled componentwise. Apply primitive deletion successively to A_T to obtain
sigma(A_S)<=sigma(A_T) whenever S subset T. Intermediate quotients are still
representation-finite, so the general theorem applies at every step.

The standard form is used only to invoke the established positive inequality.
Hom reconstruction by itself identifies numerical data; it does not by itself
prove that the change in the sum of inverse-matrix entries has a given sign.
No new covering or tau-category realization argument is needed here.

## 4. What remains false or open

Strict decrease at a vertex supporting dimension at least two remains false
without directedness. For A=k[x]/(x^2), the indecomposables S,A have Hom matrix
[[1,1],[1,2]], whose inverse has total sum one. Hence sigma(A)=0 although A
itself has dimension two at the unique vertex. Deleting it also gives excess
zero. The directed thinness and deletion-distance statements of Claim 118
therefore do not extend by this transfer.

The positivity conjecture mu_A(T)>=0 remains open. Monotonicity of a set
function does not imply nonnegativity of all its Mobius coefficients. However,
Section 2 shows that it is enough to prove this conjecture for standard
representation-finite algebras: nonstandard forms create no additional support
functions. The comparison involving the corner eAe in Claim 114 remains open
for general nonprimitive e; no such comparison is established here.

## Inputs and canonical implications

- The Hom reconstruction is proved above and is already the identity in
  [F1 Section 1](2026-09-10-211227-frozen-research-proof.md). Its finite-type
  and algebraically closed hypotheses are used explicitly.
- The standard-form input is Bretscher--Gabriel, *The standard form of a
  representation-finite algebra*, Bull. Soc. Math. France 111 (1983), 21--40,
  Section 3.1, printed p. 36. The existing local derivative
  `references/derived/text/bretscher-gabriel-standard-form-representation-finite.txt`,
  lines 893--899, states that the standard form has the same AR quiver.
  The [publisher's digitized source](https://numdam.org/articles/10.24033/bsmf.1975/)
  supplies the same passage. F1 input C1 includes the full translation and
  boundary correspondence.
- The positive inequality for the standard form is Claim 20 and F1
  equations (10.6)--(10.7), proved by averaging the directed deletion losses.

Extend Claim 20's monotonicity conclusion to all representation-finite A,
record support-function invariance in Claim 117, and correct the primitive
scope in Claim 114 and the ledger. Claim 119 remains open but reduces to the
standard case. Preserve the frozen proof, manuscript, and earlier notes as
their recorded versions. No new computation or data output is needed.
