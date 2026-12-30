# Trace symmetry by ordinary module characters

Date: 2026-12-27T12:24:12+09:00
Agent: Codex /root. The partial trace comparison and one-sided reduction build on Codex /root/winding.
Status: proved/agent. No independent audit or owner check.

Let A be a split finite-dimensional algebra over a field k of characteristic
zero. Write products of bimodules over A. Let M be a finite bimodule
projective separately on the two sides, with a bimodule map ε:M→A.

**Theorem.** Suppose one of the two contractions

    a = ε M,       b = M ε   from M² to M

is invertible modulo maps through projective bimodules. Then M⊗_A− has
equal integer traces on K₀(proj A) and K₀(mod A). In fact the two
characteristic polynomials agree.

We compute the trace on composition classes by a formula visibly
invariant under passage to the opposite algebra. We use the degree-zero
comparison of [the partial trace argument](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md)
on a smaller space defined by characters. This eliminates the need for
a separate homology calculation, reduction to a finite field or a
lifting argument for matrices.

## Characters with coefficients

For a finite bimodule X let C(X) ⊆ Homₖ(X,k) be spanned by

    χ_{V,u}(x) = tr_V(v ↦ u(x⊗v)),

where V is a finite left A-module and u:XV→V is A-linear. Three
elementary facts explain the choice.

* C(A) has the simple characters as a basis. Indeed u is then an
  A-endomorphism of V. Filter by radical powers, which it preserves.
  On each semisimple layer the trace is a sum of simple characters
  weighted by the traces on their multiplicity spaces. Conversely
  take the identity on each simple. Evaluating at one primitive
  idempotent per type proves independence.
* Every character satisfies χ(ax)=χ(xa) by cyclicity. Rotation
  defined by χ′(y⊗x)=χ(x⊗y) identifies C(XY) and C(YX).
  For u:XYV→V use YV and Yu:YXYV→YV. The traces agree by reversing
  the order of the maps v↦y⊗v and w↦u(x⊗w).
* The same space results from right modules. Transpose the operators
  on V to the dual right module. Explicitly the structure map sends
  λ⊗x to the functional v↦λ(u(x⊗v)).

Precomposition by a bimodule map preserves these spaces.

## Two operations

For f:XM→MY use the maps

    T(f): C(Y) → C(X),       χ_{V,u} ↦ χ_{MV,(M u)(f V)},
    R(f): C(MY) → C(MX),     χ ↦ (m⊗x ↦ χ(f(x⊗m))).

The second uses rotation. For well-definedness of the first, choose
right projective coordinates m=Σ m_i g_i(m) on M. Write
f(x⊗m_i)=Σ y′⊗y″ with y′ in M and y″ in Y. Then

    T(f)χ(x) = Σ_i Σ χ(g_i(y′) y″).                           (1)

Indeed take the trace on MV by inserting the identity through the
copies of V given by the coordinates. This shows linear dependence
on f and χ. Both operations are natural in X,Y.

When X=Y put

    λ(X,f) = tr T(f) − tr R(f).

We will use the following elementary calculation, proved below.

**Closing lemma.** If f factors through a projective bimodule, then
λ(X,f)=0.

## The symmetry formula

First suppose a and b have a common inverse Δ:M→M² modulo maps
through projective bimodules. Then

    λ(A,1_M) = λ(A,bΔ) = λ(M,Δa) = λ(M,1_{M²}).                (2)

The outer equalities use the closing lemma. For the middle equality,
the two T operators have the factors T(Δ) and precomposition by ε
in opposite orders. The same holds for the two R operators, with
precomposition by M ε in place of ε. Use tr(UV)=tr(VU).

Evaluate the ends. At A, T(1_M) takes the character of V to that of
MV, so its matrix is the composition matrix by additivity of characters.
R(1_M) is the identity on C(M). At M, T(1_{M²}) is the identity on
C(M) since (1) gives Σ χ(g_i(x)m_i)=χ(x). Finally R(1_{M²}) is the
swap σ on C(M²). Therefore

    tr on composition classes = 2 dim C(M) − tr(σ | C(M²)).   (3)

