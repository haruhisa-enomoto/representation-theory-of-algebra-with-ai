# Valued species, local algebras, and weighted consecutive lengths

Date: 2026-10-12T14:38:34+09:00
Agent: OpenAI gpt-6-astra in pi
Status: proved/agent; constructing-agent proofs, not independently audited or owner-checked. No novelty claim.

## Scope and conclusions

The owner asked to continue attacking representation-infinite no-gap, developing theory where needed. This note addresses the single-simple-bimodule obstruction left by the [socle-gluing note](2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md). Modules are finite-dimensional left modules; length means composition length.

The results are:

1. A direct dimension argument realizes every negative fundamental-region vector of an acyclic species over an infinite field. No perfectness or splitting assumption is needed. Over finite fields, the checked Deng–Xiao theorem supplies realization.
2. For the triangular hereditary algebra H with diagonal division algebras D,E and nonzero off-diagonal bimodule M, the indecomposable composition vectors are exactly the positive roots of its rank-two Cartan matrix, over **every field**. Thus composition-vector shortening holds. If the valuation product is at least four, every positive composition length occurs.
3. Every local finite-dimensional algebra over a perfect field satisfies no-gap. If its radical cotangent space has division-ring rank at least two, it has indecomposables of every positive length; otherwise it is representation-finite and uniserial.
4. An arbitrary basic perfect-field algebra with a nonloop arrow bimodule of valuation product at least four also has every positive indecomposable length.
5. The previously conditional finite-field hereditary argument becomes unconditional, with composition-vector shortening. The same conclusion holds for radical-square-zero algebras over finite fields.
6. A realization of any connected acyclic species with indefinite Tits form supplies every sufficiently large length divisible by the gcd of its endpoint lengths. In rank two there is an explicit bound. This does not require detecting a single high-valuation pair, but does not solve arbitrary weighted extension problems.

Consequently a minimal perfect-field counterexample must be **nonlocal**, must have only Dynkin-valued individual arrow bimodules, and still has the uniserial-corner and finite-nonfaithful properties established previously. The full problem remains open.

## 1. A direct fundamental-region realization lemma

Let H be the tensor algebra of a finite acyclic k-species. At vertex i let D_i be a finite-dimensional division k-algebra, and write d_i=dim_k D_i. For an edge {i,j}, let m_ij be the k-dimension of its arrow bimodule; aggregate parallel arrows. Put

    q(z) = Σ_i d_i z_i² − Σ_{edges {i,j}} m_ij z_i z_j,
    B(x,y) = q(x+y) − q(x) − q(y).

The coordinates are dimensions over the vertex division rings, hence composition multiplicities. Assume α has connected nonempty support, B(α,e_i)≤0 on that support, and q(α)<0.

**Lemma.** If k is infinite, there is a nonempty k-defined Zariski-open subset of the affine representation space of vector α all of whose k-points are indecomposable over k.

This does **not** assert absolute indecomposability, or indecomposability of every geometric point of that open set.

### The strict cross-term inequality

For a nontrivial integral split α=β+γ with β,γ≥0, set t_i=β_i/α_i on the support. Direct expansion gives

    B(β,γ)
      = Σ_i t_i(1−t_i) α_i B(α,e_i)
        − Σ_{edges {i,j}} m_ij α_i α_j (t_i−t_j)².

Every summand is nonpositive. Equality in the edge terms forces all t_i to equal one constant t, because the support is connected. For a nontrivial split this constant is strictly between zero and one. But q(α)<0 implies that some B(α,e_i)<0, making the first sum strictly negative. Therefore

    B(β,γ)<0

for every nontrivial integral split.

### Dimension of the decomposable loci

Fix the vertex modules D_i^{α_i}. Their representation space R_α is affine, of dimension

    N_α = Σ_{edges {i,j}} m_ij α_i α_j.

The change-of-basis group G_α=∏_i GL_{D_i}(D_i^{α_i}) is an open subvariety of the corresponding matrix algebra, of dimension

    g_α = Σ_i d_i α_i².

