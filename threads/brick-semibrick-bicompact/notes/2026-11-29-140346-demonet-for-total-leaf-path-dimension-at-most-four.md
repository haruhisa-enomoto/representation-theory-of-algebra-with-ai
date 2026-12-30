# Démonet for total leaf path dimension at most four

Date: 2026-11-29T14:03:46+09:00
Agent: OpenAI Codex
Status: proved/agent using exact characteristic-zero certificates. Independent audit and owner check pending.

Let A be a complex finite-dimensional algebra on a:x→y, b:y→x, c:y→z, d:z→y, with an arbitrary admissible ideal. Write h and k for the dimensions of the full path spaces from x to z and from z to x, including all lengths. A brick means a finite-dimensional module with endomorphism ring ℂ. An algebra is E-finite if every integral class of projectives lies in a cone of its two-term silting fan.

**Theorem.** If h+k≤4, then E-finiteness implies brick-finiteness. In particular any loopless three-vertex counterexample over ℂ has the doubled-line quiver and h+k≥5.

The [zero-turn theorem](2026-11-29-121523-demonet-for-the-doubled-line-with-one-vanishing-turn.md) covers min(h,k)=0 at arbitrary opposite dimension. The [two-dimensional theorem](2026-11-29-131940-demonet-for-two-dimensional-path-spaces-between-both-leaves.md) covers h,k≤2. At (h,k)=(1,3) the [shifted-action theorem](2026-11-29-135335-the-shifted-reverse-loop-on-the-doubled-line.md) leaves a single 55-dimensional algebra D. Write P=ac, Q=db, X=ab, Z=dc, U=ba and V=cd in traversal order. Its presentation is

    XP=PZ=PQP=QPQ=ZQX=Z²Q=QX²=X³=Z³=U³=V³=0.

In particular Q,QX,ZQ are independent. The [leaf-support result](2026-11-29-134727-a-one-sided-loop-chain-and-initial-relations-on-the-doubled-line.md) and opposition followed by leaf exchange leave top y. This symmetry takes the singleton socle y to the singleton top y while preserving this presentation.

## Two missing weights and cancellation at the hub

Let D' be the 45-dimensional monomial quotient of D retaining the factors of paths from y to either leaf. Its common quotient with A supports all bricks with top at y. Further quotient by the intersection of the annihilators of the nonsimple bricks in question and call the result E. It is E-finite. If either crossing dimension decreases the theorem follows from the smaller cases. Thus Q,QX,ZQ remain independent in E. On all the chosen modules b and c are surjective, since the top is at y. They are jointly injective on their common source since the socle omits y. These properties justify cancellation when an identity holds on the entire family.

The monomial algebras on the factors of {VUb,VUc,Vc} and {VUb,V²b} are quotients of D'. They miss (−2,2,1) and (−2,3,0), respectively, in vertex order y,x,z. For each set some relation in E has nonzero coefficient on a listed word, by the [coordinate-functional argument](2026-11-29-134727-a-one-sided-loop-chain-and-initial-relations-on-the-doubled-line.md).

The y-to-x basis of D' consists of

    b, Ub, Vb, U²b, UVb, VUb, V²b, UVUb.

In every relation the first three coefficients vanish. Prepending d sends those three words to Q,QX,ZQ and kills all later words.

Suppose first that some relation hits VUb. Prepending U isolates UVUb, which therefore vanishes. Since UVUc=bPQP=0, joint injectivity gives UVU=0. Surjectivity of b then gives aVU=0. The relation is now a linear combination of U²b, UVb, VUb and V²b. If at least one of the two pure coefficients, on U²b and V²b, vanishes, choose the arm weight suppressing the other pure term. The [cocycle twist](2026-11-29-130022-cocycle-twists-and-two-term-silting-fans.md) selects VUb from a possible tie with UVb, since their inversion counts differ. The monomial upper D'/(aVU,VUb) has a complete fan. Brick-finiteness passes back by openness in the two families.

