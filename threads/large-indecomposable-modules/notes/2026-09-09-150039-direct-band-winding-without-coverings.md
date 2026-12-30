# Direct band constructions without auxiliary coverings

Date: 2026-09-09T15:00:39+09:00
Agent: GPT-6
Status: proved/agent; authoring-agent proof check only

Correction and strengthening, 2026-09-09:
[the primitive-band note](2026-09-09-151923-primitive-band-proof-by-zero-columns.md)
proves that every path component below has at most r-1 vertices. The later
sentence saying that such a component may have r vertices is therefore
incorrect. The theorem and its proof remain valid, but the missing-arrow
case is unnecessary; nonzero vertex spaces suffice in place of nonzero arrow
maps. The later note gives the simpler primitive-band proof.

The direct winding of a marked cycle realizes every infinite dimension
in the monomial-band case, with endomorphism radical exponent at most
the largest number of cycle vertices over one original vertex. The proof
uses finite block matrices and a graph of matching arrow labels. It does
not construct auxiliary covers or invoke a covering push-down theorem.
The current manuscript is unchanged.

## Statement and conventions

Let k be any field. Let D be a finite quiver whose underlying unoriented multigraph is a cycle
on r >= 2 vertices (two parallel edges are allowed). Let p:D -> Q be a
quiver morphism to a finite quiver Q, injective separately on incoming and outgoing arrows at
each vertex. For a representation X of D define M=p_*X by summing vertex
spaces over p-fibres and putting the maps X(e) in the corresponding blocks
of each Q-arrow matrix. Each arrow matrix is a partial permutation of
blocks. Assume every X(e) is nonzero, End_D(X)=k, and no nonidentity
quiver automorphism sigma of D over Q has X isomorphic to sigma^*X, where
(sigma^*X)(i)=X(sigma(i)). Put m=max_q |p^{-1}(q)|.

Theorem: End_Q(M)=k id direct-sum N, N is a two-sided ideal,
N^m=0, hence N is the Jacobson radical and M is indecomposable.
The assertion allows arbitrary-dimensional vertex spaces.

## 1. Pair graph

Let H have vertices (j,i) with p(j)=p(i), and arrows (d,e) whenever d,e
are arrows of D with p(d)=p(e); its sources and targets are paired.
Both coordinate projections H -> D are locally injective on edge germs,
so every vertex has degree at most two. Components are paths, isolated
vertices, or cycles. Both coordinate projections of each component are
injective on vertices: a nonbacktracking walk projects to nonbacktracking
walks in D, each moving consistently around its cycle. After r steps
both projected positions return to their initial positions. Thus a path
component has at most r-1 edges, and a cycle component has exactly r
edges; before r steps neither projection repeats a vertex. For a cycle
component both projections are isomorphisms of quivers onto D.

The diagonal pairs (i,i) form one whole connected component Delta.
Local injectivity of p precludes any other arrow incident to them.

## 2. Decompose endomorphisms

Write f=(f_{j,i}) in the finite block decomposition of M, with f_{j,i}:
X(i)->X(j). For a Q-arrow c and a slot (j,i) in the equation f M(c)=M(c) f,
the left-hand side is f_{j,t(e)} X(e) if an arrow e of label c starts at i,
and zero otherwise. The right-hand side is X(d) f_{s(d),i} if an arrow d
of label c ends at j, and zero otherwise. Each sum has at most one term.
If both terms exist, their two f-block positions are endpoints of the
H-arrow (d,e). If only one exists it is a boundary condition on one block.
Consequently retaining only the blocks in any component C of H preserves
the endomorphism equations. Write E_C for these endomorphisms; then
E=End_Q(M)=direct-sum_C E_C. Since each projection of C is vertex-injective,
each f in E_C has at most one potentially nonzero block in each row and
each column. E_Delta consists of End_D(X), hence E_Delta=k id.

In particular the diagonal part of ANY endomorphism is lambda id.

## 3. No product of off-diagonal components has nonzero diagonal

Suppose f_l ... f_1, with each f_a in E_{C_a}, C_a != Delta, has a
nonzero diagonal block. Its diagonal part is lambda id with lambda != 0.
Products of partial permutation block matrices remain partial permutation
block matrices. Therefore the whole product equals lambda id: its nonzero
diagonal blocks already occupy every row and every column.

Since all X(i) are nonzero, every factor must have one nonzero block in
every column and row. Indeed, every one of the r index paths through the
product must be defined; injectivity of the partial index maps forces
every intermediate stage to cover all r positions. Thus C_1 has r vertices,
and its pairs define a permutation sigma of D_0. Also f_1 is injective,
since it has a left inverse lambda^{-1} f_l ... f_2, so each block
(f_1)_{sigma(i),i} is injective.

If the source-coordinate projection C_1 -> D omits an arrow e:i->j,
put c=p(e). There cannot be a D-arrow d:sigma(i)->sigma(j) of label c,
since (d,e) would be an arrow of H between vertices of C_1 and so belong
to C_1. At block (sigma(j),i), the endomorphism equation for c gives
(f_1)_{sigma(j),j} X(e)=0. The block on the left is injective, contrary to
X(e)!=0. Hence C_1 projects onto all arrows of D and is a cycle component.
Its vertex permutation sigma is a quiver automorphism with p sigma=p.
Since C_1 != Delta, sigma != id.

The blocks of f_1 now give a D-morphism u:X -> sigma^*X. Let
h=lambda^{-1} f_l ... f_2, so h f_1=id. The blocks h_{i,sigma(i)} give a
D-morphism v:sigma^*X -> X: this follows either from the same arrow
equations or by extracting the inverse cycle component in H. On diagonal
blocks of h f_1=id we get v_i u_i=id_{X(i)}, so vu=id_X. Both X and
sigma^*X are bricks. The nonzero idempotent uv of End_D(sigma^*X)=k is
therefore the identity, proving u is an isomorphism. This contradicts the
assumption on sigma. The supposed product cannot exist.

