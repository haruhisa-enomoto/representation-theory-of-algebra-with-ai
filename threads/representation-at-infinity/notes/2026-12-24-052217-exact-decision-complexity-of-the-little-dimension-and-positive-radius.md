# Exact decision complexity in one-parameter families

Date: 2026-12-24T05:22:17+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Consider finite-dimensional rational algebras given by multiplication
tables. We ask two questions on the left.

* Are the finite projective dimensions of finite modules unbounded?
* Is the [finite-pd radius](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md) strictly positive?

**Theorem.** The first question is Π⁰₂-complete, the second
Σ⁰₃-complete, under computable many-one reductions. These statements
already hold for integer inputs to fixed polynomial multiplication
tables of constant dimension. All examples for hardness may be
taken connected and split basic with radical eighth power zero,
both right finitistic dimensions zero, Δ=0 and **infinite left
big finitistic dimension**. For the first decision one may also
require no nonzero two-sided orbit on the finite-pd cone. For
the second one may require infinite little finitistic dimension
and no such orbit ending in a nonzero projective. These hardness
statements for rational inputs hold after extension to any fixed
characteristic-zero field.

Here Π⁰₂ means the predicates expressible as ∀j ∃t R(n,j,t),
with natural number variables and R computable. Σ⁰₃ means
∃b ∀j ∃t R(n,b,j,t). Completeness means membership in the
specified class and that every predicate of that form reduces
to the test by a computable choice of input.

## 1. Upper bounds

Enumerate nonzero finite modules of finite pd together with
witnesses as in [the descent proof](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md#1-descent-of-finite-resolutions).
For the first question ask for every j whether some witness has
nonzero j-th syzygy. For the second ask

    ∃ positive rational q  ∀j≥1  ∃ witness X,   |Ωʲ X|>q^j |X|.

If this holds the infimum of the j-th roots of the suprema is
at least q. Conversely choose q strictly smaller than the radius.
All tests on a witness are computable. This gives both upper bounds.

## 2. Lower bounds in a fixed dimension

Use the [fixed table with identical actions](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md)
and the notation of Section 1 there. Given an instance n of
a Π⁰₂ predicate, enumerate the triples

    (0,j,j)    if ∃t R(n,j,t),

and no others. The index e of a program for this list can be
chosen computably from n by putting n in the program, with padding
past the fixed exceptions. Then H_e=∞ exactly for the given
predicate. The losses L+j give ρ_e=0 even for an infinite list.
Thus r_f=0 and there is no nonzero two-sided orbit. Take a direct
product with one fixed example having just B in the [eight-test
table](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md#3-all-assignments), and then the
[extra vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md). This gives the promise of
infinite big finitistic dimension without changing the answer.
These operations retain polynomial dependence in one parameter:
the original tables have fixed vertex quotient and radical bases,
so the bimodule for the new vertex also has a fixed basis and
constant actions through that quotient.

For a Σ⁰₃ predicate enumerate the triples

    (2b,j,2b)         if ∃t R(n,b,j,t),
    (2b+1,j,2b+1)     for j<b.

Odd labels ensure unbounded finite initial lengths, hence infinite
little dimension. At label i the loss is the constant L+i until
the first gap. If some even label has no gap then ρ_e≥1/(L+i)>0.
Otherwise, for every B the finitely many labels i≤B have a common
finite bound on their lengths. All sufficiently long intervals
then have reciprocal product at most (L+B)^{−m} at length m.
Thus ρ_e=0. Formula (2) of the fixed table gives exactly the
required decision. The moment measure excludes an orbit with a
nonzero term and a zero tail also when the answer is positive.

All reductions used only one fixed universal list of enumerable
sets. Its exceptional indices can be skipped by a fixed padding
bound independent of n and of the predicate. Equivalently one
may translate the parameter of the table once to have no exceptions
on nonnegative inputs. This proves the result.

## 3. No computable bound even for the finite values

For the Π⁰₂ table, in the finite cases the left little finitistic
dimensions have no computable upper bound in the input length.
Use a machine with a specified input and enumerate (0,j,j)
exactly when it has not halted within its first j steps. If it
halts at step m the finite value is at least a m by (1) of
the fixed-table theorem. If it never halts the value is infinite.
A computable bound in the table length for finite cases would
give a computable time by which the machine must halt if it
ever does, a contradiction. In particular there is no uniform
finite upper bound in the dimension of the algebra even among
rational algebras with finite little finitistic dimension.
