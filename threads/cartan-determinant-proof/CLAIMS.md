# Durable claims: cartan-determinant-proof

### 1. Representation-finite Artin algebras have Cartan determinant one

Status: proved/literature

Statement: Let A be an algebra finite over a commutative Artin ring and of
finite representation type. If gldim A is finite, then det C(A)=1, where
C(A) has entries [P_j:S_i] for simple left modules S_i and their
indecomposable projective covers P_i. No field, splitness, perfectness,
or characteristic assumption is required.

Evidence:

- Chen–Guo, *The Cartan determinant conjecture for representation-finite
  Artin algebras*, arXiv:2610.14638v2, main.tex lines 72–77 and 169–423.
- [Whole-paper proof and source audit](notes/2026-10-23-000258-chen-guo-v2-artin-cartan-audit.md)

Dependencies: none.

### 2. Full characteristic-zero CDC reduces to rational algebras

Status: proved/agent; not independently audited or owner-checked

Statement: Every finite-dimensional algebra of finite global dimension over
a characteristic-zero field has a specialization over a number field with
the same number of simple modules, exact global dimension, and Cartan
determinant. No splitness assumption is needed. After basicizing the input,
the specialized Cartan matrix is rationally diagonally conjugate to the
original one; division-algebra indices need not be preserved. Consequently
CDC for all finite-dimensional Q-algebras is equivalent to CDC for all
finite-dimensional algebras over all characteristic-zero fields. CDC over C
is equivalent to its split-algebra restriction over all characteristic-zero
fields; the converse implication from that split scope to full Q scope is
not established here.

Evidence:

- [Field specialization and Frobenius signs](notes/2026-10-24-022210-field-specialization-and-frobenius-signs.md), Sections 4–5.

Dependencies: none.

### 3. Finite-field Cartan signs stabilize after quadratic extension

Status: proved/agent; not independently audited or owner-checked

Statement: Let A be a finite-dimensional F_q-algebra of finite global
dimension, without a splitness assumption. For every m>=1, the Cartan
determinant of A tensor F_(q^m) equals det C(A) when m is odd and equals
det C(A tensor overline F_q) when m is even. In particular, full CDC over
F_(p^a) and full CDC over F_(p^b) are equivalent whenever v_2(a)=v_2(b).
Full CDC over any one finite field of characteristic p implies CDC for
every split finite-dimensional algebra over every characteristic-p field.
The real minus-one Frobenius eigenspace carries the possible discrepancy
between the original and geometric signs; its positivity remains open.

Evidence:

- [Field specialization and Frobenius signs](notes/2026-10-24-022210-field-specialization-and-frobenius-signs.md), Sections 1–3.

Dependencies: cartan-determinant-counterexample:2.

### 4. A negative sign forces exponential Betti growth over two algebras

Status: proved/agent, no independent audit or owner check. The special
case of finite global dimension of the ordinary Yoneda algebra is
proved/literature.

Statement: Let A be split basic of finite global dimension, S its vertex
algebra, J its radical and H the ordinary Yoneda algebra of S. Let V be
the dual of J in the same corners and D=T_S(V)/(m* V) for radical
multiplication m. Then D contains H and is free over it on both sides.
There is a graded left D-module of projective dimension at most one
restricting to the regular H-module. If det C=−1, the Hilbert matrix H(t)
is singular at some −r with 0<r<1. For every such r and for both U=H,D,
the finite numbers aₙ=dim Torₙᵁ(S,S) satisfy limsup aₙ^(1/n)≥1/r.

Evidence:

- [Free normal forms, the projective presentation and Betti growth](notes/2026-12-12-215417-free-subalgebras-of-the-cobar-construction-and-growth.md)
- Paquette--Ingalls, *Homological behavior of idempotent subalgebras and Ext
  algebras*, Proposition and the specialization `e=1` at
  `references/items/arxiv/1703.08725v2/source/arxiv-source.tex`, lines
  411--425. The right-module statement is applied to `A^op` under this
  thread's left-module convention.
- [`2026-07-23-224058-yoneda-cyclic-and-interpolation-boundaries.md`](notes/2026-07-23-224058-yoneda-cyclic-and-interpolation-boundaries.md)

Dependencies: none.

### 5. Minimal A-infinity duality preserves the Cartan sign, while formality forces sign one over C

Status: proved/agent

Statement: Let A be split basic of finite global dimension over ℂ, and S=A/rad A. If the minimal strictly unital S-augmented A∞ algebra Ext*_A(S,S) is formal over S, then det C(A)=1. In general its Euler matrix is the inverse or inverse transpose of C(A), according to module convention.

Evidence:

