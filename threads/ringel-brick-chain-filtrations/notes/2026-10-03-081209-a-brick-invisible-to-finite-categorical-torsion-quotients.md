# A brick invisible to every finite categorical torsion quotient

Date: 2026-10-03T08:12:09+09:00
Agent: Codex, Windows/WSL constructing agent
Status: proved/agent. Symbolic proof over arbitrary fields; no independent audit, owner check, formal verification, or novelty certification.

## Result and scope

The separate-detection question proposed in the [preceding note](2026-10-03-075438-finite-forcing-neighborhood-priority-check.md) has a negative answer. The three-arrow Kronecker algebra has a single explicit brick whose labelled cover is contracted by EVERY finite complete quotient isomorphic to the torsion lattice of a finite-dimensional algebra. Both constituents of a nonsplit extension producing this brick are separately detectable by five-element torsion lattices.

Precisely, let k be any field, Q the quiver with three arrows x,y,z:a->b, and A=kQ. Modules are finite-dimensional right modules, represented with arrows acting from a to b and column vectors. Set

    R = (k,k; x=1, y=0, z=0),
    S = (k,k; x=0, y=1, z=0),
    E = (k^2,k^2; X=diag(1,0), Y=diag(0,1), Z=[[0,1],[0,0]]).

For a module V, write T(V) and F(V) for the smallest torsion and torsion-free classes containing V. Put J=T(E) and J_*=T(E) intersect left-perp(E), where left-perp(E) means Hom(-,E)=0.

**Theorem.** E is a brick, J_* is the unique lower cover of J, and every surjective complete lattice homomorphism

    q : tors A -> tors B

with B a finite-dimensional unital algebra over ANY field and tors B a FINITE set satisfies q(J_*)=q(J). Equivalently, the same holds for a finite target lattice isomorphic to such a tors B. No relationship between the fields of A and B is required.

Completeness includes empty joins and meets. Surjectivity and finiteness of the whole tors B are part of the assertion; this is not a statement about arbitrary maps into an infinite torsion lattice, nor about arbitrary finite sublattices of one. The proof does not assume the source A is tau-tilting finite.

This supplies a boundary for the main positive result, finite adaptive completion (Claim 26): its finite complete evaluation quotients can detect E, while finite quotients that are themselves whole module-category torsion lattices cannot. It does not alter the open canonical exact-module-realization problem.

## 1. Primary inputs and exact use

