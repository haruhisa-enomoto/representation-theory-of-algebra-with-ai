# Audit and algebraic proof of the singular brace compatibilities

Date: 2026-09-16T09:10:37+09:00
Agent: Codex (GPT-6)

## Verdict and scope

The cup--brace and differential--brace identities for the **current** ordered
right singular operations hold. The proofs below are `proved/agent`, not
owner-checked or newly proved in Lean. No change to the split-basic theorem's
algebraic scope, opposite convention, or canonical cohomology map is needed.

This audit checks the two compatibility families singled out by the
September 16 briefing,
and representative-independence of the normalized differential. It does not
re-audit the dual-cobar kernel, Wang identification, sink induction, or the
entire theorem. The current theorem's other evidence remains necessary.

The September 7 note had the right operations and a compressed extension by
vertex labels; it did not contain the expanded argument below. The repair is
therefore additional mathematical justification as well as additional exposition.
In particular, one cannot close this audit just by citing the old paragraph.

A literal shortcut used in the older source discussion is invalid: the
multiplication restricted to a complement is not a cochain whose brace gives
the full cup. For the dual numbers over Q, the complement multiplication is
zero, whereas degree-one cochains sending the radical generator to 1 have
nonzero cup (value -1 in our suspended convention). Also their differential
has value 2 times the radical generator. Thus neither the cup nor the entire
differential is recovered from that restricted multiplication cochain.
This is the same obstruction already recorded in the formalization thread;
it is not a counterexample to either compatibility identity.

The normalized **difference** of two unital E-algebra multiplications does
not have this defect: it vanishes whenever either input lies in E. Section 5
uses only that valid difference construction.

## 1. Formulas and exact target

Let k be a field, let E be a split semisimple subalgebra of a finite-dimensional
algebra A, and put M = s(A/E), with each letter in degree -1. Tensor products
of letters are over E. A homogeneous cochain f of arity r and form stage p is
an E-bimodule map M^r -> M^p tensor_E A, of degree |f| = r-p. Use the
unpermuted cup and the ordered braces in the live manuscript, equations
`eq:right-cup`, `eq:ordered-insertion`, `eq:brace-summand`, `eq:right-brace`.
The graded tensor convention is essential: applying a degree-d map after N
letters contributes (-1)^(Nd).

Write B(f;Y) = f{y_1,...,y_c}, B(f;empty) = f. Set

    a_i = |y_i|-1,       A_i = a_1+...+a_i,       A_0 = 0.

The two identities, with every sign specified, are

    B(f cup g;Y)
      = sum_{i=0}^c (-1)^(|g| A_i)
          B(f;y_1,...,y_i) cup B(g;y_{i+1},...,y_c),                 (C)

and, for c >= 1 and d=|f|,

    delta B(f;Y)
      = B(delta f;Y)
        - sum_{i=1}^c (-1)^(d+A_{i-1})
            B(f;y_1,...,delta y_i,...,y_c)
        - sum_{i=1}^{c-1} (-1)^(d+A_{i-1}+|y_i|)
            B(f;y_1,...,y_i cup y_{i+1},...,y_c)
        + (-1)^(d a_1) y_1 cup B(f;y_2,...,y_c)
        - (-1)^(d+A_{c-1}) B(f;y_1,...,y_{c-1}) cup y_c.           (H)

The second sum is empty for c=1. These are exactly the left-word-length two
and one components of the derivation identity on T^c(sC), with

    M_1(sf)=s delta f,
    M_2(sf,sg)=(-1)^|f| s(f cup g),
    mu_{1,c}(sf;sy_1,...,sy_c)=s B(f;Y).

Representatives can be stabilized to positive input arity. All terms in (C)
have arity r+t+sum(n_i-1), stage p+q+sum(q_i). All terms in (H) have arity
r+sum(n_i-1)+1 and stage p+sum(q_i). Thus the required transports are
associativity identifications of these fixed tensor powers.

## 2. Descent of the differential

