# One missing negative row and cyclic dual obstructions

Date: 2026-10-15T06:29:26+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Outcome and scope

A finite minimal model gives a new obstruction when negative cohomology is
semisimple on the left and supported at all but one vertex. Under the
corner and annihilator hypotheses below, a perfect right dual forces
every arrow from a supported vertex to end at the omitted vertex.
When negative cohomology is also right semisimple, that perfect dual
must generate the entire perfect category, so the opposite dual is
perfect as well.

This closes the previously unclassified one-hole part of the cyclic
crossed family. For cycles with at least three vertices and any nonempty
negative support, BOTH dg duals are nonperfect, for all crossed-action
parameters and all fields. The whole cyclic family has symmetric dual
perfection. Its finite-base ordinary one-hole realizations of dimension
3n²+5n-5 therefore have both regular injective dimensions infinite when
n≥3. No counterexample is obtained.

Lengthening the right negative rows while keeping the left radical
action zero still forces the left regular injective dimension infinite
in the family of Section 5. The opposite regular dimension is not
classified there.

All algebras and modules are finite-dimensional over an arbitrary field k.
Modules are right modules unless a side is stated. D is field duality.
Paths multiply in traversal order. A cell e_iE whose generator has
cohomological degree t is denoted e_iE[-t].

## 1. A finite-model window with one omitted row

