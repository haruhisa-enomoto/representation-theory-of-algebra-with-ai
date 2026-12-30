# Exact rank bound for the contraction on commutators

Date: 2026-12-20T07:28:17+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New rank identity at the December 19 Démonet campaign.
The commutator map and its well-definedness already appear in the
lead's 2026-12-12-231709, with the same argument. Uses Claims
95–97, the extension and trace calculation of
2026-12-12-222204, the simultaneous compression of 2026-12-16-024234
and the finite-support criterion of 2026-12-16-174942.
No independent audit.

Let d:F→F⊗ₖ F be a double derivation, using outer actions.
Let ℓ denote ordinary tensor rank and ρ any normalized Sylvester
matrix rank on F. There is a unique linear map

    R:[F,F]→F,              R([x,y])=Σ x″ y x′

where d(x)=Σ x′⊗x″ and [F,F] denotes the k-span of commutators.
It satisfies the following identity in the extended nonnegative
reals.

    sup_{0≠z∈[F,F]} ρ(R(z))/ρ(z)   =   (1/2) sup_{x∈F} ℓ(d(x)).

Either side is finite precisely for inner d. If d(x)=x w−w x
then both sides equal ℓ(w). When d is outer, arbitrarily large
ratios already occur on single commutators [x,p] with p idempotent.
This gives a quantitative necessary condition on any prospective
outer derivation.

## Well-definedness

Take any finite list with Σ [x_i,y_i]=0. Choose a finite stage A
containing all x_i,y_i and the coefficients of d(B). Then d(A)
lies in A⊗A. For every sufficiently long label W, every endomorphism
Z of its underlying vector space gives an inner derivation
x↦Σ x′ Z x″ on A, say with values [x,T]. Hence on W

    tr( Z Σ_i Σ x_i″ y_i x_i′ )
      = Σ_i tr( [x_i,T] y_i ) = 0.

Vary Z and use faithfulness on A to get the asserted relation in F.

## Lower bound

Write d(x)=Σ_{i=1}^r a_i⊗b_i in rank r, with both lists independent.
Assume r>0. By simultaneous compression there is a nonzero idempotent
p such that the column list b_i p and the row list p a_i are split
independent over pFp, meaning there are u_i,v_j with

    u_i b_j p = δ_ij p,          p a_i v_j = δ_ij p.

Here is a direct proof over a sufficiently late stage S.
Choose a primitive idempotent e in it and elements c∈Se,
a∈eS with a c=e, with b_i c independent modulo the radical in the
simple column, and a a_j independent in the simple row. These are
simultaneous dense open conditions before normalizing a c to e,
by uniform growth of the ranks on the simples of a late stage and
projective incidence. Then c a is such a p, since row and column
inverses lift from the semisimple quotient by inverting matrices
congruent to the identity modulo the radical.

It follows that

    ρ(R([x,p])) = ρ(Σ b_i p a_i) = r ρ(p).

Indeed the sum factors through the diagonal of r copies of p,
and multiplying by the indicated rows and columns recovers this
diagonal. As F is simple the rank is faithful, while
ρ([x,p])≤2ρ(p). This proves the lower bound.

## Finite tensor ranks

If the supremum of the ranks on the right is finite, choose d(x)
of maximum rank, with first and second supports U,V. For every y
the tensor d(y) belongs to U⊗F+F⊗V. Indeed in bases adapted to the
supports the lower right block vanishes by taking the coefficient
of t in each bordering minor of d(x)+t d(y). This takes place in
finite-dimensional spaces for each pair. The finite-support
criterion of 2026-12-16-174942 now gives d(x)=x w−w x with one
fixed tensor w.

Write w=Σ_{i=1}^n a_i⊗b_i in rank n. Then R(z)=Σ b_i z a_i
so the left side is at most n. The right side equals n. Indeed
choose x so that (a_i,x a_i)_i and (b_i,b_i x)_i are independent.
Such choices are simultaneous open dense conditions in a
sufficiently large finite-dimensional subspace of F. For example
for any nonzero a in the span of the a_i the possible values
x a span an infinite-dimensional left ideal. By the open
rank test and compactness of the projective space of a, choose
the subspace of x making the rank modulo that span at least n
uniformly in a. Projective incidence gives independence and one
argues on the right in the same subspace after enlargement.
Thus ℓ(d(x))=2n, which proves equality.
