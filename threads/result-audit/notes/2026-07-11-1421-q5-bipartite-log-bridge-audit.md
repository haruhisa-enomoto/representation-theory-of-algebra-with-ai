# Q5: bipartite faithful exp/log bridge audit

Date: 2026-07-11 14:21 JST
Agent: codex
Type: proof

## Verdict

**Pass with minor repair.**  As a formal combinatorial identity, the theorem

`log(sum_{n>=0}(n+1)! x^n) = sum_{n>=1} phi_{n+2} x^n/n`,

where `phi_M=#{u in S_M:u>=c_M}` for the alternating type-A Coxeter element,
independently reconstructs.  The final paper proof closes the two gaps flagged
in the earlier bridge memo: it gives a general essential-set computation and a
written first-failure renewal proof, without relying on the superseded scan
encoding.

The one correctness repair is an endpoint: the staircase lemma must say
`M>=3`, not `M>=2`.  For `M=2`, its displayed checkpoint ranges are empty,
although the upper cone above `c_2=(2,1)` has one element.  The cone-renewal
proposition handles `M=2` directly, and the logarithmic theorem uses
`phi_{n+2}` only for `n>=1`, hence only `M>=3`; no theorem coefficient changes.

Two exposition/scope clarifications are advisable.  The quiver interpretation
inherits the algebraically closed scope of the audited ORT dependency, whereas
the permutation identity itself is field-free.  Also, the closing remark's
"unique factorization" language should either be accompanied by the explicit
iteration map induced by the four failure types or softened to "renewal
partition"; the numerical theorem needs only the proved partition.

## Independent reconstruction

### 1. Staircase criterion

For `M>=3`, the alternating Coxeter element has one-line notation

`c_M=(3,1,5,2,7,4,...)`,

with the stated parity-dependent tail.  Its Rothe diagram consists, in each
applicable odd row `i=2t+1`, of the boxes `(i,2t)` and `(i,2t+2)`, together
with `(1,1)`.  For `M>=3`, `(1,1)` is not essential because `(1,2)` is the
box immediately to its right.  The southeast corners are therefore precisely
the two displayed families in the paper, truncated by their ranges.

With `r_w(i,j)=#{h<=i:w(h)<=j}`, Bruhat comparison gives
`u>=c_M` iff `r_u<=r_c` at the essential corners.  At `(2t+1,2t)`, this says
at least two of the first `2t+1` values exceed `2t`; at
`(2t+1,2t+2)`, it says at least one exceeds `2t+2`.  These are exactly
conditions `(A_t)` and `(B_t)`.

The exact source checked is William Fulton, *Flags, Schubert polynomials,
degeneracy loci, and determinantal formulas*, Duke Math. J. 65 (1992),
381--420: Section 3 defines the essential set as the southeast corners of the
Rothe diagram, and Lemma 3.10 proves that the essential ranks determine all
rank conditions.

For `M=2`, the sole diagram box `(1,1)` is itself essential.  This is the
exception omitted in the paper.

### 2. Bottom-run renewal

For a permutation `w in S_M`, let `j` be minimal, `2<=j<=M`, such that the
values `1,...,j` occupy consecutive positions.  Their pattern is prime: a
smaller bottom run inside it would contradict minimality.  Contracting this
factor to the value `1` gives an arbitrary permutation in `S_{M-j+1}`.
Conversely, inflating the value `1` by a prime pattern recovers `w` and its
minimal `j` uniquely.  Hence

`M! = sum_{j=2}^M p_j (M-j+1)!`.  (1)

No closure or representation-theoretic input enters this step.

### 3. Formal-series conversion

Let `B(x)=sum_{n>=0}(n+1)!x^n` and
`log B=sum_{n>=1}a_nx^n/n`.  Coefficient comparison gives

`B=1+2xB+x^2B'`.

Writing `A=sum a_nx^n`, logarithmic differentiation gives `xB'=AB`, so

`1-1/B=2x+xA`.  (2)

If `C=sum_{k>=1}p_{k+1}x^k`, recurrence (1) is exactly `CB=B-1`.
Comparing with (2) yields `p_2=2` and

`p_{n+2}=a_n` for every `n>=1`.  (3)

This verifies all shifts in the theorem.

### 4. Cone renewal by first failure

