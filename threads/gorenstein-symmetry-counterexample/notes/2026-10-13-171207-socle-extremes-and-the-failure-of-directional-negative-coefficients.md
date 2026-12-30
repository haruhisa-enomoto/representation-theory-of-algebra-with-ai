# Socle extremes and the failure of directional negative coefficients

Date: 2026-10-13T17:12:07+09:00
Agent: assistant (pi; openai/gpt-6-astra)
Status: proved/agent; not independently audited or owner-checked

## Outcome

We tried to preserve a finite right dual while building an opposite
obstruction into the socle of negative cohomology. The smallest candidate
has a nine-dimensional dg corner and an ordinary 19-dimensional context.
The opposite obstruction is genuine, but the proposed finite side is also
impossible. A minimal-cell rank argument excludes the entire family of
ordinary dimensions 16+2r+s for r,s≥1, over every field and for all its
coupling parameters. Both regular dimensions are infinite.

The general socle lemma below also closes the full-support stratum of the
semisimple-negative cyclic family from claim87. One-hole cyclic cases are
not closed by that lemma. The finite-base conversion from
[claim88](2026-10-13-170816-finite-base-conversion-and-an-ordinary-seventeen-dimensional-model.md)
removes ordinary realization as an additional condition for the present
family, so its failure is already an intrinsic finite-dual obstruction.

Modules are right modules unless a side is displayed. D is field duality.
A cell e_iE with generator placed in cohomological degree t is written
as e_iE[-t]. All assertions below are field-independent.

## 1. A minimum-cell socle constraint

Let S be finite-dimensional split basic, M a finite S-bimodule, and
h:M→S a crossed map. Assume h(M)⊂rad S. Put

    E=(M→S),       B=H^0(E)=S/h(M),       K=H^(-1)(E)=ker h.

The crossed identity makes K a B-bimodule. Suppose K≠0 and its LEFT
socle is sincere: for every primitive idempotent e_i of S,

    e_i soc(_S K) ≠ 0.                                     (1)

Then

    DE is right-perfect  iff  DE ≃ E[-1] as right E-modules. (2)

In particular, right perfection implies left perfection. There is an
opposite-handed version using the right socle of K.

### Minimal perfect models used in the proof

The graded radical J=rad S⊕M is a dg ideal, since h(M)⊂rad S, and E/J
is the split semisimple algebra k^n in degree zero. A perfect E-module
has a finite minimal model whose underlying graded module is a sum of
shifted indecomposable projectives e_iE; the differential of each chosen
generator has coefficients in J.

One way to obtain this model is to cancel invertible degree-zero entries
in a finite cell model. A perfect summand can be handled as well: in a
minimal model the null-homotopic degree-zero endomorphisms have entries
in J, hence form a nilpotent ideal in the cycle endomorphism ring. Lift
the corresponding homotopy idempotent and take its actual graded-projective
image. Finite graded projectives over this graded semiperfect algebra
decompose into the shifts of the e_iE. This also explains why the
hypothesis h(M)⊂rad S is retained.

### Proof of (2)

Assume DE right-perfect and choose such a model P. Let g be its smallest
cell degree and t its largest. Its cohomology is concentrated in degrees
0 and 1.

Take a cell e_iE in degree g and a nonzero
x∈e_i soc(_S K). Its copy of x has degree g-1. It is closed: its internal
differential is zero, degree-zero external differential coefficients lie
in rad S and annihilate x on the left, and negative coefficients multiply
x to zero since M²=0. There are no terms of P in degree g-2. Thus it
represents a nonzero cohomology class in degree g-1, forcing g≥1.

A generator in the largest cell degree t is closed, since E has no
positive degrees. Its class modulo the radical cannot be a boundary:
external differential coefficients and h(M) are radical. Hence H^t(P)≠0,
which forces t≤1. All cells are therefore in degree one, and there are
no external differential terms between them. Thus

    DE ≃ direct_sum_i (e_iE[-1])^(m_i).                     (3)