- [`2026-07-23-231144-ainfinity-orientation-boundary.md`](notes/2026-07-23-231144-ainfinity-orientation-boundary.md)
- Segal reconstruction:
  `references/items/arxiv/math-0702539v3/source/arxiv-source.tex`, lines
  963--981 and 1051--1055.
- Graded relation interpretation:
  `references/items/arxiv/math-0606144v1/source/arxiv-source.tex`, lines
  152--177.
- Wilson's positive-grading determinant theorem:
  `references/derived/text/wilson-cartan-graded-modules.txt`, lines
  194--200 and 545--569.

Dependencies: none.

### 6. Recursive guards characterize aperiodicity

Status: proved/agent

Statement: Let

```text
M = N^X / <u_r=v_r>
```

be a finitely presented commutative monoid with `X` finite and both sides of
every defining relation nonzero. On an active generator face, a guard is a
nonzero nonnegative integral weight preserved by every internal defining
relation; recurse on its zero face. Then `M` is aperiodic if and only if this
recursion reaches the empty face. Every guard choice is safe, so no
backtracking is needed. The criterion applies to the abelianized associated Saorín monoid of a completely reduced admissible quiver presentation.

Evidence:

- [`2026-07-23-223546-recursive-guards-characterize-aperiodicity.md`](notes/2026-07-23-223546-recursive-guards-characterize-aperiodicity.md)
- Saorin, Theorem 1.8, associated-monoid Proposition 2.1, and the obstruction
  in Proposition 2.6:
  `references/derived/text/saorin-monoid-gradings-cartan.txt`, lines
  235--256, 268--299, and 386--411.

Dependencies: none.

### 7. Ext-interpolation nonvanishing fails at global dimension three

Status: proved/agent

Statement: Over every field and for every integer m>=1, there is a
split basic connected algebra A_m of dimension 13+6m with five simple
left modules of projective dimensions (3,1,2,1,1). Its global dimension
is three and its Cartan determinant is one. If B_d(i,j) is the
multiplicity of the projective cover P_i in degree d of the minimal
resolution of the simple S_j, then

```text
P_(A_m)(t)=sum_d (-t)^d B_d,
det P_(A_m)(t)=1-m t^3(1-t)^2.
```

Evaluated over the reals, this determinant has exactly two simple zeros
in (0,1), and is negative between them, for every m>=29; it is strictly
positive on [0,1] for m<=28.

Evidence:

- [Presentation, exact minimal resolutions and both determinant formulas](notes/2026-09-10-130838-ext-interpolation-vanishes-at-global-dimension-three.md)

Dependencies: none.

### 8. Paired simple-minded and silting mutation preserves the Cartan sign

Status: proved/agent

Statement: Let `M=(M_1,...,M_n)` be an ordered basic silting object and
`X=(X_1,...,X_n)` its ordered Hom-dual simple-minded collection, with both
giving bases of the same finite-rank Grothendieck group.  Write

```text
M=X C.
```

For every irreducible paired mutation with the corresponding order on the mutated pair (M′,X′) and M′=X′C′, there is an integral basis-change
matrix `U` such that

```text
M'=M U,       X'=X U^(-T),       det U=-1,
C'=U^T C U,                    det C'=det C.
```

Evidence:

- Mutation proof, determinant-line formulation, source locators, stress
  tests, and exact verifier:
  [`2026-07-24-052834-simple-minded-silting-orientation-boundary.md`](notes/2026-07-24-052834-simple-minded-silting-orientation-boundary.md)

Dependencies: none.

### 9. Split nilpotent extensions reduce to derived tensor persistence

Status: proved/agent

Statement: Let `A=R direct-sum I` be a finite-dimensional split-basic
algebra, where the projection `A->R` is a split algebra quotient and `I` is
a nilpotent ideal.  If `gldim A<infinity`, then `gldim R<infinity`.  Let `T`
be the endomorphism of `K_0(per R)` induced by

```text
F=- tensor_R^L I.
```

With the common primitive-idempotent ordering,

```text
det C(A)=det C(R) det(I+T).
```

Hence `det C(A)=det C(R)` whenever `T` is nilpotent; derived tensor
nilpotence of `I` is a sufficient condition.

Evidence:

- [`2026-08-18-230301-split-nilpotent-extensions-reduce-to-derived-tensor-persistence.md`](notes/2026-08-18-230301-split-nilpotent-extensions-reduce-to-derived-tensor-persistence.md)
- [`2026-08-18-222123-derived-nilpotent-morita-gluing-preserves-the-cartan-sign.md`](notes/2026-08-18-222123-derived-nilpotent-morita-gluing-preserves-the-cartan-sign.md)
- Giatagantzidis, *Arrow reductions and homological dimensions of algebras*,
  arXiv:2507.12978v1, source lines 795--814, 1157--1165, 2241--2264,
  2540--2548, and 2598--2615