Interpret the displayed Hochschild differential first on representatives in
A. An individual internal product face does not define a map on A/E. The
**alternating total** does.

To prove this, replace one input by e in E. If it is an interior input, all
terms except its two adjacent product faces vanish by normalization. The two
remaining evaluations are equal by balancing over E, and their signs are
opposite. For the first input, the left E-action on the value cancels the
first product face: their signs are (-1)^(d+1) and (-1)^d. For the last
input, right E-linearity identifies the final face with the right action;
the exponents d+n+1 and d-n differ by 2n+1. This proves independence under
adding an arbitrary E-element to any representative. The same balancing
relations give an E-bimodule map. In particular the argument applies to
E=k.1, without an algebra structure on A/k.1.

This is an actual descent proof, not a claim that the separate product
faces descend. Choosing a linear splitting is allowed for a calculation;
its total is independent of that choice.

## 3. Cup compatibility from conjugation

### Right-end operators

Let F_N=M^N tensor_E A. A cochain f of degree d defines a family R_f by
applying f to the last r letters, with graded tensor sign, and multiplying
its distinguished coefficient into the final A-coefficient. On F_N, N>=r,

    R_f = (1^(N-r+p) tensor multiplication)
          (1^(N-r) tensor f tensor 1_A).

Families of fixed degree are identified when their maps agree for all
sufficiently large N. Composition is well defined on these equivalence
classes. Stabilization does not change R_f. Conversely, evaluating R_f on
words with terminal coefficient 1 recovers all sufficiently high
stabilizations of f. Hence f -> R_f is injective on the singular colimit,
including when some relative stabilization maps have kernels.

The cup formula gives, directly and with its displayed tensor signs,

    R_(f cup g) = R_f R_g.                                      (3.1)

There is no permutation of relative factors in this equality.

### Ordered insertions and their inverse

For Y=(y_1,...,y_c), let P(Y) insert the maps
bar(y_i)=(1^q_i tensor pi_E)y_i into words. The maps act in reverse list
order; the right offsets of their distinguished output letters increase
strictly. Sum over all admissible offsets. Extend the word map by the
identity on the final A-coefficient. Each fixed word has finitely many
admissible placements. P(empty)=1 and P(Y) has degree A_c.

Use the tensor coalgebra on the suspended cochain symbols sy_i, with
**deconcatenation in the displayed y-order**. For graded maps U,V, convolution
means

    (U*V)(Y) = sum_i (-1)^(|V| A_i)
                  U(y_1,...,y_i) V(y_{i+1},...,y_c).              (3.2)

P has map degree zero and a unique convolution inverse Q. Explicitly, Q(Y)
is (-1)^c times the weakly ordered insertion sum: the maps still act in
reverse list order, but each next right offset is at most the preceding one.
This inverse formula is finite inclusion--exclusion. In the coefficient of a
nonempty word in P*Q, split an offset sequence into its weak and strict
parts. Moving the boundary occurrence between those parts gives the same
ordered composition with the opposite sign; the alternatives are disjoint
because one comparison is strict and the complementary comparison is weak.
Only the empty sequence survives. The interval form of this cancellation is proved in the existing Lean
`gPB_gQB_telescope`; its form-valued specializations are
`cupBrace_middle_cut_telescope` and `cupBrace_all_split_slot_sums_whisker`.
The equality Q*P=1 also follows from uniqueness of an inverse in the
connected tensor coalgebra. No star-associativity theorem is needed here.

Regard R_f as a constant convolution map, supported on the empty word, of
map degree d. The ordered brace formula is precisely

    R_B(f;Y) = (Q * R_f * P)(Y).                                (3.3)

Indeed, its split with i output insertions has coefficient
(-1)^(i+d A_i), followed by Q's unsigned output insertion, R_f, and P's
input insertion. These are the three composites in `eq:brace-summand`.
Allowing slots beyond the arity and form stage adds pairs of identical
composites with opposite output-gap signs; cancelling those pairs recovers
the bounded formula. The cancellation holds on sufficiently long words,
which is exactly the equivalence relation used above. This is also the
content of `wApply_absBrace_eq_sum_conjOp` in the existing Lean development.

