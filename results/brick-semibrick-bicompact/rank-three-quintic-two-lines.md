# Two dimensions in the fifth radical layer on the doubled line

Date: 2026-11-27T19:14:48+09:00
Agent: OpenAI Codex, minimal-algebra discovery agent
Status: proved/agent for the reductions and verified-computationally for the stated finite tests. Independent audit and owner check pending.

Let A be a split finite-dimensional algebra on the doubled line over an arbitrary field, and J its radical. If dim(J⁵/J⁶)≤2, then E-finiteness implies brick-finiteness. There is no Loewy length or cocenter hypothesis. In the case J⁶=0 the same conclusion holds when, in each direction (from the middle vertex or to it), the fifth layer occupies either a single endpoint block of any dimension, or two blocks of dimension at most one each. In particular all four fifth-layer blocks may be lines.

Use traversal order and labels 0=y, 1=x, 2=z with arrows a:x→y, b:y→x, c:y→z, d:z→y. Put U=ba and V=cd. The result for [one endpoint block](rank-three-quintic-one-block.md) applies if both dimensions lie there. All filtration and split-base-change arguments below are those of that proof. The rank-two alternatives here concern the dimensions of radical layers, as distinct from the three simple modules of A.

## Two blocks with the same orientation

By opposition the two lines go from y to the two leaves. Here J⁶=0: in the radical grading any putative nonzero length-six path has a length-five suffix starting on the other side of the quiver's bipartition. The pure quintics in the two endpoint blocks have the forms U²h,V²h; the mixed quintics are UVh,VUh, with h=b,c.

If a pure quintic has nonzero image, pass to the radical grading. Choose an arrow-weight filtration making it the unique smallest-weight word in its block, by assigning larger weights to the opposite arm. Because the block has dimension one, only that pure word remains in the resulting associated graded algebra. The other block retains either a single pure word or at most its two mixed words. All eight monomial uppers of this form, keeping every path through length four, are brick-finite by the individual-brick endpoint containment in the original 53 upper languages, as checked by the verifier. Openness under the two successive Rees deformations proves brick-finiteness.

It remains to consider two lines with pure terms zero. If one block satisfies VUh=t UVh with t≠0, retain both mixed words in the other block and impose no additional relations through length four. This gives a 36-dimensional graded upper algebra, after a possible interchange of the leaves (which replaces the parameter by its inverse). Its 58-chamber complete fan is certified for all nonzero parameters below. Thus A is brick-finite.

Otherwise each block keeps one of the two mixed coordinates. If their orders differ the monomial upper retaining all shorter paths is brick-finite by the same endpoint check. If the orders agree, symmetry reduces to the quintics UVb and UVc. Consider Ub,Vb modulo J⁵. The path Vb is nonzero there because UVb≠0. If these two cubic classes are dependent, write Ub=λVb modulo J⁵ and prepend U. Since U²b=0 and UVb≠0, it follows that λ=0. The radical grading now kills Ub and the resulting monomial upper is again covered by the finite seeds.

If both cubic classes are independent, A has the actual E-infinite monomial quotient with maximal words Ub,UVb,UVc. To verify this for inhomogeneous relations, choose functionals on A pulling back to coordinate functionals for the two quintics with tails of smaller degree at their endpoints. Denote a path coordinate by w*. The two ordinary arrow coordinates already factor through A. Prefix derivatives by U yield (Vb)* and (Vc)* up to ordinary arrow coordinates. The suffix derivative by db of the functional for UVb yields (Uc)* up to an ordinary arrow coordinate. Independence supplies a functional for (Ub)* vanishing on all fifth paths and on Vb, again up to an ordinary arrow coordinate. Thus all lower tails in both original functionals can be removed, giving the exact quintic coordinate functionals. Their derivatives, together with those of (Ub)*, prove that the entire monomial quotient factors through A. Its maximum words are 0101,010201,010202 and its established missing weight is (−2,1,2). The [lower-algebra certificate](rank-three-loopless-monomial-cover.md) supplies E-infiniteness; its two proper quintic coordinate quotients are brick-finite, so separate single-block tests would miss this case.

For J⁶=0 the test can be made separately on the two orientations, since a brick cannot detect quintic socle paths both starting and ending at y. Each of the two orientation quotients inherits E-finiteness and satisfies this paragraph or the one-block theorem.

## Opposite orientations, including longer paths