If both pure coefficients occur, appending a isolates V²U since UVU=VU²=U³=0. Surjectivity of c gives dVU=0. Normalize the VUb coefficient and scale one arm to obtain

    VUb = U²b + p UVb + t V²b,     p∈ℂ, t∈ℂˣ.

In D'/(aVU,dVU) these four words belong to the two-sided socle. Every fiber of the resulting 36-dimensional family has a complete fan, certified below.

Suppose now that no relation hits VUb. The two lower algebras require a relation g hitting Vc or VUc and a relation f hitting V²b. The y-to-z basis of D' is c,Uc,Vc,VUc,V²c,V²Uc. The c coefficient in g vanishes by prepending a. Write i,j for its Uc,Vc coefficients. If i=0 and j≠0, postcomposition by db would give jV²b=0. This is impossible since V²b=cZQ and c is surjective. If i≠0, prepend V² to get V²Uc=0. Prepending V now gives i VUc+j V²c=0. If i=j=0, the VUc coefficient is nonzero; prepending V gives V²Uc=0, and g itself gives VUc=λ V²c. Thus in both cases VUc=λ V²c for some λ and V²Uc=0. Since V²Ub=cZQX=0, joint injectivity and surjectivity of c also give dVU=0.

The other relation takes the form

    V²b = r U²b + s UVb + h UVUb.

If s≠0, appending a gives UVU=0, hence aVU=UVUb=0. If s=0, pass to the ordinary radical grading to keep the quintic equation; the relations dVU=0 and VUc=λ V²c persist. For λ=0 give the z arm larger weight. The resulting upper D'/(dVU,VUc,V²b) has a complete fan. For λ≠0 scale one arm to set λ=1. When s≠0 impose both aVU=dVU=0 and V²b=r U²b+s UVb. When s=0 impose dVU=0 and V²b=r U²b. Each family has a complete fan for every parameter. This proves the theorem.

## The parameter certificates

| Equation on the indicated upper | Algebra dimension | Rays | Maximal cones |
| --- | ---: | ---: | ---: |
| VUb=U²b+p UVb+t V²b, t≠0 | 36 | 30 | 56 |
| V²b=p U²b+t UVb, VUc=V²c, aVU=dVU=0 | 35 | 29 | 54 |
| V²b=p U²b, VUc=V²c, dVU=0 | 39 | 29 | 54 |

The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_independent_reverse_actions.py) checks the path blocks, socle words, missing-weight pencils and monomial covers over ℚ. Removing the source socle coordinate and redirecting its output to the specified linear combination gives the exact multiplication table of each fiber, affine in the parameters. Each proposed finite fan is unimodular, sign-coherent, and has chambers on both sides of every facet. The verifier supplies full-rank minors for the degree-one Hom matrix on each ordered pair of rays in a common cone, including the self-pairs.

Here is how the minors are checked for every complex parameter. If a chosen square submatrix has value C at the sampling center, its change has at most k nonzero rows after possible transposition. Write the change as E(pD+tF), with E selecting those rows and the variables translated to the center. The determinant is det(C)det(1+(pD+tF)C⁻¹E), a polynomial of total degree at most k. Values on the integer simplex i,j≥0, i+j≤k recover it exactly by forward differences. Each stored minor includes its differential entries, selected rows and integer polynomial. Gröbner bases over ℚ show the polynomials have no common zero on the required parameter set. In the first family one may divide by powers of t since t≠0. For any fixed fiber and any cone, the finitely many open conditions on the differentials hold simultaneously by irreducibility of their product of affine spaces. The cover now proves brick-finiteness.

Reproduce the certificate after the QPA preflight with

    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_independent_reverse_actions.py | gzip -n > data/brick-semibrick-bicompact/doubled-line-independent-reverse-actions.json.gz

The compressed certificate has SHA-256 `fe32db69fd2f5f91ff453827b241f5ff905c41242537c486ed590b26de99cf01`.