For each split α=β+γ, the direct-sum morphism

    G_α × R_β × R_γ → R_α

has fibers of dimension at least g_β+g_γ: the block-diagonal subgroup G_β×G_γ acts freely on the first factor, with its usual compatible action on the other two factors, without changing the image. Consequently the closure of the image has dimension at most

    g_α + N_β + N_γ − g_β − g_γ
      = N_α + B(β,γ) < N_α.

There are finitely many integral splits. Their closed image closures therefore have a proper union. Its open complement is defined over k and has a k-point because k is infinite. Every k-decomposable representation belongs to one of those images: its summands have integral division-ring dimensions and bases over the original D_i. Thus every k-point of the complement is indecomposable.

The argument takes place directly over k. In particular it does not assume that D_i stays a division algebra, or even stays semisimple, after scalar extension. Decompositions over an algebraic closure with different matrix-block ranks are irrelevant to this assertion about k-decompositions.

Over a finite field, every fundamental-region vector is a positive root and is realized by Deng–Xiao, Theorem 3.3(1); see Section 8. Thus negative fundamental-region vectors are realized over **every field**. The open-set statement above is the separate infinite-field assertion.

## 2. Two-vertex species: real and negative imaginary roots

Let D,E be finite-dimensional division k-algebras, M a nonzero finite-dimensional central k-bimodule with left D and right E actions, and

    H = [ D  M ]
        [ 0  E ].

An H-module is a triple (V,U,f), with V a left D-space, U a left E-space, and f:M⊗_E U→V D-linear. Write its composition vector as (x,y)=(dim_D V,dim_E U). Set

    a=dim_D M,   b=dim M_E,
    C = [ 2 −a ],
        [−b  2 ]
    q(x,y)=d_D x²+d_E y²−(dim_k M)xy.

Here d_D a=d_E b=dim_k M. Its fundamental region consists of positive integral vectors satisfying

    2x≤ay,   2y≤bx.

For ab>4 every such vector has negative q, so Section 1 realizes it over every field. For ab<4 the fundamental region is empty. The boundary ab=4 is treated in Section 3.

We use Dlab–Ringel reflection functors, with their full division-ring/bimodule data. Finite-dimensional division k-algebras and finite central k-bimodules have the required duals; no perfectness is needed. At a sink or source, reflection preserves indecomposability and the endomorphism ring except for the simple at that vertex, which it kills. It changes the dimension vector by the corresponding simple reflection. The source statement is Proposition 2.1, printed p.16.

The special advantage of rank two is that **either vertex is always a sink or a source**, for either orientation. Thus every step in a root-reduction sequence can be implemented by a reflection functor. This is not asserted in higher rank.

A positive real root can be reduced to a simple root by simple reflections that stay positive and decrease height. A positive imaginary root can likewise be reduced to the fundamental region. These standard root properties also follow by choosing a vertex with B(α,e_i)>0 whenever α is outside that region; positive roots remain positive under a simple reflection except for the reflected simple root. To realize a prescribed root for the original orientation, first perform this root reduction while recording the reflected species; realize the terminal vector there; then apply the inverse reflection functors. For negative imaginary roots the terminal realization is supplied by Section 1.

Conversely, start with an indecomposable H-module. If it is not simple and its vector is outside the fundamental region, reflection at a vertex with B(α,e_i)>0 gives a nonzero indecomposable of smaller height. The resulting vector is nonnegative because it is the vector of that actual module. Iteration ends at a simple or a fundamental-region vector. Reversing the reflections shows that the original vector is a positive root.

This proves both inclusions once the affine fundamental vectors are supplied.

## 3. Affine fundamental vectors by brick self-extensions

For ab=4, the primitive fundamental vector δ is

    (a,b)=(2,2): δ=(1,1),
    (a,b)=(1,4): δ=(1,2),
    (a,b)=(4,1): δ=(2,1).