## 4. The ideal and its exponent

Let N=direct-sum_{C!=Delta} E_C. Section 3 applied to products of two
component endomorphisms shows N N is contained in N; since E=k id+N,
N is a two-sided ideal and E/N=k.

Take a product of m component endomorphisms from N. If it has a nonzero
block, its unique index path runs through m+1 positions of D, all lying
in the same p-fibre (endomorphism blocks preserve the Q-vertex). Some
position repeats. The corresponding consecutive subproduct then has a
nonzero diagonal block: its block composite is nonzero because the full
composite is nonzero, and its index path is unique. This contradicts
Section 3. Every such product vanishes. Expanding the finite component
decompositions gives N^m=0. Thus N=J(E), E is local, and M is indecomposable.

## 5. Band application

Let B=kQ/I be finite-dimensional monomial and w a nonempty cyclically
reduced closed walk all of whose powers avoid I on directed segments.
The cycle quiver D associated to w has mixed orientation, r>=2 vertices,
and a winding p:D->Q. Choose a source u. For any infinite cardinal kappa,
take a large Kronecker brick (V,W;a,b) over k with dimensions kappa at both
vertices. Put V at u, W elsewhere, a,b on the two outgoing arrows from u,
and identity maps on every other edge. This is a brick because deleting
u leaves a connected path of identity maps. The two maps a,b can be
chosen injective by Goebel--Simson, and they cannot be isomorphisms by the
brick condition, so all cycle maps are nonzero.

For the last assertion, if a were invertible, identify V with W by a and
write c=a^{-1}b. The endomorphism algebra of (V,V;1,c) is the centralizer
of c in End_k(V). If c is nonscalar this centralizer contains two linearly
independent elements 1 and c; if c is scalar it is all of End_k(V).
Neither possibility gives k when dim_k V is infinite. The same argument
applies to b.

If sigma is a label-preserving automorphism and X ~= sigma^*X, it preserves
the pair of nonisomorphism edges, hence fixes their common source u. A
label-preserving automorphism of a connected winding fixing one vertex is
the identity, by local injectivity and propagation along edges. Thus the
theorem applies. No primitivity assumption on w is required.

The direct arrow matrices define a B-module: each nonzero block of a path
action follows a unique directed path in D; every such path projects to a
directed segment of a power of w, so no path in I has a nonzero block.
The total dimension is r*kappa=kappa. If m=max_q |p^{-1}(q)|, the result is
End_B(M)/J ~= k and J^m=0, uniformly in kappa. This removes all auxiliary
quiver covers and the covering push-down theorem from the band case.

## Verification and limits

- Quiver loops downstairs cause no change: partial arrow matrices and the
  block equations still have one term per relevant source/target slot.
- Two-edge cycles are included as unoriented multigraphs; germ-injectivity,
  nonbacktracking and the return after r steps still apply.
- A path component may have r vertices. It is NOT discarded by counting:
  the missing-source-arrow equation and injectivity of f_1 exclude it.
- No finite-dimensional Fitting lemma is used. Injectivity follows from a
  split map, and its promotion to an isomorphism takes place between bricks.
- The stronger exponent m uses that all index steps stay in one p-fibre.
- The finite number of blocks, not dimensions of block spaces, justifies
  every matrix expansion and component decomposition.
- The label-automorphism condition is necessary in general: a repeated
  all-identity cycle can have nontrivial rotation endomorphisms.
- The statement is an agent proof, with no novelty or independent-review
  certification, and it does not remove the universal covering from the
  tame concealed case of the main theorem.


## Sources and relation to the existing proof

The general winding theorem in Sections 1--4 is proved here directly and
has no literature dependency. The band application uses Ruediger Goebel
and Daniel Simson, "Rigid families and endomorphism algebras of Kronecker
modules," Israel Journal of Mathematics 110 (1999), 293--315,
[DOI 10.1007/BF02808185](https://doi.org/10.1007/BF02808185), Corollary 1.3,
p. 296, applied to the k-algebra k. This gives every infinite vertex
dimension, injective arrows, and endomorphism algebra k over any field.
The existing source-image check is recorded as GS99 in [SOURCES](../SOURCES.md);
the passage was reread in the existing derivative
`references/derived/text/goebel-simson-rigid-kronecker-1999.txt`, lines 137--143.
No new extraction, source acquisition, or publication-novelty claim is made.

The [original proof](2026-09-06-095743-large-indecomposables-by-coverings.md)
remains a proof of the full algebraically closed theorem. Its Section 4
can be replaced by the band application above. The new bound is
m = max_q |p^{-1}(q)| for the original band cycle, instead of a bound using
a cycle in a finite regular cover. Sections 2 and 5 of the original proof
still supply the covering argument for the tame concealed case.

The argument was checked by the authoring agent for component decomposition,
path components containing all r vertices, split maps between infinite bricks,
repeated words, parallel edges, loops downstairs, and the bound within a single
vertex fibre. No independent agent review, owner check, or computation is
claimed. No data/ files were produced.

## Canonical implications

- Claim 1 remains proved/agent with exactly the same statement. The band case
  now has a direct replacement proof with a sharper explicit radical bound.
- The general winding theorem is separately reusable over any field and for
  arbitrary-dimensional cycle bricks; it is catalogued as Claim 2.
- The arbitrary-field conjecture for general algebras remains open here.
- The finite-cover machinery can be removed from the manuscript's band case
  if the owner later authorizes integration. This note does not revise the paper.