The duals D(Ee_i) are pairwise nonisomorphic indecomposable objects: this
follows by field duality from the primitive left projectives, whose
degree-zero endomorphism rings are the local corners of B. There are
exactly n such summands, and the degree-zero endomorphism algebra of DE
is basic. Uniqueness of decomposition in this Hom-finite idempotent-complete
category now forces every m_i=1. This proves the forward implication
in (2); the reverse is immediate.

In particular DE generates perf E on the right. Applying field duality
to E∈thick(DE) proves that the left DE is perfect. This proves the final
assertion and the opposite version.

### Consequence for the previous full-support cyclic family

In that family, full support means

    B=kC_n/(paths of length n),
    K=direct_sum_i k u_i,       u_i in e_i K e_(i+1),

with both radical actions on K zero. Both socles are sincere. If the
right dual were perfect, (2) would give DE≃E[-1], contradicting

    dim H^0(DE)=dim B=n²,
    dim H^0(E[-1])=dim K=n,

for n≥2. The opposite argument is identical. Hence both dg duals are
nonperfect for every choice of the crossed-action parameters. This is a
uniform proof, not an inference from the earlier finite resolution probes.

## 2. The directional construction

Take

    S=k(0 --a--> 1 --b--> 0)/(ba),

of dimension five and global dimension two. Let r,s≥1. Define M with basis

    x, w_1,...,w_r in e_0 M e_0,
    u_1,...,u_r,z_1,...,z_s in e_0 M e_1.

All left radical actions on M are zero. Its nonzero right radical actions
are prescribed by

    u_j b=w_j,
    x a=sum_l lambda_l z_l,                                (4)

where lambda∈k^s is arbitrary. All remaining actions of arrows on these
basis vectors are zero. Set

    h(x)=ab,       h(w_j)=h(u_j)=h(z_l)=0.

These actions satisfy the relation ba=0 and commute on the two sides.
The map h is bimodule-linear, and ab annihilates M on both sides. Thus
mh(n)=h(m)n=0 and this is an actual crossed construction.

Its dg algebra E=(M→S) has

    H^0(E)=B=k(0 --a--> 1 --b--> 0)/(ab,ba),
    K=ker h,
    dim K=2r+s.

As a RIGHT S-module,

    K ≅ (e_1S)^r ⊕ L_1^s,                                 (5)

where L_1 is the simple at vertex 1. As a LEFT S-module K is a sum of
2r+s copies of the simple at vertex 0. Its right socle contains both
simple types, through the w_j and z_l, while its left socle omits vertex 1.
This was the intended directionality: the left version of the lemma gives
an immediate opposite obstruction without imposing the right version's
sincere-socle constraint.

The ordinary context

    A_(r,s,lambda)=[[S,S],[M,S]]

has dimension 16+2r+s. Claim88 identifies its regular-dimension tests with
the two dual-perfection tests for E, since gl.dim S=2.

## 3. The opposite side really is obstructed

If DE were perfect on the left, the right-socle version of (2) would give

    DE_left ≃ E_left[-1].

Taking degree-zero cohomology would identify DB with K as left B-modules.
But DB has nonzero support at both vertices, while K is supported only at
vertex 0 on the left. This is impossible. Hence DE is left-nonperfect and

    id((A_(r,s,lambda))_A)=infinity.

This conclusion is independent of lambda and is not based on computation.

## 4. Why the intended finite side also fails

Suppose DE right-perfect, and let P be a finite minimal projective dg
model. Write P_i=e_iE. Its cohomology is

    H^0(P)=DB,       H^1(P)=DK=L_0^(2r+s),                  (6)

where L_0 is the right simple at vertex 0. We first constrain every
possible finite model, not just one proposed resolution.

### 4.1 Only three cell positions could occur

The highest cell degree is at most one, by the largest-degree argument
of Section 1. No P_1 cell can occur in degree one, since its top would
survive at vertex 1 in H^1(P), contrary to (6).

If the smallest degree g is at most zero, all cells in that degree must
be P_1 cells. Otherwise a P_0 cell gives a nonzero K-class in degree g-1,
with no possible incoming boundary, since rad S annihilates K on the left.

Suppose g≤-2, with p>0 lowest P_1 cells. There can be no P_0 cell in
degree g+1: its K-part consists of closed elements in degree g, and P has
no terms of degree g-1. This would contradict H^g(P)=0. The only possible
differential out of the lowest P_1 cells is therefore a right S-linear map

    (e_1S)^p → K^y,                                      (7)