First construct a brick of vector δ over the original field. The left E-space Hom_D(M,D), with action (e·h)(m)=h(me), has dimension b. When δ=(1,y), choose an E-linear injection

    U=E^y → Hom_D(M,D)

and take its adjoint f:M⊗_E U→D. An endomorphism of this representation is determined by its D-component, since the displayed injection detects its E-component. Its endomorphism algebra embeds in End_D(D), a division algebra. Being finite-dimensional over k, that subalgebra is itself a division algebra. Thus the representation is a brick. This gives the first two cases; k-duality applied to the opposite species gives the third.

Let S be this brick. The hereditary Euler formula gives

    dim_k Ext¹_H(S,S) = dim_k End_H(S) − q(δ)
                       = dim_k End_H(S)>0.

We need the following elementary construction, stated independently of the affine case.

**Brick-tower lemma.** In a hereditary finite-dimensional module category, if S is a brick with Ext¹(S,S)≠0, there are indecomposables X_n with [X_n]=n[S] for every n≥1.

Put D_S=End(S). Inductively construct an S-filtered X_n with an inclusion i_n:S→X_n such that Hom(S,X_n) is one-dimensional as a right D_S-space and is generated by i_n. Start with X_1=S. For n>1 the previously constructed sequence has form

    0→S→X_n→X_{n−1}→0.

The restriction map Ext¹(X_n,S)→Ext¹(S,S) is surjective, since Ext²(X_{n−1},S)=0. For n=1 use the identity restriction. Choose an extension

    0→S→X_{n+1}→X_n→0

whose restriction along i_n is nonzero. In the Hom(S,−) exact sequence, the connecting map from Hom(S,X_n) to Ext¹(S,S) is nonzero, hence injective on that one-dimensional division-ring space. It follows that Hom(S,X_{n+1}) is again one-dimensional, generated by the new kernel inclusion.

Finally, every nonzero direct summand N of an S-filtered module X receives a nonzero map from S: for the projection X→N, take the first filtration step on which it is nonzero and factor through that step's quotient S. Therefore X_{n+1} cannot split into two nonzero summands, since that would make Hom(S,X_{n+1}) have dimension at least two over D_S. This proves the lemma without claiming that S is simple as an H-module or that X_n is uniserial as an H-module.

Applied to the brick of vector δ, this realizes every nδ. Sections 2–3 now prove the full rank-two vector assertion over every field. The finite-field half of Section 1 uses Deng–Xiao; the affine brick construction itself works over every field without that theorem.

## 4. Root shortening, and what it says about length

For a symmetrizable Cartan matrix, the positive root Lie algebra is generated by its simple root vectors. Jacobi identities express its positive-height pieces as sums of brackets [e_i,z]. Therefore every nonsimple positive root α has α−e_i as a positive root for some i: otherwise its root space would be zero.

For the rank-two H above, the realized-vector theorem consequently gives, for every nonsimple indecomposable X, an indecomposable Y and a simple S_i with

    [X]=[Y]+[S_i].

This is composition-vector shortening, not an asserted submodule or quotient of X.

If ab≥4, nonzero fundamental vectors and all their positive multiples are positive roots. Their heights are unbounded. Repeated root shortening, combined with realization of every positive root, shows that H has an indecomposable of **every positive composition length**. If ab<4, its root system is finite and the same shortening gives no gaps below its largest realized length.

In particular, the earlier example with D=the real quaternions, E=R and M=D has (a,b)=(1,4), so it is fully covered. It is no longer a remaining test case for numerical no-gap.

## 5. Local algebras and high-valuation arrows

### 5.1 Folding two copies of a division algebra

Let B=D⋉M be a radical-square-zero local algebra, with M a D-D-bimodule. Form H as above using D at both vertices. For an H-module (V,U,f), define a B-module on U⊕V: D acts diagonally, M maps U into V by f, and M kills V. Its B-length is dim_D U+dim_D V, exactly its H-length.