Let S be split basic with primitive idempotents e_1,...,e_n, n≥2.
Let h:M→S be a crossed bimodule map, meaning

    m h(m') = h(m) m',       h(M)⊂rad S.

Put E=(M→S) in degrees -1,0, with M²=0, and write

    B=H^0(E)=S/h(M),       K=H^(-1)(E)=ker h.

Assume K is semisimple as a LEFT B-module and that, for a vertex v,

    e_vK=0,       e_iK≠0 for every i≠v,       e_vBe_v=k.       (1)

Assume moreover that there is an element

    0≠p∈e_vB       with       Kp=0.                          (2)

If K is semisimple on both sides and e_v rad B≠0, any nonzero p in
e_v rad B supplies (2).

**Finite-model lemma.** Let X≠0 be perfect over E, with cohomology
concentrated in degrees 0 and 1. Suppose H^1(X) is right semisimple and
H^1(X)e_v=0. Then a finite minimal model of X has only

    degree 0: copies of e_vE;
    degree 1: copies of e_iE for i≠v.                         (3)

If H^1(X)=0, only the degree-zero cells occur.

### Proof

Use the finite minimal graded-projective models described in
[the sincere-socle note, Section 1](2026-10-13-171207-socle-extremes-and-the-failure-of-directional-negative-coefficients.md).
The graded radical is rad S⊕M. Cancelling invertible degree-zero
entries and lifting homotopy idempotents gives a finite sum of shifted
e_iE with radical external differential. This is the inherited model
lemma; no new audit of that result is being asserted.

Filter the model by generator degree. Its differential has an internal
part, a part raising generator degree by one with coefficients in rad S,
and a part raising it by two with coefficients in M. The first page
after internal cohomology has just two rows, B in internal degree zero
and K in internal degree minus one. The next differential on B is
given by radical B coefficients. It is zero on K, because rad B
annihilates K on the left. The only possible later differential is

    d_2: B-row → K-row,

raising generator degree by two. It is right B-linear. There are no
d_r for r≥3 because there are only two internal cohomology rows.
The filtration is finite, so this spectral sequence converges.

Let g be the smallest generator degree. If g≤0, a lowest cell at i≠v
has nonzero K in total degree g-1. It has no incoming differential,
and no outgoing differential can remove it. This contradicts the
cohomology range of X. Thus all lowest cells in that case are at v.

Suppose g<0. A cell at i≠v in generator degree g+1 would similarly
supply K in total degree g. Its incoming d_1 is zero, there is no
incoming d_2 from generator degree g-1, and it has no outgoing
differential. Such cells are therefore absent.

Consequently d_1 out of the lowest B-row is zero: all possible cells
in degree g+1 are at v, and rad(e_vBe_v)=0. The only remaining outgoing
map is d_2 into a sum of K-rows. Right B-linearity and Kp=0 show that
this map kills the nonzero copy of p in every lowest e_vB cell.
There are no incoming maps to that row. A nonzero class survives in
H^g(X), contradicting g<0. Hence g≥0.

The greatest generator degree t is at most one: the top of a greatest
cell survives in H^t(X), since every possible boundary has radical
coefficients. A degree-zero cell at i≠v would now supply forbidden
H^(-1), and a degree-one cell at v would supply a top L_v in H^1(X).
This proves (3). If H^1(X)=0, the same surviving-top argument removes
all degree-one cells.

## 2. A necessary quiver condition for a perfect dual

Continue under (1) and (2), without assuming K right semisimple. Put

    k_i=dim_k(e_iK)>0       for i≠v.

If DE is right-perfect, the finite-model lemma applies because

    H^0(DE)=DB,       H^1(DE)=DK,

and left semisimplicity of K makes DK right semisimple, with precisely
k_i copies of the right simple at i. Thus its degree-one cells have
multiplicities k_i, and its degree-zero cells are e_vE with some
multiplicity r.

The degree-one cells form a dg submodule. The quotient is (e_vE)^r.
The cohomology sequence of this actual two-layer model contains

    0 → direct_sum_(i≠v) (e_iK)^(k_i) → DB,                 (4)

and

    (e_vB)^r → direct_sum_(i≠v) (e_iB)^(k_i) → DK → 0.      (5)

The initial zero in (4) uses e_vK=0. The image in (5) is exactly the
radical of its middle term: the quotient is semisimple and its simple
multiplicities equal the tops of the middle term. Each component of
the first map is left multiplication by an element of e_iBe_v.
Projecting to one copy of each e_iB gives

    e_i rad B = e_i B e_v B       for every i≠v.             (6)

In the quotient rad B/(rad B)², a path factoring through v can be an
arrow only if its endpoint is v. Therefore every Gabriel-quiver arrow
starting at a vertex i≠v must end at v.

In particular, an arrow whose source and target both differ from v
rules out right perfection of DE. This conclusion requires only left
semisimplicity of K and the common annihilator (2).

## 3. With two semisimple actions, perfection forces generation

Now also suppose K is right semisimple. The source in (4) is
semisimple of dimension

    sum_(i≠v) k_i².

Since B is split basic, soc(DB) contains each right simple exactly
once and has dimension n. There are n-1 positive integers k_i.
Thus (4) forces all k_i=1: any k_i≥2 would make the displayed sum
at least n+2. The n-1 simple components e_iK must also have distinct
right endpoints, since they inject into soc(DB).

It follows that K has precisely n-1 one-dimensional bimodule
components, in distinct left rows and distinct right columns. Let q
be the unique missing right column. The indecomposable right dual
summand I_q=D(Ee_q) has H^1(I_q)=D(Ke_q)=0. It is perfect as a
summand of DE. The finite-model lemma gives

    I_q ≃ (e_vE)^s.

Both I_q and e_vE are indecomposable nonzero objects: their
degree-zero endomorphism rings are the corresponding local primitive
corners of B. Thus s=1, and e_vE belongs to thick(DE).

The two-layer model of DE now has quotient (e_vE)^r and submodule

    direct_sum_(i≠v) e_iE[-1].

Its triangle puts this submodule in thick(DE). Taking direct summands
shows that every e_iE belongs to thick(DE). Therefore

    DE right-perfect  ⇒  thick(DE)=perf E
                      ⇒  DE left-perfect.                 (7)

The last implication follows by applying finite-dimensional duality
to E∈thick(DE).

This is a one-way theorem under the stated left support hypotheses.
It does not assert symmetry for arbitrary right support. If K also
misses exactly one right vertex q and satisfies the opposite corner
and annihilator hypotheses, apply the same theorem to E^op to obtain
symmetric dual perfection.

## 4. The entire semisimple-negative cyclic family

Use the cyclic crossed construction from
[claim87, Section 2](2026-10-13-162628-ordinary-dual-complexes-and-a-nonformal-nine-dimensional-corner.md):

    S=kC_n/(paths of length n+1),       n≥2,
    h(v_i)=c_i,       h(u_i)=0,
    K=direct_sum_(i∈J) k u_i,       u_i∈e_iKe_(i+1).

Here c_i is the length-n cycle at i. The only possibly nonzero radical
actions on primitives are

    a_i v_(i+1)=alpha_i u_i,       v_i a_i=beta_i u_i,

for i∈J. Both radical actions on K vanish. Its degree-zero cohomology is

    B=kC_n/(paths of length n).

First let J omit exactly one vertex v. Its right support omits v+1.
Every primitive corner of B is k, and every left and right projective
has nonzero radical. Thus Section 3 and its opposite give symmetric
dual perfection.

If n≥3, there is an arrow with source and target both different from
v. Section 2 excludes right dual perfection. The opposite cycle also
has such an arrow relative to its missing vertex v+1, so left dual
perfection is excluded as well. This proves BOTH nonperfections for
every one-hole input, independently of alpha_i,beta_i and the field.

For 0<|J|≤n-2, the Euler row-space argument in claim87 already proves
both nonperfections. For J all vertices, the sincere-socle theorem
in claim89 proves both nonperfections. These inherited arguments are
used at their recorded proved/agent status. Therefore

    n≥3 and J≠empty  ⇒  DE nonperfect on BOTH sides.        (8)

For J empty the map E→B is a dg quasi-isomorphism, and B is
self-injective, so both duals are perfect. When n=2, the empty and
full cases are decided in the same way, while the one-hole case
has symmetric dual perfection by (7) and its opposite. No numerical
classification of the n=2 parameters is needed or asserted.

### Ordinary finite-base consequence

Set every alpha_i=0 and take J⊂{1,...,n-1}. Then kv_0 is a bimodule,
h maps it isomorphically onto kc_0, and its two-term dg ideal is
acyclic. The quotient has base

    S'=S/(c_0),       gl.dim S'=2n-2,

by [claim88, Section 4](2026-10-13-170816-finite-base-conversion-and-an-ordinary-seventeen-dimensional-model.md).
Its negative term has dimension n-1+|J|. The ordinary context has
dimension

    3n²+4n-4+|J|.

For n≥3 and J nonempty, (8) and claim88 make BOTH ordinary regular
injective dimensions infinite. In particular every old one-hole
ordinary context of dimension 3n²+5n-5 is excluded, including all
37-dimensional n=3 and 63-dimensional n=4 parameters. For J empty
both ordinary regular dimensions are finite; no exact value is
asserted here.

The finiteness transfer in this paragraph is for S', not for the
original symmetric base S.

## 5. Longer right rows still obstruct the intended finite side

Keep S' from Section 4, n≥3. For each i=1,...,n-1 choose
2≤ell_i≤n and take a right uniserial module M_i with top at i and
length ell_i. Its primitive generator is v_i. Give M_i the left
simple action at i, so every left radical action is zero. Define

    M=direct_sum_(i=1)^(n-1) M_i,
    h(v_i)=c_i,       h(rad M_i)=0.

These are crossed data: multiplication by c_i kills M on both sides,
and the images c_i are socle paths in S'. Put E=(M→S').