Associativity of convolution and P*Q=1 now give

    (Q*R_f*P) * (Q*R_g*P) = Q*(R_f R_g)*P.

Evaluate this at Y, apply (3.1), and use injectivity of R. Formula (3.2)
gives exactly (-1)^(|g| A_i), proving (C) for every c. In particular, the
four outer insertion lists and the crossed middle sums are all retained:
they are the four factors of Q*R_f*(P*Q)*R_g*P before the middle inverse is
cancelled. This is an alternative to individually transporting those four
lists into the existing finite cancellation theorem.

## 4. Differential compatibility for a square-zero complement

Choose an E-bimodule splitting A=E direct-sum J; this exists because E^e is
split semisimple. For this section give E direct-sum J the square-zero
product, so J^2=0. This temporary product is denoted m_0. No assertion is
made that the original multiplication has an ideal complement.

Split every cochain by its distinguished output coefficient, into an
E-valued part and a J-valued part. All the target identities are multilinear,
so it suffices to consider these parts separately.

For a J-valued cochain y, delta_0 y=0: every product of an input/form letter
with its terminal coefficient or with another letter is zero. For an
E-valued cochain e, identify its value with a word map

    h_e : M^n -> M^p

using M^p tensor_E E = M^p. Then bar(e)=0, and direct expansion of the two
surviving action faces gives

    bar(delta_0 e) = h_e tensor 1_M - 1_M tensor h_e.             (4.1)

Tensor products here are graded. In an ungraded evaluation, the second
summand has coefficient -(-1)^|e|. The bar of a p-form has its own factor
(-1)^p; this cancels the (-1)^p in the last action face. In the first
action face the total remaining exponent is |e|+1. All other faces have
E-valued distinguished coefficient and their bar is zero.

### All inserted arguments are J-valued

On F_N let b be the last bar face only,

    b(u_1...u_N tensor a)
       = (-1)^(N-1) u_1...u_(N-1) tensor u_N a.

It is the full right bar differential for m_0, since all internal products
of letters vanish. Direct expansion at the last r+1 letters gives

    [b,R_f] = -R_(delta_0 f).                                  (4.2)

This identity holds for both coefficient parts of f; it is not an assertion
that delta is an inner brace with a multiplication cochain.

For nonempty lists Y of J-valued cochains, the strict insertion sum satisfies

    [b,P(Y)] = (-1)^A_(c-1) P(y_1,...,y_(c-1)) R_(y_c).          (4.3)

Here the commutator sign uses |P(Y)|=A_c. To check (4.3), split the first
applied insertion according to whether its right offset is zero. At positive
offset, applying the last face before or after the insertion yields the same
composition; the graded commutator cancels the two copies. At offset zero,
the last face turns the barred distinguished output back into the terminal
J-coefficient. The other insertions are strictly to its left, so remain
exactly P of the prefix. The bar sign (-1)^q cancels the last-face sign
(-1)^q. Passing the degree-one face across the prefix gives (-1)^A_(c-1).
This accounts for every placement, including zero-length residual prefixes.

In convolution notation, put tau(sy)=R_y, with tau zero at other lengths.
It has map degree one. Thus (4.3) says [b,P]=P*tau, and differentiating
Q*P=1 gives [b,Q]=-tau*Q. Applying this graded derivation to (3.3), and
then (4.2), proves

    R_(delta_0 B(f;Y))
      = R_B(delta_0 f;Y)
        + (tau*(Q*R_f*P))(Y) - (-1)^d ((Q*R_f*P)*tau)(Y).

The two convolution coefficients are (-1)^(d a_1) and
(-1)^A_(c-1). These are the two end terms in (H). Every internal term in
(H) vanishes here: delta_0 y_i=0 and y_i cup_0 y_(i+1)=0. This proves
(H) in this case, without imposing a coefficient restriction on f.