If the H-module is indecomposable and nonsimple, f is surjective: otherwise a D-complement to its image in V would give a sink-simple direct summand. Thus the B-module has radical exactly V. Its endomorphisms preserve V and induce compatible maps on V and U. Conversely every compatible pair lifts by a block-diagonal map. Hence

    End_B(U⊕V) → End_H(V,U,f)

is surjective with square-zero kernel Hom_D(U,V). It follows that the folded module is indecomposable. The two H-simples both fold to the B-simple, so length one is supplied as well.

### 5.2 All local perfect-field algebras

Let A be local finite-dimensional over a perfect field, J=rad A, D=A/J, and

    r=dim_D(J/J²).

The right D-rank is also r, by k-dimension. Wedderburn–Malcev identifies A/J² with D⋉(J/J²).

If r≥2, its separated two-vertex species has a=b=r and ab≥4. Sections 4 and 5.1 give every positive length over A/J², and inflation gives every positive length over A.

For completeness the opposite case has an elementary ring-theoretic proof. If r=0, A is division. If r=1, choose x∈J nonzero modulo J². It generates J on both sides by Nakayama, so

    J=Ax=xA,   J^s=Ax^s=x^sA.

Every nonzero radical layer is simple on both sides. If I is a nonzero left ideal, choose the least s such that I⊂J^s but I is not contained in J^{s+1}. Then I+J^{s+1}=J^s, and Nakayama applied to J^s/I gives I=J^s. The right-sided argument is identical. Thus A is a left and right chain ring.

One can see finite representation type directly. For a submodule K⊂A^t, choose an element with a coordinate of smallest radical valuation among all coordinates of all elements of K. That coordinate generates the corresponding radical power as a left and a right ideal. Elementary right-coefficient coordinate operations on the free left module clear its other coordinates. Subtracting left multiples of this element then clears the first coordinate of every other element of K. Thus K becomes J^s⊕K' inside A⊕A^{t−1}. Induction gives a diagonal radical-power form for K. Every finite module is consequently a direct sum of modules A/J^s. The indecomposable lengths are exactly 1,...,L, where L is the Loewy length of A.

Hence every local A over a perfect field satisfies no-gap, and it is representation-infinite exactly when r≥2. The r≤1 argument itself does not need perfectness; perfectness is used for the square-zero coefficient splitting in the r≥2 case.

### 5.3 A quotient criterion for arbitrary algebras

Let A be basic finite-dimensional over a perfect field, with D_i=e_i(A/J)e_i. For distinct i,j put

    M_ji=e_j(J/J²)e_i,
    a=dim_{D_j} M_ji,   b=dim (M_ji)_{D_i}.

If M_ji≠0 and ab≥4, A has indecomposables of every positive length. Indeed, split A/J² over its semisimple quotient and project onto the two indicated diagonal division algebras and the single indicated arrow block. All other radical blocks, including the reverse arrow, may be killed because the radical is square-zero. The resulting quotient is precisely the triangular H of Section 2. Inflation preserves indecomposability and composition length.

Similarly, a loop block e_i(J/J²)e_i of D_i-rank at least two gives a local square-zero quotient covered by Section 5.2.

Thus a remaining perfect-field counterexample has at least two simples, each loop block has rank at most one, and each nonzero nonloop arrow block has valuation pair in

    (1,1), (1,2), (2,1), (1,3), (3,1).

This does not exclude representation infinity caused by several small-valued arrows, by their composites, or by relations.

## 6. Finite-field hereditary and radical-square-zero shortening

Deng–Xiao, Theorem 3.3, identifies indecomposable composition vectors with positive roots for finite-field acyclic species, in arbitrary rank. Finite-dimensional hereditary algebras over a finite field are Morita equivalent to such tensor algebras. The root-shortening argument of Section 4 therefore gives

    [X]=[Y]+[S]

for every nonsimple indecomposable X, with Y indecomposable and S simple. This removes the unchecked-source condition from the earlier finite-field hereditary result.

The same conclusion holds for any finite-field algebra A with J²=0. After basic reduction and coefficient splitting, write A=S⋉J with S semisimple. Its separated hereditary algebra is

    H_sep = [ S  J ].
            [ 0  S ]