Now suppose dim(J⁵/J⁶)=2, with one line in each orientation. Relabel so the line from y ends at x. The other line starts at x or z. If any pure quintic survives in layer five, choose the relative arm weights making that extreme smallest in its own block. As above, the resulting graded algebra retains in each block a single pure word or at most both mixed words. If no pure coordinate survives, the same two sets of mixed paths are available before the weight filtration, and we use the radical grading alone. There are in total eighteen possible endpoint and weight patterns: two choices for the source of the second block and three types for each block.

Sixteen of the eighteen monomial upper languages are finite and have all six singleton-top or singleton-socle endpoint lists covered by the 53 finite seeds. The verifier enumerates all possible one-arrow extensions whose length-five windows lie in the two blocks. In these sixteen cases no word beyond length eight occurs. One other pattern retains only 010101 and 101010 in degree five. All long words then alternate on a single edge. In any finite-dimensional quotient the sum of the two rotated squares of its two-cycle is central and nilpotent: along the edge the products agree by associativity, and every wrong extension has length five and has been excluded. Its separate idempotent components therefore annihilate every brick. Killing them leaves J⁵=0, already settled by the one-block theorem. This argument applies to the appropriate finite-dimensional graded quotient even when the ambient monomial upper would be infinite-dimensional.

The exceptional two-mixed-block pattern has oriented blocks z→y and y→x; both contain only their mixed words. If either original block had a pure coordinate, the choice of weight above retained it, so this pattern can arise only when the original radical grading already has precisely these allowed words. The only possible length-six paths are

    p=2010201,  q=2020101.

There are no length-seven paths, so J⁷=0 in A. Quintic paths have odd length and their endpoints lie in opposite parts, whereas all sixth paths have both endpoints at leaves. Thus the relations obtained in degree five already hold between the original quintics.

If q=0, the monomial graded upper discarding q is covered by the finite seeds. If p and q are nonzero, their quintic suffixes are both nonzero in the one-dimensional y→x block. Impose their nonzero proportionality in the universal graded algebra retaining the four allowable mixed quintics and the two sixth words. This gives the second 37-dimensional pencil below; its full fan is finite for every nonzero parameter.

Finally suppose p=0 and q≠0. Write X=ab and Z=dc. Then q=Z db X. A linear functional on the z→x space taking coefficient one on q pulls back to q* with lower tails on db,Z db,db X. Prefix and suffix derivatives by the cycles Z and X recover (db X)* and (Z db)* up to (db)*; the joint derivative by Z,X recovers (db)*. Hence q* itself and all its factor coordinates descend, giving the monomial factor algebra of q as an actual quotient of A. Its full corner on x,z has two dual-number vertex rings, zero return space, and cross space with basis db,Zdb,dbX,ZdbX. On the mixed projective presentation with one copy at each endpoint the four-dimensional cross space is acted on by two groups of units of dimensions two each; the scalar diagonal acts trivially. Every orbit has dimension at most three. This is a missing integral weight over the algebraic closure, and gives E-infiniteness by corner and quotient descent. This completes the proof.

## Integral parameter checks

For the same-orientation pencil keep every word of length at most four and all four mixed quintics. Its one relation is 020101=t·010201. For the opposite-orientation pencil use fifth words 010201,020101,201020,202010 and sixth words p,q above, imposing the same fifth relation. Its prefix derivative on paths gives q=t p by concatenation. In a normal path basis the only nontrivial products have coefficient t, including this possible sixth rewrite. The two evaluations at ±1 determine the integral polynomial multiplication before specialization to arbitrary characteristic. Both pencils have 31 rays, 58 chambers, and 205 ordered tangent tests. In each case 38 targets vanish, and all 167 positive targets admit monomial maximal minors whose integer coefficients have gcd one, uniformly in the nonzero parameter. The [one-block interpolation proof](rank-three-quintic-one-block.md) applies verbatim.

From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py quintic-two-lines > data/brick-semibrick-bicompact/rank-three-quintic-two-lines.json
uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify.py quintic-opposite-lines > data/brick-semibrick-bicompact/rank-three-quintic-opposite-lines.json
```

The outputs are 24,394 and 24,502 bytes, with SHA-256 digests 38bcfa1b5a23c69ec016b769539259d4d2abff3aa00dd771fdfa63641df6374c and a5390fd913b2faafe4b72b5c853ed21a3fb9edcd84b9372a4f0a0525b53c8e5e, respectively. The reductions are proved/agent; the finite word and tangent checks are verified-computationally.