The right side is identical for the opposite algebra. The composition
matrix on right modules is the transpose of the left projective
matrix, since the dimension of tensor product pairs right simples
and left indecomposable projectives as dual bases. This proves the
integer trace equality by characteristic zero.

## Proof of the closing lemma

By linearity we can take f to be

    XM → A⊗ₖA → MX,

with first map β and second given by 1⊗1 ↦ m⊗x. Indeed a projective
is a summand of a free bimodule, and one can expand the images of
the generators into pure tensors. For z∈X write

    β(z⊗w) = Σ r_j ⊗ h_j(w),

where the r_j and right A-linear h_j:M→A depend on z. Both T(f)
and R(f) factor through A* as follows, with the second arrow evaluated
at z or w⊗z respectively.

    T(f): χ ↦ (t ↦ χ(x t))   ↦ Σ ℓ(h_j(r_j m)),
    R(f): ψ ↦ (t ↦ ψ(t m⊗x)) ↦ Σ ℓ(h_j(w) r_j).

Here ℓ denotes the functional from the first arrow. For T substitute
in (1) and use

    Σ_i χ(g_i(r_j m) x h_j(m_i)) = χ(x h_j(r_j m)).

For R use ψ(r_j m⊗x h_j(w))=ψ(h_j(w) r_j m⊗x).
The second arrows take every ℓ into the indicated
character spaces. For T the value is the trace on M of the map

    w ↦ Σ r_j m ℓ(h_j(w)),

induced by β followed by r⊗s ↦ r m ℓ(s), a left linear map.
For R use precomposition by β and rotation on the character
r⊗s ↦ ℓ(sr) of A⊗ₖA. This is a character by taking V=A and
u((r⊗s)⊗v)=r ℓ(sv).

Compute both traces instead on A*, reversing the arrows. Now take
the expansion of β at z=x. Using β(xt⊗w)=β(x⊗tw) for the
first, the two operators are dual to

    t ↦ Σ h_j(t r_j m),         t ↦ Σ h_j(t m) r_j.

Their traces agree termwise by interchanging right multiplication
by r_j with t ↦ h_j(t m). This proves the lemma.

## One contraction and all powers

Suppose only a is invertible modulo projective bimodule maps,
reversing sides if needed. In this quotient write e=b a⁻¹ on M.
Tensor by M preserves the quotient on either side. Cancelling a
in a(a M)=a(M a) gives a M=M a=b M, so e M=1. Thus
e b=b(e M)=b and e²=e. In particular if b is invertible too,
we already have a=b.

Split e as the projection onto N in M=N⊕L modulo projectives.
Indeed on deleting projective summands, the maps factoring through
projectives form an ideal in the radical by Krull–Schmidt, and
idempotents lift modulo nilpotent ideals. Put the deleted summands
in L. Then LM is projective by e M=1. Since a intertwines M e and e,
it induces an isomorphism MN→N in the quotient. Here LN is zero,
and b=e a, so the two contractions on N² for ε|_N coincide and are
invertible there. Apply (3) to N.

For clarity, the remaining linear algebra also proves the
characteristic polynomial assertion. For any such bimodule with
projective and composition matrices U,V, write D for the Cartan
matrix. Then DU=VD, so the uncancelled actions are those on ker D
and coker D over ℚ. A projective bimodule acts by zero on these
two spaces, since each exterior projective acts by matrices ZD,DZ
for a common matrix Z. Hence L acts by square-zero operators there
since L² is projective. Its trace discrepancy is zero, proving
the trace theorem for M by additivity.

Finally M acts by idempotents on these same two spaces since M²
is stably isomorphic to M. Stable isomorphism amounts to isomorphism
after adding projective summands by Krull–Schmidt. The two spaces
have equal dimensions and the two idempotents have equal traces,
hence equal characteristic polynomials. This completes the proof.