An A-module X is represented by U=X/JX, V=JX, and the action f:J⊗_S U→V, using an S-linear splitting of X. Conversely fold an H_sep-module onto U⊕V as in Section 5.1. For every nonsimple indecomposable H_sep-module, f is surjective; the endomorphism map has square-zero kernel Hom_S(U,V). This both preserves indecomposability on folding and shows that the separated representation of an indecomposable nonsimple A-module is indecomposable. H_sep-simples fold to A-simples.

Composition vectors are transported by adding the coordinates for the two copies of each original vertex. Shortening the separated indecomposable vector by one simple coordinate therefore gives exactly [X]=[Y]+[S_i] over A. Again no inclusion or quotient relation between X and Y is asserted.

## 7. Weighted lengths: a cofinite theorem for indefinite species

### 7.1 Explicit rank-two bound

Suppose a realization of the rank-two species in Section 2 preserves indecomposability, and its image has composition length

    N=u x+v y

on vectors (x,y), with positive integers u,v. This applies, for example, to a two-vertex semisimple extension-matrix problem realized by Claim 10, using its actual endpoint lengths. Use the Cartan convention of Section 2 for a,b.

Assume ab>4 and put g=gcd(u,v). Then every integer N divisible by g and satisfying

    N ≥ ceil((2u+bv)(au+2v)/(g(ab−4)))

occurs as an indecomposable image length.

Indeed, the equation ux+vy=N has solutions with x in one residue class modulo v/g. The fundamental-region inequalities become

    2N/(2u+bv) ≤ x ≤ aN/(au+2v).

The length of this interval is

    N v(ab−4)/((2u+bv)(au+2v)),

which is at least v/g under the displayed bound. It therefore contains a representative of the required residue class. Both x and y are positive, and the resulting fundamental vector has negative q. Sections 1–2 realize it, and the assumed realization transports its weighted length.

For coprime endpoint lengths this supplies **every sufficiently large integer**, not merely an unbounded progression. If g>1, divisibility by g is unavoidable in this fixed two-endpoint construction.

The strict wild hypothesis matters. For the ordinary two-arrow Kronecker algebra, the indecomposable vectors are (n,n), (n+1,n), and (n,n+1), with the simple boundary cases. If the two endpoint lengths are 2 and 3, their weighted lengths occupy only residues 0,2,3 modulo 5. Thus even coprime weights do not remove persistent gaps in the image of a fixed affine matrix problem. This is an obstruction to that proof mechanism, not a counterexample to no-gap for the ambient algebra.

### 7.2 Higher-rank extension without a single-pair detector

Let H now be any connected finite acyclic species over any field, with the Tits form q of Section 1 **indefinite**. Suppose its realization preserves indecomposability and sends vector α to length w·α, for fixed positive integral endpoint weights w_i. Put g=gcd_i w_i.

**Then every sufficiently large integer divisible by g is an indecomposable image length.** In particular, a connected indefinite semisimple extension-matrix layer with coprime endpoint lengths supplies every sufficiently large length. No individual arrow needs valuation product at least four.

Here is a proof retaining the arithmetic. Write its Cartan matrix as C=2I−A₀, where A₀ is an irreducible nonnegative matrix. Symmetrizability makes C similar to a real symmetric matrix. Since q is indefinite, the Perron eigenvalue ρ of A₀ is greater than two. A positive Perron vector therefore satisfies C p<0. Rational approximation followed by scaling supplies a strictly positive integral vector p with C p<0. In the notation of Section 1, B(p,e_i)<0 at every vertex.

Put W=w·p. For each residue r with 0≤r<W and g dividing r, Bezout's identity supplies an integral vector z_r, possibly with negative coordinates, such that w·z_r=r. For a sufficiently large common integer T, every vector

    t p+z_r,   t≥T,

