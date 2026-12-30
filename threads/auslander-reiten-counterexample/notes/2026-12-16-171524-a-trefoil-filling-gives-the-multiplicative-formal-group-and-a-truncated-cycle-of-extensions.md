# A trefoil filling gives the multiplicative formal group and a truncated cycle of extensions

Date: 2026-12-16T17:15:24+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Take [the pinned trefoil space Y_d](2026-12-16-170320-the-trefoil-exterior-and-punctured-dehn-fillings-in-the-arc-comparison.md#1-a-surgery-diagram-with-two-letters) with d=6l, l≥2. Use a field k in which 6(l−1) is invertible, containing a primitive sixth root t. Consider the two line systems of parameters 1,t. This note describes their extension closure **as local systems**. We will use this description for Massey products of ordinary ARC modules. The whole extension closure of those ordinary modules is larger.

Put r=1 in characteristic zero and r the largest power of char k dividing l otherwise. In particular r=1 when char k does not divide l.

**Theorem.** The extension closure of the two lines is equivalent to finite dimensional modules over the oriented two-cycle with all paths of length 2r+1 killed. Before reduction to a field the relation on the two arrows can be given by the multiplication-by-l series of the multiplicative formal group

    [l] (z)=(1+z)^l−1.

More precisely the formal calculations below work with nilpotent deviations and projective summands over ℤ[1/(6(l−1)),t]/(t²−t+1) and all its commutative algebras. No diagonalization of the deformation matrices over the base is needed.

## 1. Removing the centre

Use the presentation

    X²=Y³=(Y⁻¹X)^{6l}=Z.

It comes from the pinned trefoil presentation with x=X, y=Y. Since Z is central and acts trivially on the two factors, it is unipotent on every iterated extension. In particular its powers with denominators invertible in the base are unique in the unipotent series with constant term one. This follows recursively from the coefficient of the next unknown in the power equation. Put

    X₀=Z^{−1/2} X,         Y₀=Z^{−1/3}Y,          T=Y₀⁻¹ X₀.

Then

    X₀²=1,        Y₀³=1,         T^{6l}=Z^{1−l}.

Conversely require only that T^{6l} commute with Y₀, since it then also commutes with X₀. This power is unipotent and determines Z by the (1−l)-th root series. Undoing the normalization recovers precisely the given presentation. All these operations preserve intertwiners.

## 2. The two arrows

The two characters give eigenvalues 1,t² for Y₀ and 1,−1 for X₀. Decompose by the two character projectors of Y₀. These projectors are polynomials since the three cube roots are distinct with invertible differences, and the unused third projector is zero by the filtration. Denote the two summands by U,V. In this order the matrices are necessarily

    Y₀ = diag(1,t²),       X₀ = ( S   A  ),
                               ( B  −S' )

where A:V→U and B:U→V decrease the filtration, S=(1−AB)^{1/2} and S'=(1−BA)^{1/2}. Indeed the diagonal blocks are specified by the square equation and their signs on the factors. If a unipotent operator squares to 1−AB then it equals the square-root series of its square, by composition of formal series. The off-diagonal equations follow from S A=A S' and S' B=B S. The two arrows are otherwise arbitrary with nilpotent paths, until the centrality condition is imposed.

Set W=diag(AB,BA) and C=(1−W)^{1/2}. Using t⁻²=−t gives

    T=( S     A  ),           T²−(1+t) C T+t=0.
      ( −tB  t S' )

This identity follows by multiplying the blocks, with C commuting with T. Over the formal series ring in z let λ(z),μ(z) be the roots of

    X²−(1+t)(1−z)^{1/2} X+t=0

with constant terms 1 and t respectively. They exist and have unit difference. Modulo this quadratic the coefficient of X in X^{6l} is

    f(z)=(λ(z)^{6l}−μ(z)^{6l})/(λ(z)−μ(z)).

Commutation of T^{6l} with Y₀ is precisely

    f(AB) A=0,                f(BA) B=0.                                   (1)

The scalar part of the remainder of the power polynomial already commutes with both matrices.

## 3. The coordinate and the length

Put z'=φ(z)=(λ/μ)^6−1. Since λ μ=t, one has

    λ'(0)=−(1+t)/(2(1−t)),          φ'(0)=−6(1+t)/(1−t).

Both are units. In particular 1+t has norm 3 and 1−t norm 1 in the sixth-root ring. Thus φ is a change of formal coordinate, and f(z) is a unit times [l] (φ(z)). To put this coordinate on the two arrows replace A by (φ(z)/z)(AB) A and keep B. The new two-step paths are φ(AB),φ(BA), and the change is invertible by the inverse series. This gives the claimed multiplicative formal group relation on the arrows themselves.

Over k the order of [l] is exactly r, by the characteristic power identity. Hence (1) kills exactly the paths (AB)^r A and (BA)^r B and their consequences. Every module over this truncated cycle has nilpotent arrows in the path sense. Its path filtration gives the required iterated extension, and the matrices above define the inverse functor. An intertwiner preserves the two summands by the Y₀ projectors and then commutes exactly with A,B. This proves full faithfulness as well as essential surjectivity. All operations are exact by the projectors and underlying vector spaces.

The result is unchanged on any adjacent pair of the six characters s,st, by tensoring with the inverse of the first character. The two choices of primitive sixth root interchange the orientations.

## 4. Killing the regular fibre instead

Use the two words

    w_a=(b a)³ a,        w_b=a b a b a

in the [same comparison](2026-12-16-165756-from-word-substitutions-to-orthogonal-copies-of-a-space-of-local-systems.md), with the loop on the first output only. Here the lengths 7,5 equal the occurrence counts. Eliminate h=(ba)³ and change to generators x=b and y=b a. The second word gives x²=y³. Now pinning gives

    X²=Y³=1.

The common space is again the trefoil exterior and the pin kills its regular Seifert fibre. On our two characters simply use X₀=X, Y₀=Y. There is no last constraint in §2, so the extension closure is the category of nilpotent representations of the same two-cycle with no truncation. The two pins have different effects on long extensions even though both have abelianization of order six when l=2.