For an odd checkpoint `pos=2t+1`, set

- `g=#{i<=pos:u(i)>pos+1}`;
- `beta_1=[pos occurs in the prefix]`;
- `beta_2=[pos+1 occurs in the prefix]`.

Then `(B_t)` is `g>=1` and `(A_t)` is
`g+beta_1+beta_2>=2`.  Since a prefix of length `pos` cannot use only
`1,...,pos-1`, the union of the failure states is exactly

`(0,1,0), (0,0,1), (1,0,0), (0,1,1)`.

Their prefix value sets are respectively

1. `{1,...,pos}`;
2. `{1,...,pos-1,pos+1}`;
3. `{1,...,pos-1,y}`, with `y>=pos+2`;
4. `{1,...,pos-1}-{mu}` together with `{pos,pos+1}`.

For the first three types, identity or replacement of the exceptional large
value by `pos` identifies a prefix that passed all earlier checkpoints with an
element of the cone in `S_pos`.  The third type has
`M-pos-1` choices for `y`.  For the fourth type, appending the missing `mu`
gives an element of the cone in `S_{pos+1}`: its final `(A_t)` condition is
automatic, and conversely that condition forces the last entry of every such
cone element to be at most `pos-1`.  These maps are bijections.

Every unread suffix is arbitrary.  Thus an interior checkpoint contributes

`phi_pos (M-pos+1)! + phi_{pos+1}(M-pos)!`,

which supplies two consecutive summands.  At `pos=1`, the two failures
`u(1)=1,2` contribute `2(M-1)!`.  When `M` is even, the top checkpoint has
only `(A_t)` and contributes the `j=M-1` term.  Never failing contributes
`phi_M`.  The disjoint first-failure partition therefore gives, for `M>=3`,

`M! = 2(M-1)! + sum_{j=3}^M phi_j (M-j+1)!`.  (4)

For `M=2`, (4) is the direct equality `2!=2*1!`.

Subtracting (4) from (1) gives a triangular system, so
`p_j=phi_j` for all `j>=3`.  Equation (3) now proves the theorem.

### 5. Calibration and sequence identification

As calibration only, I exhaustively enumerated Bruhat order, the staircase
conditions, and bottom-run primes through `S_9`.  For `M=3,...,9`, all three
counts agree:

`2, 8, 44, 296, 2312, 20384, 199376`.

At `M=2`, the expected exception is visible: cone count `1`, prime count `2`,
and the uncorrected empty staircase test count `2`.  The cone renewal holds in
every enumerated rank.

OEIS A111537 records the values beginning
`1,2,8,44,296,2312,20384,199376,2138336,...` and exactly the formal generating
identity used here.  It does not, in the entry inspected on 2026-07-11, record
the upper-Bruhat-cone or faithful-subcategory interpretation.

## Novelty check

A targeted search for A111537 together with Bruhat order, Coxeter elements,
upper cones, and prime/bottom-interval-free permutations found the OEIS
generating identity and unrelated notions, but no prior source for either new
interpretation.  This supports the paper's cautious phrase "appear to be new";
it is not an exhaustive publication-level novelty certification.

## Reconciliation and scope

The final proof in `op_theorem.tex` should replace `M>=2` by `M>=3` in
`lem:staircase` and state the base `M=2` separately in the cone-renewal proof.
The theorem itself and every coefficient are unchanged.

The equality `phi_{m+1}=# faithful quotient-closed classes of bipartite A_m`
uses Q4's Schubert dictionary.  Because the two alternating orientations are
opposites, the paper may use the cone above its chosen `c_M`; the hereditary
faithful identity identifies the two profiles.  Under the exact source audit,
this module interpretation is currently certified over algebraically closed
fields.  The permutation/logarithmic theorem has no field hypothesis.

The earlier scan-encoding bijectivity is not a dependency of this proof and
remains irrelevant to the verdict.

## Proposed ledger changes

- Mark Q5 `pass with minor repair` and close Phase I with a consolidated audit
  report.
- Add `independently verified: codex 2026-07-11` to `op-invariance` row 16 and
  `faithful-coefficient` row 22, recording the `M=2` and field-scope repairs.
- Preserve the distinction between the proved identity, the plausible but not
  certified novelty claim, and the optional stronger factorization remark.