1. Reading--Speyer--Thomas, [arXiv:1907.08050v2](https://arxiv.org/abs/1907.08050v2), Section 6, definition of direct forcing immediately before Theorem 6.3, and Theorem 6.3 (source label 'thm lattice quotients'). The brick relations are: U >> V means V is filtered by quotients of U; the other relation means U is filtered by submodules of V. The two direct-forcing tests used below are:
   - U is in F(V), and the only brick in T(U) intersect F(V) is U;
   - U is in T(V), and the only brick in T(V) intersect F(U) is U.
   Either implies U directly forces V. A retained set C is closed under this implication backwards: V in C forces U in C. Quotients by cover-determined complete congruences are exactly restrictions to such retained brick sets, ordered by inclusion of their torsion components.
2. Barkley, [Infinite root systems in algebra and geometry](https://gtbarkley.org/papers/Thesis.pdf), Proposition 4.4.4, printed p.75 (PDF p.85): the brick factorization system of a finite-length abelian category has images and coimages. This verifies the image-condition hypothesis of RST Theorem 6.3. Its Example 2.4.23, Proposition 2.4.27 and the proof of Lemma 4.4.5 (pp.75--76) spell out the relations and direct-forcing tests above. Lemma 4.4.5 also says direct forcing U -> V requires U to be an actual submodule or quotient of V.
3. Demonet--Iyama--Reading--Reiten--Thomas, [arXiv:1711.01785v4](https://arxiv.org/abs/1711.01785v4), Proposition 2.6 (source label 'arrdeteq'): a complete congruence is arrow-determined exactly when its quotient is weakly atomic. Every finite quotient is weakly atomic. The corrected v4 proof was consulted. Theorems 3.3--3.4 ('difftors2', 'dtcd') supply brick labels and the formula J_*=T(E) intersect left-perp(E).
4. DIRRT, same version, Corollary 4.6 ('Hasse-regular') and Theorem 4.7 ('tors is complete lattice'): if tors B is finite, then B is tau-tilting finite, tors B=ftors B, and its Hasse graph is regular. Their convention is left modules; applying the statements to B^op gives the right-module convention here. No algebraic-closure assumption is needed.

Local primary sources checked:
- references/items/arxiv/1907.08050v2/source/arxiv-source.tex, lines 2382--2390 (forcing), 2455--2474 (image condition and quotient theorem), 2686--2703 (forcing interpretation), and 3190--3252 (brick relations and factorization system).
- references/items/arxiv/1711.01785v4/source/arxiv-source.tex, lines 925--980 (Proposition 2.6 and corrected proof), 1433--1460 (brick labels and lower cover), and 1726--1744 (regularity and finiteness).
- references/inbox/barkley-infinite-root-systems-thesis.pdf, pp.75--76; the prepared derivative references/derived/text/barkley-infinite-root-systems-thesis-full.txt around lines 2890--2920 was used to locate the exact statements.

In particular, the tau-tilting-finite-only forcing/filtration criterion is NOT used on A. Nor is Hasse regularity asserted for a general finite lattice quotient.

## 2. The extension and its forcing

The first-coordinate subspaces of E form R, and the quotient is S, giving

    0 -> R -> E -> S -> 0.

For an endomorphism of E, let P,Q be its matrices at a,b. The equations QX=XP and QY=YP imply Q=P because X+Y=I. Commuting with X makes P diagonal, and commuting with Z makes its two diagonal entries equal. Thus End_A(E)=k. This works in every characteristic. R and S are also bricks, and the scalar morphism equations give Hom(R,S)=Hom(S,R)=0. The extension is nonsplit since R+S has nontrivial idempotents while E is a brick.

Define the additive weight d(V)=dim(V_a)-dim(V_b). Since X+Y=I, any submodule U of E has U_a contained in U_b under the fixed coordinate identification. Therefore d(U)<=0. Every quotient V of E has d(V)>=0.

The only nonzero quotients of R, up to isomorphism, are R and Sa=(k,0), with weights 0 and 1. The only nonzero submodules of S are S and Sb=(0,k), with weights 0 and -1.

Suppose D is a brick in T(R) intersect F(E). The quotient filtration for T(R) gives d(D)>=0; the submodule filtration for F(E) gives d(D)<=0. Equality implies that a filtration of D by quotients of R has no Sa factors. Hence D is filtered by R alone. A brick filtered by a single brick R must equal R: if there are at least two factors, compose the last-factor surjection D->R with the first-factor injection R->D. This is a nonzero noninvertible endomorphism. Since R is a submodule of E, we have proved

    bricks(T(R) intersect F(E)) = {R}.

The first direct-forcing test gives R directly forces E.

Dually, if D is a brick in T(E) intersect F(S), its two filtrations give d(D)>=0 and d(D)<=0. A filtration by submodules of S consequently has no Sb factors. The same endomorphism argument gives D=S. Since S is a quotient of E,

    bricks(T(E) intersect F(S)) = {S}.

The second test gives S directly forces E. These are two distinct forcing assertions, not an inference that arbitrary extension constituents force the middle term.

Finally Sa directly forces R by the second test: Sa is a quotient of R and F(Sa)=add(Sa). Similarly Sb directly forces R by the first test, using Sb contained in R and T(Sb)=add(Sb). The equalities with add hold because this quiver has no loops and the corresponding simple has no self-extension.

Consequently, in any finite complete quotient, retaining E requires retaining all four bricks R,S,Sa,Sb. Indeed its kernel is cover-determined by primary input 3, and primary inputs 1--2 identify its retained labels with a forcing-closed restriction.

## 3. Atom preservation and the obstruction

Let q:tors A->L be a surjective complete lattice map with finite L, and suppose it retains E. Write

    a=T(Sa), b=T(Sb), r=T(R), s=T(S).

The preceding section makes q(a),q(b) nonzero. The following elementary argument checks exactly what quotient maps preserve. If a is an atom and q(a)!=0, then for any 0<z<=q(a), take a preimage t of z. We have q(t meet a)=z, and t meet a is either 0 or a. Thus z=q(a): its image is an atom. Also q(a) and q(b) cannot coincide nontrivially, since a meet b=0.

These are ALL atoms of L. Every nonzero torsion class of mod A contains a simple quotient, hence contains a or b. For any nonzero element of L, a preimage is a nonzero torsion class, so its image lies above one of these two nonzero atoms. This uses retention of BOTH simple atoms; it would not follow just from counting source atoms without that hypothesis.

The elements q(r) and q(s) are incomparable. In the retained-brick restriction description, r contains R but not S, and s contains S but not R. For example Hom(R,S)=0 implies T(R) is contained in left-perp(S), a torsion class, and therefore S is not in T(R); the other direction is the same. Since R and S are retained, their images remain incomparable. Both images are above q(a)>0 because Sa is a quotient of both R and S.

Now assume L is isomorphic to tors B, where B is finite-dimensional over a field and tors B is finite. It is Hasse-regular by primary input 4. Its bottom has exactly two upper covers, so every vertex has undirected Hasse degree two. A finite bounded lattice has a connected Hasse graph; a connected finite simple graph of degree two is a cycle. Every vertex other than bottom and top has both a lower and an upper cover, hence exactly one of each. The lattice therefore consists of two chains meeting only at bottom and top. Two incomparable elements in such a lattice have no common nonzero lower bound. This contradicts q(r),q(s)>=q(a)>0.

We have proved that E cannot be retained. The lower cover formula in primary input 3 then gives q(J_*)=q(J), as claimed. This also proves failure to separate torsion classes by this restricted family of quotients, not merely failure of cofinality.

For completeness, the lower cover formula has a short direct justification. The standard brick lemma says that every nonzero map from an object of T(E) to E is surjective (RST's source label 'AsaiLemma'). A proper torsion class contained in T(E) can therefore have no such map, so lies in T(E) intersect left-perp(E). The latter is a proper torsion class, which proves it is the unique lower cover.

## 4. Separate detectability is lost under this brick extension

For C_R={Sa,Sb,R}, every brick directly forcing a member of C_R again belongs to C_R: by Barkley's Lemma 4.4.5 it is a submodule or quotient of that member, and these have just been listed. Thus C_R is a retained forcing-closed set, and RST restriction gives a finite complete quotient. Its torsion components are

    empty, {Sa}, {Sa,R}, {Sb}, C_R.

This is the five-element pentagon, isomorphic to tors(k(1->2)). It retains R. The same argument applies to C_S={Sa,Sb,S}. Thus R and S are individually detectable by finite categorical torsion quotients, whereas their nonsplit brick extension E is not.

This is a concrete failure of closure under nonsplit brick extensions, not an artificial reformulation of the definition of detection. The mechanism is that one extension forces two incompatible rank-two branches to survive simultaneously.

## 5. Check of the preceding two-arrow refinement obstruction

For the two-arrow Kronecker algebra, let q0:tors A2->Q0 be the [already proved seven-element evaluation](2026-10-03-021958-finite-observations-need-not-be-torsion-lattices.md) on Sa+Sb+R0+Rinf, with the distinct rational bricks R0=(1,0), Rinf=(0,1). These exist over every field. Suppose p:tors A2->L is a finite surjective complete quotient refining q0. Precisely, ker(p) is contained in ker(q0), so q0=h p for a well-defined surjective complete lattice map h:L->Q0. Conversely such a factorization implies the kernel containment.

Because q0 retains both simple atoms, p does too. The atom argument of Section 3 gives exactly two atoms of L. The two incomparable q0-images of T(R0),T(Rinf) force the corresponding p-images to be incomparable, while both lie above p(T(Sa))>0. IF L is tors B for a finite-dimensional B, its finiteness permits the same degree-two regularity contradiction. There is no requirement that Q0 itself be tors B and no assertion that an arbitrary finite L is regular.

Thus the earlier refinement obstruction survives the explicit check of map direction, completeness, atom preservation and the B hypothesis. This is a constructing-agent check, not an independent audit.

## 6. Evidence, alternatives and next step

- The decisive new statement is the all-fields symbolic counterexample, proved/agent. No finite computation, random search, QPA run or data artifact was used.
- The two-arrow example alone could rule out simultaneous refinement, but not individual detection. The three-arrow extension resolves that precise gap.
- Using the tau-tilting-finite-only forcing criterion on the source, or assuming arbitrary finite quotients regular, would be invalid routes. The proof instead uses general complete-congruence restriction, an elementary weight argument, and regularity only for the finite categorical target.
- There is no newly checked independent evidence for this result. The previously reported bounded independent checks of the completion core and eight-element exact-module obstruction remain attached only to those results.
- Known ingredients are explicitly attributed above. No bounded priority search specifically for this categorical-detection counterexample has yet been completed, so novelty is unverified.
- At this coherent checkpoint, the useful next step is a focused independent check of the forcing implication and target obstruction if the owner requests it, followed by a targeted priority comparison. A classification of detectable bricks is not undertaken. Finite adaptive completion remains the main positive result.

## Canonical implications

Add Claim 32 for failure of single-brick categorical detection and failure of closure under this nonsplit brick extension. Update the existing overview to mark its proposed three-arrow test resolved negatively, linking this proof and preserving the evidence boundaries. Leave Claims 26--31, the main completion narrative, manuscripts, unrelated threads and historical notes unchanged in mathematical content.