Then B=H^0(E)=kC_n/(paths of length n) and

    e_0K=0,       e_iK=rad M_i≠0       (i≠0).

K is left semisimple, although its right action need not be
semisimple. Every right row of K has length at most n-1, so

    K (rad B)^(n-1)=0.

Choose p to be the nonzero length-(n-1) path starting at 0.
Conditions (1) and (2) hold with v=0. The cyclic quiver has an arrow
between two other vertices. Section 2 therefore gives

    DE is NOT right-perfect.

By claim88, the ordinary algebra A=[[S',S'],[M,S']] of dimension

    3[n(n+1)-1]+sum_i ell_i

has id(_A A)=infinity. This is a uniform all-field proof, not a
conclusion from finite resolution prefixes.

This argument does not classify id(A_A). Nor does it cover models
with nonzero left radical action, unequal or additional left support,
or higher negative amplitude.

## 6. Evidence scope and next construction boundary

The earlier disposable probes under
.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-cyclic-long-negative/
motivated the question but are not evidence for (7) or (8). Their
nontermination prefixes are not promoted. No data/ output was produced.

The one-hole semisimple-negative cyclic family is no longer an open
counterexample source. A new finite right dual must escape the
two-layer model obstruction, for example through nonsemisimple left
negative action, different corner structure or support, or higher
dg amplitude. The opposite side of the longer-row family remains a
separate question. None of these remaining possibilities supplies
a finite regular side yet.

## Canonical implications

Add claim124 for the one-missing-row quiver obstruction and the
generation theorem, with the cyclic consequence. Replace the open
one-hole cyclic entry in ACTIVE.md and LEDGER.md by the all-field
exclusion, and retain the one-sided scope of the longer-row result.
Claims87,88,89 remain independently useful and are not subsumed.
The ordinary counterexample goal remains active and unresolved.