### Exactly one inserted argument is E-valued

Let that argument be e=y_j. Every brace containing e is zero. Among the
terms of (H), only delta_0 e, its adjacent cups, and any applicable exterior
cup survive. The identity to prove reduces to

    B(f;...,delta_0 e,...)
      = [j>1] B(f;...,y_(j-1) cup_0 e,...)
        - [j<c] (-1)^|e| B(f;...,e cup_0 y_(j+1),...)
        + [j=1] (-1)^(d |e|) e cup_0 B(f;y_2,...,y_c)
        - [j=c] B(f;y_1,...,y_(c-1)) cup_0 e.                    (4.4)

Brackets indicate that the corresponding term is included only in that
case. The merged neighboring pair occupies one brace position.

Here is the cancellation behind (4.4). For a word map h:M^n->M^p, let
S_h(v) insert h with v letters to its right. Its tensor evaluation sign is
(-1)^((N-n-v)|h|) on a word of length N. Equation (4.1) gives the exact
map identity

    S_bar(delta_0 e)(v) = S_h_e(v+1) - S_h_e(v).                 (4.5)

Fix all other insertion placements in the brace formula. The allowed
positions for this occurrence form an interval, with strict endpoints on
the input side and weak endpoints on the output side. Summing (4.5) over
that interval leaves only its two endpoints. At the boundary between the
input and output families, the two endpoint composites agree and cancel,
because one additional output insertion contributes the minus sign in
`eq:right-brace`. The remaining endpoints are exactly these four types:

| Boundary met by h_e | Surviving composite | Coefficient in (4.4) |
|---|---|---|
| preceding inserted argument | replace y_(j-1),e by y_(j-1) cup_0 e | +1 |
| following inserted argument | replace e,y_(j+1) by e cup_0 y_(j+1) | -(-1)^|e| |
| first distinguished-coefficient boundary, j=1 | e cup_0 B(f;rest) | (-1)^(d |e|) |
| last distinguished-coefficient boundary, j=c | B(f;prefix) cup_0 e | -1 |

For a neighboring collision, removing e's separate slot and retaining its
neighbor's slot identifies the ordered composite with the unpermuted cup
formula. Splitting that composite at the E-valued coefficient reverses this
identification, so the boundary summands are counted once. There are no
nonadjacent collisions: argument order fixes the two ends of the allowed
interval. At a weak endpoint equality is included once, at a strict endpoint
it is excluded; (4.5) uses precisely the difference of those endpoint choices.

The minus sign at the upper/lower end is the subtraction in (4.5). Moving h_e
past the remaining suspended letter at the following-argument boundary gives
(-1)^|e|; moving it past f at the first distinguished boundary gives
(-1)^(d |e|). The remaining tensor signs are already those of the displayed
cup composites. Thus the table includes all signs, not just the ungraded
maps. It proves (4.4).

Multiplying (4.4) by (-1)^(d+A_(j-1)) recovers (H). For the preceding pair,
A_(j-2)+|y_(j-1)|=A_(j-1)+1; this accounts for its positive coefficient
in (4.4). This also checks the two endpoints and c=1.

### At least two inserted arguments are E-valued

Every term in (H) is zero. Differentiating one argument leaves another with
zero bar. Merging a pair either leaves such an argument or merges two
E-valued cochains into an E-valued cochain, again with zero bar. An exterior
cup leaves an E-valued argument inside the remaining brace. This exhausts
all coefficient choices and proves (H) for m_0 at every c.

## 5. Return to the original multiplication

Let m_1 be the original product and nu=m_1-m_0 on the same E-bimodule.
Both products agree whenever either input is in E. Hence nu is a genuine
normalized binary cochain. The brace product star is independent of the
multiplication, and its associativity is an already established input
(the concrete absolute version is `UnitIdealCompl.singStar_assoc`).

The corestriction calculation of `eq:Hochschild-twist-corestrictions` gives

    D_1 = D_0 + [s nu,-]_star.                                 (5.1)

