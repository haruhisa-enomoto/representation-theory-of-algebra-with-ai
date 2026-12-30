# The shifted reverse loop on the doubled line

Date: 2026-11-29T13:53:35+09:00
Agent: OpenAI Codex
Status: proved/agent using exact characteristic-zero certificates. Independent audit and owner check pending.

Let A be a complex finite-dimensional algebra on the quiver a:x→y, b:y→x, c:y→z, d:z→y. Write products in traversal order and put P=ac, Q=db, X=ab, Z=dc, U=ba, V=cd. Suppose the x-to-z path space is ℂP and the z-to-x space has dimension three.

**Theorem.** If ZQ and QX are linearly dependent, or if QPQ≠0, then E-finiteness implies brick-finiteness. Up to opposition and exchange of leaves, the only remaining dimension-(1,3) case has Q,QX,ZQ independent and QPQ=0.

The [three-dimensional classification](2026-11-29-132900-one-dimensional-crossings-and-transport-of-the-leaf-loops.md) and [one-sided loop chain](2026-11-29-134727-a-one-sided-loop-chain-and-initial-relations-on-the-doubled-line.md) leave the shifted presentation D on

    XP=PZ=PQP=QPQ=QX³=X⁴=U⁴=Z³=V³=0,       ZQ=QX².

We prove that every E-finite quotient of D is brick-finite. Only the singleton top y and the singleton socle y require proof, by the [leaf support certificates](2026-11-29-134727-a-one-sided-loop-chain-and-initial-relations-on-the-doubled-line.md). In each case take the corresponding quotient D' by the largest ideal invisible between the specified top and socle. Then take its common quotient with A, and further quotient by the intersection of the annihilators of the bricks under consideration. Call the result E. It is E-finite, contains every such brick as a module, and identities holding on all of them hold in E. We may assume its two crossing dimensions are still one and three, by the [smaller-dimensional cases](2026-11-29-131940-demonet-for-two-dimensional-path-spaces-between-both-leaves.md). In particular Q,QX,QX² are independent in E.

Give b weight one, d weight two, and a,c weight zero. Each defining relation is homogeneous. For a relation in E we may keep its nonzero part of least weight in the associated graded quotient of D'. The flat degeneration and the further arrow-scaling and cocycle-twist degenerations used below transmit brick-finiteness back to E, as in the [initial-relation argument](2026-11-29-134727-a-one-sided-loop-chain-and-initial-relations-on-the-doubled-line.md).

## Top y

Here D' has dimension 47. It surjects onto the 23-dimensional monomial algebra on the factors of VUb,VUc,Vc, which misses (−2,2,1), in vertex order y,x,z. Some relation therefore hits one of these three coordinates. For the c endpoint the paths of increasing weight through weight three are c,Uc,Vc,VUc, with distinct weights. Killing any of them gives a brick-finite quotient, since each divides VUc or Vc and both single-word quotients have complete fans.

For the b endpoint, prepending d shows that the coefficients of b and Ub vanish and the coefficients of Vb and U²b sum to zero. All higher-weight terms vanish upon prepending d. A nonzero relation of least weight three therefore contains Vb. Otherwise the least weight is four, with a nonzero VUb coefficient among U³b, UVb and VUb. In this graded quotient retain the terms of smallest b-count by an arrow scaling. The representatives of each D' path class for this associated graded are those with largest b-count, determined by the single relation ZQ=QX². All five listed paths retain their representatives. In weight three Vb is the unique initial term. In weight four the pure word drops out if present, and a further cocycle twist selects VUb from a possible tie with UVb. The respective quotients of this monomial upper by Vb or VUb have complete fans.

## Socle y

Now D' has dimension 45. Take the quotient retaining the factors of aU³, aVU and dVU and all their equal representatives, closing again under factors. This 33-dimensional quotient misses (2,−1,−2). Its two-sided socle as a bimodule has basis

    aU³, aVU, dVU, dU²−dV.

A relation of E must hit one of the four path coordinates aU³,aVU,dVU,dV. Indeed the corresponding coordinate functionals restrict to a basis of the dual of this socle. Their translates generate the entire dual bimodule by Nakayama's lemma. If they all vanished on the relation ideal, E would surject onto the 33-dimensional quotient.

