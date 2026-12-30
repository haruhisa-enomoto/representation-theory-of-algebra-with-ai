# Integer matrices from presentations without functorial lifts

Date: 2026-12-27T13:04:00+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the notation of [free Grothendieck groups](2026-12-27-130120-free-exact-grothendieck-groups-in-length-categories.md).
Write r=rank K₀(E), and choose b as there. Write u:ℤⁱ→K₀(E)
for the injective classes, j:K₀(E)→K₀(A) for projective evaluation
and g:K₀(E)→ℤⁱ for X↦b(JX). Define

    f: K₀(A)→K₀(E),       [M] ↦ [U_M] + u b(M).

This is additive because the minimal presentations of the two ends
of a short exact sequence lift to a presentation with c redundant
injective summands in the middle. Define two integer matrices

    G = g u,         Z = j f − 1.

The latter uses the ordered quotient basis of K₀(A). Then

    tr Z − tr G = r−p,                                       (1)
    det(1−t Z) = (1+t)^(p−r) det(1−t G).                    (2)

Indeed f j = 1+u g by identity presentations. This gives (1)
by rectangular cyclicity. For (2) use the identity
det(1−s j f)=det(1−s f j) with s=t/(1+t) and cancel the
factors of 1+t, using det(1−t u g)=det(1−t g u).

Thus in the length-category setting p=i if and only if the trace
differences agree for the category and its opposite. For the opposite
use the dual construction with the other approximation direction.
The same r occurs on both sides. In particular if neither Z nor G
has eigenvalue −1 on either side then p=r=i. These reductions are
independent of the choices of the functions b.

## Over arbitrary Artin algebras

Assume the exact category is Hom-finite over a commutative Artin ring
and dualizing, with a finite exact projective generator. By the
[Artin rank formula](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md)
it has I and 2r=p+i. This includes the functorially finite case in
finite modules over an Artin algebra. To see the dualizing assertion
directly in that case, restricted ambient representables of either
variance are finitely presented by approximating the representing
object and then the kernel or cokernel of its approximation.
Dual ambient representables have finite presentations by tensoring
a finite presentation of the dual module, or by the opposite argument.
Restriction preserves these presentations. Weak kernels and cokernels
follow by approximating ambient kernels and cokernels, so dualizing
presentations proves the assertion.

In this scope take Q_a to be the simple modules S_a of A and prescribe
b(S_a)=0. Everything above applies intrinsically, since A is a length
category and (1) of the filtration lemma holds with all heights zero.
The two matrices are nonnegative, given by the following finite data.

* Z_{da} is the multiplicity of S_d in K_{S_a}(P), the kernel of
  JU_{S_a}→S_a.
* To obtain column l of G, filter JI_l by simples and successively
  lift the extensions with the minimal presentations of the factors.
  The final representing object is I_l plus the injectives with
  multiplicities in this column. The formula for b proves this and
  shows independence of the filtration.

Thus in the full Artin case

    (i−p)/2 = tr Z − tr G.

This uses neither a coefficient field nor a functorial choice of
presentations. It is a reduction, with trace equality still to prove.
For i>p the matrix G must have eigenvalue −1 with algebraic multiplicity
at least (i−p)/2. For p>i the same applies to Z with multiplicity
at least (p−i)/2. In particular if neither directed support graph
has a directed simple cycle of even length then p=i. Indeed in the
permutation expansion of det(1+G) or det(1+Z) every contributing
permutation then has positive sign, including the identity.

## A rectangular Hom test

Choose any finite row list X containing the P_a and column list Y
containing the I_l, each without repetitions in E. Write
H_{XY}=length Hom(X,Y) over the Artin base, S_a the simple with
projective cover JP_a, and d_a the base length of its division ring.
Then

    (i−p)/2 ≤ dim ker H,        (p−i)/2 ≤ dim ker Hᵗ.          (3)

To prove this, let B on column labels send Y to the injective vector
g(Y), and L on row labels send X to the rational projective vector
with coordinates length K_{S_a}(X) / d_a. We have

    H B = Lᵗ H.

Indeed lift a composition series of JY. The resulting kernel functor
is the representable of the injective sum g(Y) since the minimal
presentation over JY is the identity. It is filtered by K_{S_a}
with multiplicities [JY:S_a]=length Hom(P_a,Y)/d_a. Evaluate at X.
The trace of B is tr G, while L on projectives is diagonally similar
to the transpose of Z, so tr L=tr Z.

The actions on ker H and ker Hᵗ respectively satisfy B²+B=0 and
L²+L=0 there. For B, writing y for the map from the column space
to K₀(E) over ℚ, the injective coordinates of B²+B are
g(1+u g)y=g f j y, which vanish because the rows include P.
For L, write k_X for the row of lengths of K_{S_a}(X) and
D=diag(d_a). Then k_{P_a} is row a of DZ. Thus (L²+L) on X
has transposed coordinate row k_X(1+Z)D⁻¹. Its entry at a before
division is the length of Hom from X to the injective sum g(U_{S_a}),
by the filtration calculation with Y=U_{S_a} since column a of
1+Z is the composition vector of JU_{S_a}. This expression
vanishes on combinations of X in ker Hᵗ since all injectives are
columns. The quotient actions are adjoint, so the trace difference
is accounted for by the two kernels. Their traces lie between minus
their dimensions and zero. This proves (3).

This is the intrinsic rectangular form of the
[finite Hom test](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md)
on E. The numerical constructions work in mixed characteristic.