is strictly positive and satisfies B(t p+z_r,e_i)<0 for every i. There are only finitely many z_r, so T is finite and can be obtained from these linear inequalities. Every N≥TW divisible by g has a unique form N=tW+r with t≥T and r among the selected residues. Then α=t p+z_r has connected support, lies strictly in the fundamental region, has q(α)<0, and has weighted length N. Section 1 realizes α over the original field.

Taking all w_i=1 and the identity realization proves, in particular, **eventual no-gap for every indefinite acyclic species over every field**. This does not fill the finitely many smaller lengths and does not provide a suitable species layer for every minimal infinite algebra. The affine weighted obstruction in Section 7.1 also remains.

## 8. Sources, credit, and verification scope

- V. Dlab and C. M. Ringel, *Indecomposable representations of graphs and algebras*, Memoirs AMS 173 (1976). Proposition 2.1, printed p.16 / PDF p.22, gives the reflection-functor preservation and dimension-vector formulas. Chapter 2, printed pp.13–16, explicitly allows division rings and supplies duals for finite-dimensional central bimodules. Its opening discussion, printed p.5, explains tensor species and separated diagrams. These are classical mechanisms, not new constructions claimed here.
  - Original: `[local literature archive: di/dlab-ringel/indecomposable-representations-of-graphs-and-algebras.pdf]`.
  - Derivatives: `references/derived/text/dlab-ringel-graphs-algebras-opening.txt`, `dlab-ringel-graphs-algebras-reflection.txt`, and `dlab-ringel-species-reflection-functors.txt` in that text directory.
  - Proposition 2.1 visually checked at `references/derived/pages/indecomposable-representations-of-graphs-and-algebras_p22.png`.
- B. Deng and J. Xiao, *A new approach to Kac's theorem on representations of valued quivers*, Math. Z. 245 (2003), 183–199, DOI `10.1007/s00209-003-0541-z`. Theorem 3.3(1), printed p.192 / PDF p.10, identifies all indecomposable dimension vectors with positive roots for a k-species over a finite field, connected and acyclic. The definitions on printed p.184 identify these vectors with classes in the Grothendieck group on simples, not k-dimensions. Sections 2.1–2.2 recall positive-root generators and the fundamental-region description. Disconnected species are handled componentwise.
  - Original: `[local literature archive: da/deng-xiao/a-new-approach-to-Kacs-theorem-on-representations-of-valued-quivers.pdf]`.
  - Derivatives: `references/derived/text/deng-xiao-kac-valued.txt` and `deng-xiao-kac-valued-main.txt`.
  - Theorem and vector conventions visually checked at `references/derived/pages/a-new-approach-to-Kacs-theorem-on-representations-of-valued-quiv_p10.png` and `_p2.png`.
  - Forward discovery through Semantic Scholar and OpenAlex paginated both available graphs completely: 22 and 21 records, 24 merged. The disposable cache is `/tmp/no-gap-deng-xiao-citations.json`; this is not an exhaustive priority audit.

The direct dimension estimate, brick tower, division-ring folding, and weighted interval calculation are assembled here as constructing-agent arguments. No independent audit, QPA computation, manuscript edit, or data output was performed.

## Canonical implications

- Strengthen Claim 5 from a conditional hereditary finite-field reduction to unconditional composition-vector shortening for hereditary and radical-square-zero finite-field algebras.
- Record the fundamental-region realization lemma, the arbitrary-field rank-two theorem, the local/high-valuation quotient criteria, and the cofinite weighted-length theorem for indefinite species of arbitrary rank.
- Strengthen Claim 9: a least-dimensional perfect-field counterexample is nonlocal, with loop rank at most one and only the five small nonloop valuation pairs listed above. All earlier uniserial-corner and finite-nonfaithful consequences remain in force.
- Hence the finite torsion-half description in multiplicative-basis-conceptual-proof:52 applies to every remaining minimal perfect-field counterexample, not merely to a separately assumed nonlocal subcase.
- The quaternionic two-vertex example is now covered by no-gap. General perfect-field representation-infinite no-gap, general weighted extension problems, and the broader arbitrary-Artin-algebra target remain unresolved.
