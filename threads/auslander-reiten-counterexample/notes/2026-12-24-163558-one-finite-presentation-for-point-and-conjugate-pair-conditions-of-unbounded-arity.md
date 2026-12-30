# One finite presentation for point and conjugate-pair conditions of unbounded arity

Date: 2026-12-24T16:35:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [high extension test](2026-12-24-163338-testing-two-representations-against-each-other-by-all-high-extensions.md)
allows one finite list of defining equations and infinitely
many invertibility tests on pairs. We show how to use a
single such presentation even if the number of variables
and the equations vary without bound.

## 1. The input and output

Over a field k take a computable sequence of finite lists
of polynomial equations

    F_{i,1}(x)=⋯=F_{i,b_i}(x)=0,                x=(x₁,…,x_{d_i}).

The lengths may be unbounded. With each i also allow a
uniformly enumerable list of polynomials h_{i,j}(x,y) in
two such tuples. As before the coefficients are specified
by expressions in the integers and a fixed finite tuple
of scalars in k. Clearing nonzero scalar denominators
in a whole polynomial is allowed.

On an extension L/k consider this condition, with Ω an
algebraic closure of L.

> For some i, there is a solution x in Ω to the equations
> for i such that for **every ordered pair** of its
> L-conjugates x',x'', including repetitions, every
> h_{i,j}(x',x'') is nonzero.

Conjugates are images by automorphisms of Ω over L, so
the definition works for inseparable points as well.
There are connected ordinary and symmetric algebras over
k with GARC failure exactly on the extensions satisfying
this condition. Moreover whenever failure occurs, there
is a witness with no required Ext above degree two, that
is, with Extⁱ(M,M⊕regular)=0 for i>2 and infinite pd.

If the input has bounded arity and just one i, use the
commutative coordinate ring for the equations and test
the listed polynomials by pre- and postcomposition, as
in [the elliptic example](2026-12-24-163427-an-elliptic-function-field-and-a-rational-function-field-give-different-answers.md#1-testing-the-diagonal).
Here is how to deal with the arbitrary sequence. We will
build a finitely presented algebra and an enumerable list
of **pair tests** in the sense of the high extension test.
The only new device is to record finitely many arithmetic
operations in successively larger squares.

## 2. Four cycles of the same size

Start with the tensor product of four copies of
[the finitely presented cycle algebra](../../representation-at-infinity/notes/2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md#1-the-theorem).
In copy a write W_a for the cycle and e_a for its root
projection. The finite representations of a single copy
are sums of simple cycles of sizes N≥1 with scalar endomorphisms.
Use positions 0,…,N−1 with 0 the root and W acting by advance.
Therefore any finite module of the four copies is a sum of
tensor products of four such cycles with multiplicity spaces.
Indeed each subsequent action on a multiplicity space is
obtained by commutation with the preceding copies. In each
simple cycle the translates of the root and the powers
of W give all matrix units.

For each needed pair of copies a,b add a letter D_{ab}
satisfying

    [D_{ab},W_a W_b]=0,
    D_{ab} e_a = e_a D_{ab} = e_a e_b = D_{ab} e_b = e_b D_{ab}.

Use all six pairs. These equations force equality of the
four lengths in every nonzero summand. Indeed D_{ab} fixes
the simultaneous root and its translates. At the first
return of the shorter of two unequal cycles the equations
force zero on that same space. For equal lengths D_{ab}
is exactly the diagonal projection onto positions with
index a equal to index b. This follows by translating the
equation for e_a through W_a W_b. In particular there are
no free off-diagonal choices even between different lengths.

Write r=e₁e₂e₃e₄. Add a letter H which interchanges
copies 1,3 and 2,4 by conjugation on the finite list of
generators, with H²=1 and Hr=r. It is exactly the
corresponding interchange of positions with identity
on the multiplicity, since translates of r span. Thus we
have blocks, one per size N present, of the form

    (k^N)^{⊗4} ⊗ Z_N

over the working field. All specified operators so far
exist on every such block and have the given form.

## 3. Commuting entries of an arbitrarily large square

For each new array letter A require commutation with
the whole third and fourth copies and with D₁₃,D₂₄.
Commutation with the two copies already prevents mixing
sizes and makes their positions act as unused factors.
The two diagonal projections then force A to be diagonal
in both first positions: fixing a position of copy 3
turns D₁₃ into the projection onto that same position of
copy 1, and similarly for 2. Thus on size N the array is
a square of arbitrary operators

    A(t,s) on Z_N,                      0≤t,s<N.

For every two array letters, including a letter paired
with itself, impose

    [A,H B H]=0.

The positions of H B H are the last two. These finitely
many relations therefore say exactly that **all entries
at all positions of all arrays commute** on Z_N.
Conversely every such collection is allowed.

Take one value array X and a finite list of instruction
arrays P_ν which are orthogonal idempotents summing to one.
Let t be time and s a position in a row. Translates of
an array by W₁,W₂ read any fixed adjacent entry, for
example W₁⁻¹ X W₁ reads X(t+1,s). Away from t=N−1
impose

    X(t+1,s)=∑_ν P_ν(t,s) f_ν(X(t,s−1),X(t,s),X(t,s+1)).                (1)

The f_ν allow copying any of the three entries, constants
zero, one and the fixed field generators, negation, addition
and multiplication of two neighboring entries. Include
one further instruction which requires the current entry
zero and outputs zero. This uses P_check(t,s) X(t,s)=0.
Indices in the row are cyclic. To omit the update at the
last time, multiply the array equation by 1−W₁⁻¹e₁W₁.
Thus (1) and the check are fixed finite polynomial relations,
independent of N and i.

For any particular i choose an N and a fixed instruction
at every position, so that on simultaneous scalar entries
the first d_i slots of the first row are variables x
subject to exactly its equations. Here are details. Store
one variable per cell and leave enough unused cells for
intermediate expressions. Store constants by the constant
instructions. Adjacent cells can be swapped in one step
by choosing the two copy instructions, while all others
copy themselves. Thus two operands can be made adjacent
after making spare copies by copying to unused neighboring
cells. Compute the next expression at one of the two
positions while retaining the required earlier values in
their other copies. For each required equation use the
zero check on its final expression. This gives a finite
sequence of finite rows with unused positions ignored.
Pad by copies and unused cells to a square of any larger
size, including an extra time for the last check. Use
copies at the last row for the unused instruction labels.
Every solution can fill the square and conversely. This
procedure is effective. Take the sizes N_i strictly
increasing so unassigned sizes are decidable.

## 4. Choosing the size and the program by the tests

The word

    r_N = r W₁ ((1−e₁)W₁)^{N−1} r

is r on size N and zero at all other sizes: it asks for
the first positive return to position zero. The corner of
r_N reads Z_N. Conjugating an array by W₁,W₂ and compressing
by r_N on both sides gives any specified entry on Z_N,
zero elsewhere.

For each unassigned N test 1−r_N by precomposition. For
each assigned N_i and each cell test

    1−r_{N_i} + (the required instruction entry compressed to r_{N_i})

by precomposition. On a nonzero module passing with itself
these operators must be invertible. An idempotent is
invertible precisely when it is the identity. Thus on
every size present the prescribed instructions hold on
the entire multiplicity space. One can also require a
single size by testing φ↦φ−(r−r_N)φ r_N for every N.
This last condition is not essential.

Finally for each h_{i,j} test on the corner of the map
space from r_{N_i} to r_{N_i} by precomposition using
the first row entries for its first tuple and by
postcomposition using them for the second. Extend the
test by the identity on every other block. Explicitly
project φ to r_{N_i} φ r_{N_i}, use that projection
also for the constant monomial, and add back φ minus
its projection. These are allowed polynomial tests
on pairs and form a single enumerable list.

## 5. Checking the quantifiers over fields

Suppose a nonzero finite representation over L passes
with itself. Pick a size N_i present. Over Ω triangularize
the finite commuting family of entries on Z_{N_i}. This
can be done by taking common eigenvectors and passing to
quotients. At each simultaneous diagonal position (1)
and the fixed instructions give a scalar solution x.
All its L-conjugates occur. For example the joint
characters on diagonal entries are the composition
factors of the module over the commutative algebra of
entries, a multiset invariant under all these automorphisms.
In the endomorphism space of Z_{N_i} the diagonal entries
for a test are its values at **every ordered pair** of
characters, by taking the dual basis in reverse order on
the source and the ordinary triangular basis on the target.
Invertibility therefore implies the required pair condition.

Conversely let x satisfy the condition of §1. Use one
block of size N_i with multiplicity space L(x), finite
over L. Fill the square over that field and let all entries
act by multiplication. The joint characters have values at
the L-conjugates of x, including when the extension has
inseparable degree. Indeed on tensoring with Ω every
simple factor of the coefficient ring is a copy of Ω
given by an L-embedding. Thus all pair tests pass by
triangularization. Apply [the high extension test](2026-12-24-163338-testing-two-representations-against-each-other-by-all-high-extensions.md#5-excluding-other-counterexamples)
in both directions. This proves the result.