where y counts P_0 cells in degree g+2. There are no radical self-maps of
P_1 in E, and e_1M=0. Vanishing of H^g(P) forces (7) injective. Every
element of the target K^y is closed; vanishing of H^(g+1)(P) forces (7)
surjective onto it. Thus K^y would be projective over S. This contradicts
(5), since s≥1 and L_1 is not projective. The case y=0 cannot admit the
required injection. Therefore g≥-1.

A P_0 cell in degree zero would now supply closed K-elements in degree
-1, while P has no terms in degree -2: its possible degree-minus-one
cells are P_1 and e_1M=0. Thus P_0 cells in degree zero are also excluded.
The only possible cells are

    degree -1: p copies of P_1,
    degree  0: q copies of P_1,
    degree  1: d copies of P_0.                            (8)

### 4.2 Top and socle capacities contradict the Euler identity

The vertex-zero part of H^1(P) has dimension d: internal boundaries kill
ab, but no map from P_1 kills the top of P_0. Equation (6) gives

    d=2r+s.                                               (9)

To remove the vertex-one part of H^1(P), the matrix of a-maps from the
q degree-zero P_1 cells to the d degree-one P_0 cells must have rank d.
Hence

    q≥d.                                                  (10)

Vanishing of H^(-1)(P) requires the map from the p degree-minus-one cells
to K^d to be injective. On the socle of (e_1S)^p, this is an injection
into the rd-dimensional span of the w_j in K^d. Thus

    p≤rd.                                                 (11)

These conditions alone do not use the coupling lambda.
The Euler-dimension vectors of the two projectives are

    chi(P_0)=(1-r,1-r-s),       chi(P_1)=(1,1).

The Euler vector of DE is (2-d,2), by (6). Applying additivity to (8),

    -d(1-r,1-r-s)+(q-p)(1,1)=(2-d,2).                     (12)

Subtracting the first coordinate from the second gives ds=d, so s=1.
The first coordinate then gives

    q-p=2-rd.                                             (13)

But (10) and (11) imply q-p≥d-rd, whereas d=2r+1≥3. This contradicts
(13), since 2-rd<d-rd. No finite minimal model exists.

Therefore DE is also right-nonperfect, and claim88 proves

    id(_A A)=id(A_A)=infinity

for every r,s≥1 and every lambda over every field.

## 5. The smallest attempted ordinary repair

For r=s=1 over F_2, choose lambda_1=1. Add one arrow

    u:f0→e1

to the seventeen-dimensional presentation in claim88, with additional
relations

    gu=0,       ut=0,       du=0.

The old relations remain unchanged. In the reverse bimodule, v represents
x, va represents z, u represents u_1, and ub represents w_1. The two new
basis paths u,ub raise the dimension from 17 to 19. In particular ub is
nonzero: this is not a direct sum of two semisimple correction coefficients.
It was designed to let a low-degree projective inject into K and disappear.

The proof above shows why that injection is not enough. The same finite
model must also supply the top of DK. The required ranks q≥d and p≤rd
cannot coexist with its actual Euler vector. Thus this example has both
regular dimensions infinite, and enlarging these same two multiplicities
cannot fix it.

Exploratory exact QPA prefixes over GF(2), using qpa-rust 0.2.1 after a
passed preflight, suggested nontermination. They remain scratch. The
infinity conclusions here follow from the all-degree proof, not from those
prefixes or from apparent periodicity. No data/ output is used or produced.

## Canonical implications

- Add the sincere-socle finite-dual constraint as claim89. The full-support
  cyclic exclusion and directional family are proved applications in this note.
- Update the active map: neither semisimple full negative support nor the
  family K=(e_1S)^r⊕L_1^s with the stated left action provides asymmetry.
  One-hole cyclic cases and more general coupled negative actions remain open.
- Retain the finite-base ordinary conversion. Its success removes a
  realization problem, not the perfect-nongenerator problem.
- No GSC counterexample is established. The campaign stays active, and the
  constructing-agent proofs have not been independently audited.