At the d endpoint postcomposition by b and independence of Q,QX,QX² exclude terms d,dU and force the coefficients of dU² and dV to sum to zero. The weight-four relation dU²=dV gives a brick-finite upper. The only remaining initial possibility is dVU=t dUV. In the further grading retaining terms of largest b-count the representatives of least b-count are dVU and dUV themselves. Twist to select dVU if both occur. Its monomial upper has a complete fan.

At the a endpoint a term of weight zero or one kills a or aU. A pure term of weight two kills aU² or aV. These words all divide aU³ or aVU, whose single-word quotients have complete fans. A mixed weight-two equation identifies aU² with a nonzero multiple of aV. Prepending Q gives dU³=t dUV. Since dU³=dVU, the preceding argument applies.

It remains to consider weight three, with terms aU³ and aVU. A coordinate equation was already checked. Write aU³=t aVU with t≠0. In the original relation the only possible higher term is aVU². Multiplication on the right by U shows that aVU² already vanishes, so the displayed equation holds in E itself. In D' the word aU³ is in the bimodule socle. Imposing the one-arrow extensions of aVU to be zero therefore loses no such quotient. In the resulting 43-dimensional upper both words are in the bimodule socle. Redirecting the coordinate of aU³ to t times that of aVU in its rational QPA multiplication table gives the exact family of 42-dimensional quotients. Determinant polynomials certify a complete fan with 39 rays and 74 chambers for every t≠0,1.

For t=1 the equality a(U³−VU)=0 combines with d(U³−VU)=0, the latter coming from the original shift relation. On each nonsimple brick with socle at y the top is supported on the leaves, so the images of a and d span its y-space. This gives U³=VU. The map a is injective since the socle omits x, and (U²b−Vb)a=0 then gives U²b=Vb. Therefore E is a quotient of the 37-dimensional algebra D'/(U²b−Vb).

In that algebra the quotient on all factors of aVU and dVU with their equal representatives has dimension 29, misses (2,−1,−2), and has bimodule socle basis aVU,dVU,dU²−dV. Again a relation hits aVU,dVU, or dV. The d-endpoint argument is unchanged. At the a endpoint the lower weights have already been treated, and aVU is now the unique path class in weight three. This proves the theorem.

## A bound for longer polynomial actions

Under the same one-dimensional forward-space hypothesis, suppose W=QPQ=0 and ZQ=QX^m for m≥2, allowing arbitrary reverse dimension. Every brick satisfies Z²=0 and QX^(2m)=0. In fact the vertex diagonal in order x,y,z

    X^(2m)−PQ X^(m−1),       U^(2m)+V²−VU^m−UVU^(m−1),       Z²

is central radical. Along a use aV²=aUV=0 and aVU^m=PQ X^(m−1)a. Along b use V²b=VU^m b and UVU^(m−1)b=bPQ X^(m−1). Along d the terms dU^(2m) and dVU^m agree and dUVU^(m−1)=W X^(m−2)a=0. Along c use U²c=0, together with UVUc=bPQP=0 for the mixed term at m=2. Thus the diagonal vanishes on a brick. Its x component gives QX^(2m)=0 after multiplication by Q.

Consequently for any polynomial transport ZQ=Qf(X) with f(0)=0 and W=0, all bricks of an E-finite A factor through a single quotient with reverse dimension at most six. Normalize f of finite order m by the change of arrow in the [transport theorem](2026-11-29-132900-one-dimensional-crossings-and-transport-of-the-leaf-loops.md). For m=2,3 use the displayed diagonal and cyclicity of Qℂ[X]. For m≥4 or f=0 the scalar-side orbit bound gives dimension at most three already before quotienting. In the invertible case the brick-finite transported upper has reverse dimension three.

The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_shifted_reverse_action.py) checks the exact rational tables, the path classes and socles of both E-infinite quotients, the monomial upper fans and the parameter polynomials. Reproduce the certificate after the QPA preflight with

    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_shifted_reverse_action.py | gzip -n > data/brick-semibrick-bicompact/doubled-line-shifted-reverse-action.json.gz

The compressed certificate has SHA-256 `6200e9b9fdc231161995b88e13860c4bb70b51f4b6b615ecea1dba794587ce36`.