At tensor length one its components are the changes in the left form action,
terminal right action, and adjacent input products, with exponents
|f|+1, p, and |f|+i+1. At tensor length two its component is
(-1)^|f| s(f cup_1 g - f cup_0 g). Higher corestrictions vanish because nu
has two inputs and no output gaps. These calculations use only the ordered
formulas, not the desired derivation law. In particular, they can be used
here before applying the later general twisting theorem.

An inner graded commutator is a derivation of any associative graded algebra.
The square-zero calculation proves D_0 is a derivation of star, using (C),
(H), and the already closed other word lengths. Equation (5.1) therefore
proves the same for D_1. Its unary component is (H) for m_1. Alternatively,
the Maurer--Cartan equation follows from the associator difference, as in the
existing twisting lemma. No division by two is used, so all characteristics
are covered.

All operations in Sections 3--5 are balanced tensor compositions. Decomposing
by the idempotents of E retains every intermediate vertex; none of the
pairings permutes tensor factors. Thus the proof applies to split E and to
comparison bases without an algebra retraction. The temporary square-zero
product is defined using an E-bimodule splitting, not an algebra splitting.

## 6. Evidence, checks, and remaining formalization work

The general proofs are Sections 2--5. A finite sign check independently
expands the paper's differential, cup and ordered brace formulas:

- program: `experiments/keller-singular-hochschild-proof/operation_identity_audit.py`;
- backend: qpa-rust 0.1.0 through `import qpa`, over the exact rationals;
- run: `uv run python experiments/keller-singular-hochschild-proof/operation_identity_audit.py`;
- data: `data/keller-singular-hochschild-proof/2026-09-16-operation-identity-audit.json`;
- dual numbers: every basis cochain tuple with each (arity,stage) in
  {(1,0),(1,1),(2,0),(2,1)}, and 1,2,3 inserted arguments: respectively
  64,512,4096 checks of (H);
- the two-loop radical-square-zero algebra, Q[x]/(x^3), the two-vertex
  one-arrow path algebra, and that path algebra
  with the nonideal complement span(a,e_1-e_2): 32 fixed-seed cochain tuples
  at each of c=1,2,3 for each of (C),(H), per model;
- all 5,440 checks pass. The last 768 checks are a deterministic sample,
  not exhaustive. Tensor computations are finite rational bookkeeping;
  QPA supplies the actual algebra products.

The formalization code at checkpoint `2a3a80931` is unchanged. It still needs
Lean proofs of the full identities. The mathematical reduction now gives a
choice: finish its existing four-list cup assembly, or formalize (3.3) in an
algebra of eventual operators and use convolution. For (H), formalize the
square-zero coefficient decomposition and (4.5), then the four boundary
cases (4.4), and finally the already justified commutator perturbation.
The multi-argument unary calculation is not an appeal to the invalid full
multiplication-cochain shortcut.

`UnitIdealCompl` is specifically an **ideal** complement in the current Lean
source, not an arbitrary linear complement. A split basic algebra supplies
one by an augmentation at a vertex. The mathematical proof above also covers
arbitrary E-bimodule splittings by first using the square-zero product. This
scope difference must be kept explicit in a Lean translation.

The Wang, opposite/left comparison, bar-tower, Keller-map, and final zigzag
witnesses remain open in Lean. This audit supplies none of those witnesses.

## Canonical implications

- Supplement the September 7 operation repair with this proof. Claims 2,4,5,6
  keep their existing `proved/agent` status and scope.
- The absolute differential needs an explicit total-descent explanation;
  its individual quotient-product faces are not canonical maps.
- Replace the compressed compatibility paragraph in the live manuscript by
  the conjugation and square-zero cancellation arguments. Preserve the frozen
  formalization source.
- The owner explicitly waived subagent exposition reviews for this revision.
  Writer checks do not replace earlier independent review verdicts, and no
  new independent or owner correctness check is claimed.