- Green--Psaroudakis, *On Artin Algebras Arising from Morita Contexts*,
  arXiv:1303.2083v2, source lines 1719--1742, 1747--1773, and 2062--2078

Dependencies: none.

### 10. Finite faithful torsionfree classes construct good corners and settle vanishing projective infinite radical

Status: proved/agent; not independently audited or owner-checked

Statement: Let A be split basic and finite-dimensional over any field,
and let F contain A, be closed under submodules and extensions, and
have finitely many indecomposable isomorphism classes. If M is its basic
generator and e selects the A-projectives, then the canonical corner
B=e gr_rad(End_A(M)^op)e realizes a finite faithful torsionfree class
F' with pd_B X#=pd_A X for every X in F of finite projective dimension.
If r=max{pd_A X:X in ind F} is finite, then gldim B<=r+1,
C(B)=C(A), and det C(A)=1. For P the sum of indecomposable A-projectives,
rad_modA^infinity(P,P)=0 is equivalent to finite indecomposable support
of Hom_A(-,A). Under this condition and gldim A=d<infinity,
F=Filt(Sub A) is finite and gives a selected corner with gldim B<=d
and determinant one.

Evidence:

- [Finite torsionfree realization, stable Hom transport, finite support and the scope barrier](notes/2026-10-24-060728-finite-torsionfree-classes-and-vanishing-projective-infinite-radical.md).

Dependencies: none.

### 11. Determinant-unit filtrations specialize and form a closed geometric locus

Status: proved/agent; not independently audited or owner-checked

Statement: Over every field, if F and G are finite positive radical
filtrations of a split basic algebra A, then gr_G A has a positive
filtration whose entire graded Cartan matrix equals C_(gr_F A)(t).
The same polynomial preservation holds for specialization over a discrete
valuation ring with a finite free radical decomposition and fixed split
semisimple quotient, when the generic filtration is defined over its
fraction field. In every fixed Peirce-dimension radical-law scheme over Z,
existence of a determinant-unit filtration after residue-field algebraic
closure is a closed locus, and is inherited by algebraic degeneration.
Its membership is effectively decidable over computable fields using
bounded flag incidence. This is geometric existence, not descent to the
original field. The complement within the locus of global dimension at
most g is open. Universal existence on finite-global-dimension sources
is not asserted.

Evidence:

- [Intersection transfer, saturated lattices, proper flag incidence and arithmetic consequences](notes/2026-10-24-073446-specialization-and-the-closed-determinant-unit-locus.md).

Dependencies: none.

### 12. Singular corners force infinite Tor but permit internal Euler cancellation

Status: proved/agent; not independently audited or owner-checked

Statement: Let A be a finite-dimensional algebra of global dimension d
over any field and e a proper nonzero idempotent. For R=eAe, vanishing of
Tor_i^R(Ae,eA) in degrees a through a+d for some a≥1 is equivalent to
finite global dimension of R. Such an interval gives vanishing for all
i≥a, pd_R(eA)≤a+d−1 and gldim R≤a+2d−1, with the corresponding
right-module bound. Equivalently,
the derived quotient A/^L AeA has finite-dimensional total homology
exactly when R has finite global dimension. This termination condition
is stronger than polynomial internally graded Euler cancellation: over
every field a positively graded twelve-dimensional split basic source
of global dimension two has a singular corner with nonzero Tor in every
degree, but its derived quotient has a polynomial Euler matrix of
determinant one. The Euler identity is coefficientwise in internal
degree; no convergence of the ungraded alternating sum is asserted.

Evidence:

- [Finite-Tor detection, retained Schur defects and the twelve-dimensional example](notes/2026-10-24-075058-singular-corners-force-infinite-tor-but-allow-euler-cancellation.md).
- [Consecutive Tor vanishing and its application to Tang's marked pair](../cartan-determinant-counterexample/notes/2026-12-01-094916-consecutive-tor-vanishing-at-a-corner.md).

Dependencies: none.

### 13. Positive elementary words characterize monomial Cartan realizability

Status: proved/agent; realization direction credited to Orlov's generalized
Green algebras; not independently audited or owner-checked

Statement: For a matrix C(t) over N[t] with C(0)=I, the following are
equivalent: C(t) is a finite product of I+p_r(t)E_(i_r,j_r), where
p_r(t) lies in t N[t] and i_r!=j_r; C(t) is the right-projective-row
graded Cartan matrix of a finite-dimensional finite-global-dimension
monomial algebra with positive arrow degrees; C(t) has such a quadratic
monomial realization. Realizations exist over every field whenever
they exist over one. The ordinary version holds for nonnegative integer
matrices with diagonal at least one and factors I+m_r E_(i_r,j_r),
m_r>=1. A word of s monomial elementary factors gives a quadratic
monomial realization of global dimension at most s.

Evidence:

- [Ordinary realization, actual extension criterion and exact numerical obstruction](notes/2026-10-24-083442-positive-elementary-cartan-replacements-and-source-extensions.md).
- [Monomial subalgebra contractions, weighted characterization and the quadratic Gröbner extension](notes/2026-10-24-085626-monomial-contractions-characterize-positive-cartan-words.md).
- [Positive-word preservation under semisimple projective exchanges](notes/2026-10-24-091819-projective-exchanges-preserve-positive-cartan-words.md).
- [General exchange formula and the projective-restriction boundary](notes/2026-10-24-094908-general-tilting-exchange-retains-both-hom-blocks.md).
- [A polynomial determinant unit with no positive word](notes/2026-10-24-094908-polynomial-cartan-units-need-not-have-positive-words.md).
- Dmitri Orlov, [arXiv:2305.19799v2](https://arxiv.org/abs/2305.19799v2), source locators and ordinary-versus-DG scope in Section 8 of the earlier realization note.
- Green–Hille–Schroll, [arXiv:1707.07877v2](https://arxiv.org/abs/1707.07877v2), order-resolution input with exact scope and locators in Section 9 of the contraction note.

Dependencies: none.

### 14. Radical quotients with resolutions avoiding one vertex give smaller determinant-preserving subalgebras

Status: proved/agent; not independently audited or owner-checked

Statement: Let A be a finite-dimensional split basic algebra over any
field with gldim A=d<infinity, P_i=e_iA and S_i=top P_i, using right
modules and right-projective-row Cartan matrices. Let M be a proper
right A-submodule of rad P_s, and put Q=rad P_s/M!=0. Suppose
Ext_A^j(Q,S_s)=0 for 0<=j<=d; equivalently, Q has a finite projective
resolution with terms in add{P_i:i!=s}. Then the vector subspace
B=(direct_sum_(i!=s) e_iA) direct_sum k e_s direct_sum M is a unital
subalgebra with the same simple labels, dim B<dim A,
gldim B<=d+pd_A Q, and det C(B)=det C(A). If A is positively graded
with A_0=k^n and M is homogeneous, the graded determinants also agree.

Evidence:

- [Radical-quotient contraction, overlap specialization and the tensor-product obstruction to direct summands](notes/2026-10-24-091819-radical-quotient-subalgebras-preserve-cartan-determinants.md).
- [Acyclic block serialization and the triangular-stabilization boundary](notes/2026-10-24-093158-acyclic-blocks-and-triangular-stabilizations-do-not-create-contractions.md).

Dependencies: none.

### 15. Corner induction characterizes eligible quotients, whose universal existence fails in a flat quadratic family

Status: proved/agent over every field; not independently audited or owner-checked

Statement: Let A be finite-dimensional and basic over a field, e_s primitive,
f=1-e_s!=0, R=fAf, and Q a finite right A-module. Then Q has a finite
projective resolution with terms in add(fA) if and only if X=Qf has
finite pd_R, Tor_i^R(X,fA)=0 for i>0, and multiplication
X tensor_R fA -> Q is an isomorphism. In this case pd_A Q=pd_R X.
If every finite-pd R-module is projective, every such Q is projective.
In particular, for A with two simples and finite global dimension,
a nonzero quotient Q of rad P_s with Ext_A^j(Q,S_s)=0 for all j>=0
exists exactly when rad P_s has a nonzero projective direct summand.
For A of finite global dimension with any number of simples, the full
quotient Q=rad P_s!=0 is eligible exactly when S_s has no positive self-Ext.

Over every field, let Q have vertices 0,1 and arrows a,b:0->1 and c,d:1->0,
with traversal products. Put A_t=kQ/(ac,ad,bc,db+t ca), t in k. This is a flat family of
dimension 13 with fixed right-projective-row Cartan matrix
[[2,3],[3,5]], simple projective dimensions (4,3), and global dimension
four in every fibre. For t!=0, neither vertex admits any nonzero
radical quotient with a projective resolution avoiding that vertex. At t=0 such a quotient exists.

Evidence:

- [Corner induction, quotient maps and the local-corner boundary](notes/2026-10-24-093158-corner-induction-and-the-rank-two-contraction-boundary.md).
- [All-field no-quotient proof and uniform flat-family resolutions](notes/2026-10-24-093158-radical-quotient-contractions-fail-in-a-flat-quadratic-family.md).

Dependencies: 14.

### 16. Balanced exact sequences certify simultaneous determinant-preserving contractions

Status: proved/agent over every field; not independently audited or owner-checked

Statement: Let A be finite-dimensional and split basic of global dimension
d<infinity, with n primitive labels. Choose right A-submodules M_i of
rad(e_iA), and put B=direct_sum_i(ke_i plus M_i).
Start a tuple at T_i=e_iB. Allow actual exact sequences replacing one
entry by 0->W->W plus T_i plus T_j^b->T_i'->0, with
W in add(B plus direct_sum_l T_l), or by 0->T_i->T_i'->T_j^b->0;
i!=j and b>=0. If the endpoint is ((e_iA)_B)_i and q steps have the
first form, then pd_B A<=q, gldim B<=d+q, and C_A=F_r...F_1 C_B,
where F_l=I+b_l E_(i_l,j_l) in chronological order, using right-projective
rows. Hence det C_A=det C_B. A proper M_i gives dim B<dim A.

Evidence:

- [Original balanced construction and nonprojective five-dimensional target](notes/2026-10-24-094908-balanced-exact-sequences-certify-cyclic-cartan-contractions.md).
- [General cancellable kernels, uniform bounds and auxiliary-entry obstruction](notes/2026-10-24-100539-balanced-certificates-have-uniform-finite-bounds.md).
- [Hereditary target existence, constructive recognition and the three-dimensional contraction](notes/2026-10-24-100749-hereditary-socle-targets-and-balanced-replacements.md).

Dependencies: none.

### 17. The Cartan sign from the two ends of the bar resolution

Status: proved/agent, no independent audit or owner check

Statement: Let A be split basic over k of finite global dimension g,
S the split vertex algebra, J the radical, Vₗ its l-th tensor power
over S, Dₗ the sum of diagonal corners of Vₗ and d the alternating
sum of adjacent products starting with +. For l≥max(1,g) take an
S-bimodule complement X of im d_{l+1} in Vₗ. On diagonal tensors
of J ⊗_S X let L(a,x)=d(a⊗x), R(a,x)=(−1)^{l−1}d(x⊗a).
Then det C=(−1)^{∑_{j=1}^l wⱼ} det(R L⁻¹) in k, with wⱼ the
fixed dimension over ℚ of (−1)^{j−1} times cyclic rotation of
the tensor basis of Dⱼ. Over ℝ, with arbitrary inner products on
the corners of J and tensor product metrics, det C=1 if for some
l>g, l≥2 every nonzero singular value of dₗ exceeds 2||d₂||.

Evidence: [Two reductions of a bimodule resolution and cyclic rotation](notes/2026-12-12-193748-the-cartan-sign-from-the-two-ends-of-the-bar-resolution.md).

Dependencies: none.

### 18. Local contraction of the bar complex and a constraint on bounded energy

Status: proved/agent, no independent audit or owner check

Statement: With the notation of Claim 17, take r≥max(g+1,2). There
is an S-bimodule map h:Vᵣ→V_{r+1} commuting with left multiplication
on the first letter, whose extension by identity on all subsequent
letters satisfies d h+h d=1 above r. Over ℝ or ℂ with tensor product
metrics the nonzero singular values of d in those lengths are bounded
away from zero. If the least eigenvalue of dₙ* dₙ+d_{n+1} d_{n+1}*
is o(n) along some sequence tending to infinity, then a single
translation-invariant state on the local S-bimodule endomorphisms
takes value one on (m⊗1)(1⊗h) for every such h, where m=d₂. This
necessary condition applies to every choice of metrics for a split
real or complex counterexample.

Evidence: [Local contraction, rotation factorization and the state identities](notes/2026-12-12-201556-local-contractions-and-cyclic-rotation.md).

Dependencies: 17, 33.

### 19. A lower bound for correlations of bar contractions

Status: proved/agent, no independent audit or owner check

Statement: Under the sublinear energy hypothesis of 18 there is a
stationary state with scalar fixed space for signed translation V.
On local vectors the Cesàro averages of dₙ and dₙ* converge to T,T♯
with ⟨T♯x,Ty⟩=λ⟨x,y⟩ and 0<4|λ|<||m||². Every finite affine combination
Z of translates of h(h′−V h′), for prefix contractions h and arbitrary
degree-one maps with ∂h′=1, satisfies ||m||² ||Z||>2. In particular
the opposite weak inequality in one metric gives det C=1 over ℂ or
in the split real case.

Evidence: [Scalar square and strict norm bound](notes/2027-01-01-015413-a-scalar-square-in-a-state-of-zero-bar-energy-density.md)
· [Fixed vectors and correlations](notes/2026-12-12-205312-fixed-vectors-and-bar-correlations.md).

Dependencies: 17, 18, 33.

### 20. One-sided projective coefficients and a deformation test

Status: proved/agent, no independent audit or owner check

Statement: Let A be split basic of finite global dimension, J its radical,
M a finite bimodule projective on the right and X=M/MJ. Write Tr for the
sum of the diagonal corners. Then HHᵢ(A,M)=0 for i>0 and HH₀ has dimension
dim Tr X. The simple trace Tr soc X→HH₀ is injective and HH₀→Tr top X
is surjective, taking socle and top on the left. When each X eᵢ splits
as copies of Sᵢ plus a module missing Sᵢ, the composite identifies with
an automorphism of Tr X. Its determinant is constant in polynomial
families with fixed right module and vertex action satisfying this
condition geometrically, and multiplicative on exact sequences of such
objects. It equals det C in k at M=A, and one for semisimple left action.

Evidence: [Trace comparison and deformations](notes/2026-12-12-213346-hochschild-traces-with-one-sided-projective-coefficients.md).

Dependencies: none.

### 21. Maximum weights of quotients at a negative Cartan sign

Status: proved/agent, no independent audit or owner check

Statement: Let A be basic of finite global dimension over any field.
Use the right-projective rows Rᵢⱼ=[Eᵢ:Sⱼ] and Hᵢ(u) the maximum of
the weight u on quotients of Eᵢ. If det C=−1 there exist c>0 and
u≠0 with R u=−c H(u). Both signs occur in u, with positive entries
only where pd Sᵢ≥3 and negative entries only where pd Sᵢ≥2. Moreover
for generic b>0 the solutions other than b of H(u)=R b have signed
count two, counted by the sign of the determinant of the linear part
of H. They require at least two distinct nonzero ideals I⊂rad A with
positive Cartan determinant for A/I and with every nonzero quotient
of the right module I of projective dimension at least two. In global dimension three
the first weight, written u=p−a with disjoint positive and negative
parts, satisfies N p≤(NJ) a for every right module N embedding in a
projective, using composition rows and J=rad A. In any finite global
dimension one can alternatively choose a nonzero weight v with
H(v)+s R v⁺=R q for some s>0 and nonzero q≥0 supported on the zero
entries of H(v). For any fixed positive diagonal D, still another
choice w has H(w)=s R D w⁻ for some s>0. It gives a nonzero ideal
I⊂rad A such that every nonzero right module generated by I has
projective dimension at least two. If gldim A≤3, the composition
matrix of I restricted to the negative labels of w has spectral
radius strictly greater than one.

Evidence: [Negative weights and projective coordinates](notes/2026-12-13-022123-negative-weights-and-projective-coordinates-of-the-maxima.md), [Syzygy inequalities and the alternative weight](notes/2026-12-13-005343-syzygy-inequalities-for-a-negative-sign-in-global-dimension-three.md) and [Maximum weights, degree and projective dimensions](notes/2026-12-12-235306-maximum-weights-of-quotients-at-a-negative-cartan-sign.md).

Dependencies: none.

### 22. Positive bar energy density for finite matrix product states

Status: proved/agent, no independent audit or owner check

Statement: For a split basic algebra of finite global dimension over ℂ
or ℝ with fixed tensor product metrics as in Claim 18, every
translation-invariant matrix product state on the radical tensors has
strictly positive limiting expectation of Δₙ/n. There is a uniform
positive lower bound at each fixed bound on the auxiliary matrix
dimension. In particular the zero-density state forced by a split real
or complex counterexample cannot have a finite matrix product representation.

Evidence: [Alternating sums of insertions and cyclic traces](notes/2026-12-13-012704-positive-bar-energy-density-for-finite-matrix-product-states.md).

Dependencies: 17, 18, 33.

### 23. Counting epimorphisms with monomorphic adjoint

Status: proved/agent, no independent audit or owner check

Statement: For a basic algebra over 𝔽_q, take the matrix on nonzero
indecomposables counting epimorphisms FX→Y with monic adjoint, divided
by the order of the residue unit group at X. For linear functors
admitting a linear right adjoint, these matrices modulo q−1 are row
and column finite and turn composition into reverse multiplication.
For K the kernel of induction from a semisimple section onto the
identity, write B for this matrix. If m≥gldim A and m≥1, then
det(1+z Bᵐ) restricted after powering to the labels with simple
top and simple socle equals det(1+z(C−1)ᵐ) modulo q−1, where 1
denotes the identity matrix. At z=1 this determines the Cartan sign
if m is a power of an odd prime dividing q−1. One can always first
take a cubic field extension.

Evidence: [Factorization and determinant](notes/2026-12-13-031057-counting-epimorphisms-with-monomorphic-adjoint.md).

Dependencies: 3 (only for the extension), cartan-determinant-counterexample:68.

### 24. Radical traces and maps into syzygies

Status: proved/agent, no independent audit or owner check

Statement: Let A be split basic of finite global dimension with two
simples and primitive idempotents e,p summing to one. If A is
connected and eA is injective with the same top and socle, then
A is the Auslander algebra of the dual numbers. Without either
extra hypothesis, for O=eAe nonsemisimple and X=pAe there is a
map f:X→ΩX over O such that Ωⁿ⁻¹f ⋯ Ωf f is nonzero on tops for
every n≥1, using any successive lifts along minimal covers. If O is
Frobenius and the syzygies of X have bounded dimensions, some
indecomposable summand U of X satisfies ΩU≅U.

Evidence: [Trace on a lift and the two-simple classification](notes/2026-12-13-034803-radical-traces-and-maps-into-syzygies.md).

Dependencies: none.

### 25. Yoneda powers of loops at a corner

Status: proved/agent, no independent audit or owner check

Statement: Let A have finite global dimension, R=eAe be split basic and
H=A/AeA. For each simple S over R take the span in Ext¹(S,S) of
the nilpotent elements. The sum of the dimensions of these spans is
at most dim HH₁(H). If HH₁(H)=0 and R is self-injective, a simple
with nonzero self-Ext¹ lies in a dual-numbers block or the dimensions
of the syzygies of that simple and of both crossing modules tend
to infinity. The second case is impossible on deleting one vertex
from split basic A of global dimension at most three.

Evidence: [Bar chains of square-zero matrices and syzygy growth](notes/2026-12-13-041121-yoneda-powers-of-loops-after-deleting-vertices.md).

Dependencies: 24, cartan-determinant-counterexample:32.

### 26. One self-extension and a self-injective corner

Status: proved/agent, no independent audit or owner check

Statement: Let A be split basic of finite global dimension and
R=(1−p)A(1−p) for a primitive idempotent p. If the simple at p has
total positive self-Ext dimension one, in degree d+1, the singularity
category of R has d indecomposables up to isomorphism, forming one
shift orbit with endomorphism rings k and zero morphisms between
distinct members. If R is also self-injective, R is a product of
copies of k and one radical-square-zero oriented d-cycle, and
det C(A)=1. For self-injective R the sign holds also under
gldim A≤3 alone.

Evidence: [Two successive quotients and the bordered determinant](notes/2026-12-13-041521-one-self-extension-and-a-self-injective-corner.md).

Dependencies: 24, 25, cartan-determinant-counterexample:15.

### 27. Counting through the smallest subobject

Status: proved/agent, no independent audit or owner check

Statement: In a full additive summand- and kernel-closed module
subcategory over 𝔽_q, the matrix of Hom dimensions divided rowwise
by the source residue degree has determinant 1 modulo q−1 on every
finite list of distinct indecomposables closed under indecomposable
subobjects in the category. For gldim A≤3 and q≥4 let K be the
closure of left projectives under sums, summands, extensions and
kernels. If det C(A)=−1, unbounded dimensions occur on closing the
indecomposable projectives under indecomposable K-submodules and,
on nonprojectives, indecomposable quotients of the transpose
transported back by transpose. This remains true replacing quotients
by submodules all of whose nonzero quotients have projective
dimension three.

Evidence: [Counting, the transpose correspondence and paths](notes/2026-12-13-050625-counting-through-the-smallest-subobject-and-the-transpose-obstruction.md).

Dependencies: cartan-determinant-counterexample:68.

### 28. A count of extensions after removing both socles

Status: proved/agent, no independent audit or owner check

Statement: Let A be basic with radical J and global dimension g<∞,
B its quotient by the sum of the two regular socles. A negative
Cartan sign forces a cycle of nonsimple indecomposable B-modules
with steps given by extensions 0→Y→E→X→0 over A satisfying
soc E ∩ JE ⊂ Y ⊂ soc E + JE. Over 𝔽_q with an odd prime dividing
q−1 all vertices can be taken among quotients of indecomposable
summands of positive syzygies of simples. Over an algebraically
closed field of characteristic zero one can take a closed walk of
length at most g·(1 + number of simples), with at
least one vertex both such a quotient and a submodule of an
indecomposable summand of a positive cosyzygy of a simple.
Both tests admit signed counts. Over every field, if B has finite
representation type, only finitely many indecomposable types occur
in second syzygies, even without finite global dimension.

Evidence: [The operator on B, counts and diagonal integrals](notes/2026-12-13-062425-a-reduction-to-the-two-socles-and-a-count-of-extensions.md).

Dependencies: 3 (only for the cubic extension), cartan-determinant-counterexample:68 (counting method).

### 29. Projective embeddings and ordered tops

Status: proved/agent, not owner-checked.

Statement: For basic finite-dimensional A over any field let
C_ij=dim e_j A e_i and D be the cone of dimension columns c(U) of
torsionless left modules. D is generated by left submodules of the
right socle. Rational w belongs to its nonnegative dual P iff some
common multiple realizes w⁻ and w⁺ as source and target multiplicities
of a right projective injection. If A has finite global dimension and
negative Cartan sign, take any rational simplicial subdivisions of P,D
respecting the signs of w,C⁻ᵀc respectively. On their rays choose
injection cokernels Y and torsionless representatives U respectively.
For any two label orders, there are nonempty ray lists on each side
in single cones, with Y ⊗ᴸ_A U=0 across all pairs. The sets of first
top labels of the Y and U lists in the respective orders are disjoint
and equal respectively to the unions of positive and negative supports
of C⁻ᵀc(U) over the U list. Every positive slot has right simple of
projective dimension at least three.

Evidence: [Amplification, the two nested lists and the weight comparison](notes/2026-12-21-202429-projective-embeddings-and-ordered-tops.md).

Dependencies: none.

### 30. Star presentations of projective radicals

Status: proved/agent, not owner-checked.

Statement: For split basic finite-dimensional A over a field, the
hereditary star replacement D of a family of right module presentations
of the projective radicals as in the note preserves the Cartan determinant
and finiteness of global dimension in both directions. A positive grading
with semisimple degree zero on D induces one on A. Adding one submodule
I_i beside each full radical e_i J gives finite global dimension of
gr_rad D iff the filtration on A giving J weight one and ΣI_i weight
two has associated graded of finite global dimension. Alternatively,
replace selected rows by minimal projective covers. Put G=gr_rad A and
let e select the nonempty unchanged rows. Then gr_rad D has finite
global dimension if eGe does and for each changed cover V→e_i J with
kernel K the two-term complex gr K→gr V given by the linear part of
the inclusion belongs to thick(eG) in the bounded derived category
of right G-modules.

Evidence: [Construction, two filtration tests and examples](notes/2026-12-21-202622-star-presentations-and-radical-degenerations.md).

Dependencies: none.

### 31. Ordered projective quotients and the second syzygy

Status: proved/agent, not owner-checked.

Statement: Let A be an Artin algebra with negative Cartan determinant.
For any order on the simple labels there is a list of nonzero quotients
T_r of indecomposable left projectives in that order, with lengths
strictly decreasing at each label. Write d for composition columns
and t for top columns. The (dT_r,tT_r) are independent. All the top
labels of the T_r are disjoint from all those of the ΩT_r, and
Hom_A(ΩT_r,T_l)=0 for r≤l. For positive real coefficients x_r the
sum of x_r dΩ²T_r equals c times the sum of x_r dT_r with c>1.
The note also gives a version with a prescribed continuous correction
in place of scalar expansion.

Evidence: [Minimizing the top multiplicities and comparing degrees](notes/2026-12-29-115523-ordered-projective-quotients-and-the-second-syzygy.md).

Dependencies: none.

### 32. Chains on two generators at negative sign

Status: proved/agent, not owner-checked.

Statement: Suppose an Artin algebra with n simples has det C < 0. Choose any two
finite left generators V,Z and a strictly positive real column a.
Write d for composition columns. For each nonzero proper U in Z choose
a nonzero nonnegative q(U) supported on its top. There is a chain
of at most n−1 submodules Lᵢ = Wᵢ ⊕ Uᵢ of V ⊕ Z, with both components
nonzero proper and maximizing a common nonzero weight perpendicular
to Ca in their respective modules. For i ≤ j one has
Hom(Lᵢ,(V ⊕ Z)/Lⱼ) = 0. For positive xᵢ,s,r with Σ xᵢ = 1,
Σ xᵢ(dWᵢ + s C q(Uᵢ)) = r Ca. Taking both generators to be the
basic regular module gives a chain of two-sided ideals.

Evidence: [Submodule columns projected along a projective direction](notes/2026-12-29-135658-chains-on-two-generators-at-negative-sign.md).

Dependencies: none.

### 33. The complex Cartan sign from periodic bar heat operators

Status: proved/agent, not owner-checked.

Statement: For a finite-dimensional basic complex algebra of finite global
dimension, choose any Hermitian metrics on the radical corners. Let Δₙ
be the open bar Laplacian with the tensor product metrics. If Δₙ≥cn I
for some c>0 and all sufficiently large n, the Cartan determinant is
one. It suffices that Δₗ>η I in a single length l, where η≥0 bounds
the negative of the two-site term from above. In particular one can
use η=2||m||² for radical multiplication m.

Evidence: [Meromorphic trace sums and the pairing of orders of zeros](notes/2026-12-29-141641-the-complex-cartan-sign-from-periodic-bar-heat-operators.md).

Dependencies: none.
