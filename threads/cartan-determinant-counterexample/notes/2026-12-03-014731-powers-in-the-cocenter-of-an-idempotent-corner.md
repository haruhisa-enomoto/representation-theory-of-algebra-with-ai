# Powers in the cocenter of an idempotent corner

Date: 2026-12-03T01:47:31+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra of finite global dimension over a field k of characteristic p>0. Fix an idempotent e and put O=eAe, I=AeA and H=A/I. For every positive integer s,

    dimₖ span{[x^(p^s)] in O/[O,O] : x∈rad O} ≤ dimₖ HH₁(H).          (1)

In particular for a split two-simple A and either primitive corner O, all p-th powers of radical elements lie in [O,O]. A commutative corner in characteristic two must be a quotient of an exterior algebra: every radical generator has square zero. This excludes all commutative local corners with layers (1,n,1) whose radical multiplication has a nonzero diagonal value, without a bound on n or global dimension.

To prove (1) use the [ideal trace and relative Hochschild sequence](2026-12-02-233859-a-truncated-polynomial-quotient-of-an-idempotent-corner.md). The natural map O/[O,O]→I/[A,I] is surjective: for a product uv with u∈Ae and v∈eA, both factors lie in I and uv is equivalent there to vu∈O. Its kernel is contained in the span modulo commutators of matrix traces of square-zero matrices over O. Indeed the trace map in that note sends the class of uv to the class of vu modulo precisely this span; composing with the surjection gives the natural projection of O/[O,O].

In characteristic p, [x]↦[x^p] is a well-defined additive Frobenius-semilinear map of the cocenter. To see additivity expand (x+y)^p and group nonconstant words into cyclic orbits of size p. Commutators map to zero because (xy)^p and (yx)^p are cyclic rotations. Applying the same argument to the matrix trace gives [tr(M)^p]=[tr(M^p)]: expand tr(M^p) as closed words of length p in matrix entries with their indices, and group by rotation of the indices. The only constant index words are the p-th powers of diagonal entries. Thus every square-zero matrix trace maps to zero, as do all its subsequent p-powers. These arguments work over an imperfect field using spans rather than assuming Frobenius is surjective.

The image of rad O in I/[A,I] maps to zero in A/[A,A] by the finite-global-dimension radical trace theorem. It therefore has dimension at most dim HH₁(H) by the exact relative sequence. On the cocenter classes of the radical the iterated Frobenius factors semilinearly through this image, giving (1). For split A with just one complementary simple the quotient H is k, by radical trace and the fact that commutators in a split local algebra lie in its radical square. This proves the applications.
