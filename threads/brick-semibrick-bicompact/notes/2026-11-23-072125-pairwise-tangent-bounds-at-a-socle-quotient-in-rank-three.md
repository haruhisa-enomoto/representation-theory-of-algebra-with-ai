# Pairwise tangent bounds at a socle quotient in rank three

Date: 2026-11-23T07:21:25+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check pending.

Let A be basic over an algebraically closed field of arbitrary characteristic. Let S be a subspace of the two-sided radical socle from projective vertex i to projective vertex j, with i distinct from j, and put B=A/S. Fix a list of distinct indecomposable summands W_p of one basic two-term silting complex over B. All their terms have the same sign at each projective vertex. Suppose A is E-finite. Choose minimal differentials for the W_p and lift each differential to d_p over A, giving a complex T_p. These lifts are presilting by the [individual lifting theorem](2026-11-18-145023-lifts-of-indecomposable-presilting-quotient-complexes.md).

Let U_p be the multiplicity space at i in degree minus one and V_p that at j in degree zero. The chain endomorphism algebra of W_p acts by residue matrices on U_p and V_p. Let h_p be the dimension of the image of its radical on the pair of spaces, taking a joint image in End(U_p) ⊕ End(V_p). It is zero when the two actions are scalar, in particular when both endpoint multiplicities are at most one.

For distinct p,q let e be the sum of the two dimensions Hom(T_p,T_q[1]) and Hom(T_q,T_p[1]) in the homotopy category over A. Then

    e² < 4(1+h_p)(1+h_q).

In particular, if h_p=h_q=0 there is at most one degree-one arrow between the two labels, counting both directions together. If h_p=1 and h_q=0 there are at most two. The first assertion holds with any number of labels in A.

## Pairwise tangent computation

Take m copies of p and n copies of q with m,n positive. With d the block sum of the lifted differentials, the fibre over the prescribed quotient differential is d+F, where the (s,t) block of F at single copies is F_st=S ⊗ Hom(U_t,V_s). Write R for the algebra of pairs of term maps (b,c) commuting with d modulo S. The units of R act on the fibre. Put ω(r)=bd−dc. At single copies let E_st be the cokernel of ω from R_st to F_st. This space is canonically Hom(T_t,T_s[1]): every degree-one map is a boundary modulo S by compatibility downstairs, and the boundaries in the fibre are exactly ω(R_st). The diagonal E_pp and E_qq vanish. All block spaces and maps amplify by the corresponding rectangular multiplicity matrices. The map R_pp to chain endomorphisms downstairs is surjective with nilpotent kernel, which acts trivially on both endpoint spaces.

There is a point d+ξ in the open orbit whose two square diagonal blocks of ξ vanish. Indeed the open orbit at this size projects openly onto the quotient open orbit, since reduction is a surjective linear map and the term units lift. Its intersection with the prescribed fibre is a nonempty relatively open orbit of the units of R. Each diagonal differential separately lifts a multiple of W_p or W_q. By the individual lifting theorem every such lift is isomorphic to the corresponding multiple of d_p or d_q. Block diagonal changes making these identifications belong to R's units, since both reduced differentials are the same prescribed representatives. The changes can alter the off-diagonal entries freely for this argument.

At this point the relative tangent map is onto F. Indeed the stabilizer is the unit locus in the vector space of commuting pairs and hence smooth in every characteristic. The differential sends r to ω(r)+bξ−ξc. Project its off-diagonal part onto the two rectangular arrays with entries in E_qp and E_pq. All of ω disappears. Only the *diagonal* blocks of b,c contribute to the remaining projection, since ξ has zero diagonal and there are just two labels. Multiplication on entries of S uses only endpoint residues. For p the diagonal block therefore contributes through a space of dimension at most (1+h_p)m², including its scalar part. The analogous bound for q is (1+h_q)n². The simultaneous scalar on both labels acts trivially. Surjectivity gives, for all m,n ≥ 1,

    e mn ≤ (1+h_p)m² + (1+h_q)n² − 1.

If e>0, set m=e and n=2(1+h_p). Substitution gives e² < 4(1+h_p)(1+h_q); for e=0 the strict bound is automatic.

## Consequence in rank three

If the list has at most three labels and all h_p vanish, its lifted degree-one quiver has no loops and at most one arrow per unordered pair. Each connected component has positive definite root form except possibly a triangle. For the triangle the form is one half the sum of the three squared pairwise differences of its coordinates, independent of orientation. Its only nonnegative null direction is (1,1,1). The [quiver-root bound for lifts](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md) gives q(m)≤1 for the coefficients of an indecomposable presilting in this cone (integral since the quotient chamber is unimodular). Thus an infinite collection would accumulate on the ray of the sum of the three quotient g-vectors. This integral ray is covered by E-finiteness and has a locally finite neighbourhood by the [rank-three finite-star theorem](2026-11-10-234944-rank-three-finite-stars-and-planar-incidence.md). This contradiction gives finiteness. The same reasoning in lower-dimensional faces uses the positive definite bound. No orientation or acyclicity of the triangle is required.

Consequently, if A has rank three, B is brick-finite, and the actions are scalar for every summand of every quotient chamber meeting both signed endpoints, A is brick-finite. The finitely many chambers of B cover weight space. In chambers omitting one signed endpoint F is zero and the block sums of lifted quotient summands give the open orbits. Thus for each choice of S in a minimal rank-three counterexample some quotient chamber with infinitely many presilting lifts must have a pair with e≥2 and with a nonzero radical endpoint action at one of its summands.

## A nonscalar endpoint already occurs in finite type

In projective-map notation take arrows a:i→h, b:i→j, and a loop t at h with t²=0 and no further relations. Equivalently one may take right projectives in the path composition convention in which Hom(P_i,P_h) has basis a,ta. Take S=kb. In the quotient consider W given by (a,ta):P_i²→P_h and the stalk P_j. The scalar matrices at i already fill the two differential columns in the tangent to W, so W is presilting. Its chain endomorphisms are determined by λ+μt at h, whose action on the basis (a,ta) is the regular two-dimensional Jordan action at i. In particular W is indecomposable. The stalk is isolated in B and compatible with W. Upstairs Hom(T_W,P_j[1]) is two-dimensional: its two entries are multiples of b, with no boundaries since there are no maps h→j. The reverse group vanishes. Thus an E-finite algebra can attain e=2 with (h_W,h_j)=(1,0). Indeed A is a string algebra with no band. A cyclically reduced walk using either tree edge must return from the tree attached at h, forcing an immediate reversal, and a power of the loop or its inverse is forbidden by t²=0. Hence the string classification gives representation-finiteness. This example precludes forcing scalar endpoint actions from integral coverage alone. Whether quotient-minimal brick-infinitude leads to a contradiction for nonscalar actions in rank three remains open.
