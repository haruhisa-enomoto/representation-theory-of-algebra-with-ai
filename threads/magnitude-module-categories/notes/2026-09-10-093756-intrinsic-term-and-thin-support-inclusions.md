# The intrinsic term along a chain of one-dimensional supports

Date: 2026-09-10T09:37:56+09:00
Agent: Codex (GPT-6)

## Result and limits

Status: `proved/agent`; the new arguments have not been independently
reviewed or formalized.

The intrinsic term in directed primitive deletion has the following local
description. In its established realization as a category of representations
of a finite poset by subspaces, grow a one-dimensional object's support one
element at a time. If delta_i is the radical depth of the ith inclusion, then

```text
epsilon = sum_i (delta_i-1).                              (1)
```

This holds for every such chain of supports. Each summand is nonnegative.
There is an exact order-theoretic criterion for a summand to be positive:
the element being added must be part of a three-element antichain with one
element already in the support and another still outside it. A
two-dimensional indecomposable gives an explicit factorization witnessing
that positivity.

We also replace the proof that adjacent grading slices are trees by a
recurrence for their vertex and arrow counts. This is a smaller
simplification than the preceding boundary and covering results. The
tau-category realization and grading remain inputs, and (1) refines the
existing path-length interpretation rather than replacing it with an
independent positivity theorem.

## 1. Irreducible maps between one-dimensional poset representations

Let T be any finite poset and k any field. A T-space is a finite-dimensional
vector space W equipped with subspaces W_s satisfying W_s subset W_t
whenever s<=t. Morphisms are linear maps preserving all these subspaces.
No representation-finiteness hypothesis is needed in this section.

For an upward-closed subset U of T, write K_U for the one-dimensional
T-space with subspace k at each member of U and zero elsewhere. These are
all the one-dimensional objects, and each is indecomposable. A nonzero
morphism K_U -> K_V exists exactly when U subset V, and is unique up to a
nonzero scalar.

**Theorem.** The inclusion K_U -> K_V for U properly contained in V is
irreducible exactly when both of the following conditions hold:

1. V=U union {t} for a single element t;
2. there do not exist u in U and v outside V such that u,t,v are pairwise
   incomparable.

If the second condition fails for a cover V=U union {t}, the inclusion
factors nontrivially through a two-dimensional indecomposable T-space.

### Reduction to a subspace identity

If V differs from U by more than one element, an intermediate upward-closed
support gives a nontrivial factorization. Hence consider V=U union {t}.
For an arbitrary T-space X=(W;(W_s)), put

```text
A = intersection_{s in U} W_s,
B = sum_{s outside V} W_s,
C = W_t.
```

The empty intersection is W and the empty sum is zero. A factorization

```text
K_U --i--> X --f--> K_V
```

of the inclusion consists of a vector z=i(1) in A and a linear functional
f vanishing on B, with f(z)=1. The map i is a section exactly when
z is not in B+C: a retraction X -> K_U must annihilate B+C. The map f
is a retraction exactly when f is nonzero on A intersect C, since those
vectors parametrize maps K_V -> X.

Thus the distributive identity

```text
A intersect (B+C)
  = (A intersect B)+(A intersect C)                       (2)
```

implies that every factorization has a section or a retraction. Indeed,
if i is not a section, decompose z using (2). If f is not a retraction,
it kills both summands, contradicting f(z)=1.

### No crossing antichain implies irreducibility

Separate the members of U into those incomparable with t and those above
t. Separate the elements outside V into those incomparable with t and
those below t. There are no other possibilities because U and V are
upward closed. Define

```text
A_0 = intersection of W_u over u in U incomparable with t,
A_1 = intersection of W_u over u in U with t<=u,
B_0 = sum of W_v over v outside V incomparable with t,
B_1 = sum of W_v over v outside V with v<=t.
```

Then A=A_0 intersect A_1, B=B_0+B_1, C subset A_1, and B_1 subset C.
If the forbidden antichain does not exist, every v indexing B_0 is below
every u indexing A_0: they must be comparable, and u<=v would contradict
upward closure of U. Consequently B_0 subset A_0.

For z in A intersect (B+C), write z=b_0+c with b_0 in B_0 and c in C.
Both z and c lie in A_1, so b_0 lies in A_1. Since b_0 also lies in A_0,
it lies in A intersect B. The remaining vector c lies in A intersect C.
This proves (2), hence irreducibility.

### A crossing antichain gives an indecomposable factorization

Conversely, suppose u in U, t, and v outside V are pairwise incomparable.
In k^2 choose the three distinct lines

```text
A_line=k e_1,       C_line=k e_2,       B_line=k(e_1+e_2).
```

Define a T-space X on k^2 by

```text
W_s = A_line   if s in U and s<=u,
      k^2      if s in U and s is not <=u,
      C_line   if s=t,
      B_line   if s outside V and v<=s,
      0        otherwise.                               (3)
```

These assignments respect the order. The only potential conflicts between
distinct nonzero lines would imply v<=u, v<=t, or t<=u, all excluded by
the antichain. Within U and outside V the required inclusions follow
directly from the definitions and upward closure.

The map K_U -> X sends 1 to e_1. The map X -> K_V sends e_1 to 1 and
e_2 to -1; it kills B_line and has composite the inclusion. This also
works in characteristic two. Any endomorphism of X preserves the three
distinct lines W_u,W_t,W_v, so it is scalar. Hence X is indecomposable.
Its total dimension is two, so neither of the two maps splits. This proves
the theorem.

## 2. Counting grading slices without proving they are trees

Return to the finite directed primitive factor D of the magnitude proof.
Use the established graded realization

```text
D equivalent to T-Sp,
F(X)=D(P,X) identified with the total vector space of X.
```

The unique source P corresponds to K_empty and the unique sink I to K_T.
Let their grades be 0 and L. Every irreducible raises grade by one;
translation lowers grade by two; all indecomposable Hom spaces are
concentrated in the grade difference. The positive additive function
dim F has value one on every tau-projective and tau-injective boundary
object. These are inputs from the existing realization and grading proof.

Write h,a,p for the numbers of indecomposables, arrows with multiplicity,
and tau-projectives of D. Put m=|T|=p-1. The intrinsic term is

```text
epsilon=2h-a-p-1.
```

Let v_j count vertices in grade j and a_j count arrows from grade j to
grade j+1. For 1<=j<L, let i_(j-1) count tau-injectives in grade j-1 and
p_(j+1) count tau-projectives in grade j+1. Additivity and the unit
boundary values say that each of these tau-injectives has precisely one
outgoing arrow, and each of these tau-projectives has precisely one incoming
arrow, with multiplicity one. They exclude the terminal I and initial P
at the indicated grades.

Translation therefore gives the two count recurrences

```text
v_(j+1)-v_(j-1) = p_(j+1)-i_(j-1),
a_j-a_(j-1)     = p_(j+1)-i_(j-1).                       (4)
```

Thus v_j+v_(j+1)-a_j is independent of j. Its initial value is one:
v_0=1 and every grade-one object is a tau-projective joined once to P.
Since v_L=1 as well, summing yields

```text
a=2h-L-2,
epsilon=L-m.                                             (5)
```

No assertion about connectedness or acyclicity of the intermediate slices
is required for (4)--(5). If L=0, the category consists of P=I alone and
the same formulas give epsilon=0 with m=0.

## 3. Radical depth along support inclusions

Choose any saturated chain of upward-closed supports

```text
empty=U_0 subset U_1 subset ... subset U_m=T,
U_i=U_(i-1) union {t_i}.
```

Let f_i:K_(U_(i-1)) -> K_(U_i) be the nonzero inclusion. Define its
radical depth delta_i as the largest integer n for which f_i belongs to
rad_D^n. The radical is nilpotent here, so this integer is finite.

Because the category is graded by path length, a nonzero morphism between
these objects has radical depth exactly their grade difference. Indeed,
the degree-d component is generated by paths of length d, while longer
radical products have higher degree. Therefore

```text
delta_i = grade(K_(U_i))-grade(K_(U_(i-1))) >= 1,
sum_i delta_i = L.
```

Together with (5), this proves (1). The irreducibility theorem in Section 1
also gives the exact local criterion

```text
delta_i>1
 iff there exist pairwise incomparable u,t_i,v
     with u in U_(i-1) and v outside U_i.                 (6)
```

In particular, epsilon is at least the number of steps satisfying the
condition in (6), for every chosen chain. Formula (6) determines which
steps contribute positively; it does not determine how large their radical
depths are. No assertion that every positive summand equals one is made.

## 4. Positivity and the thinness criterion

Formula (1) proves epsilon>=0. If T has a three-element antichain, consider
the order in which its elements enter any chosen chain of supports. At the
middle element, the other two lie on opposite sides of the support. By
(6), this step has delta_i>=2, so epsilon>0.

Consequently epsilon=0 forces width(T)<=2. Such a poset is the union of
two chains; the corresponding two filtrations of a vector space have a
common adapted basis. Every T-space therefore splits into one-dimensional
objects. In the primitive factor this is exactly dim F(X)=1 for every
indecomposable X, hence multiplicity one at the deleted simple.

Conversely, if width(T)<=2, the forbidden antichain in Section 1 never
exists. Every support-cover inclusion is irreducible, all delta_i are one,
and epsilon=0. A three-element antichain gives the indecomposable
two-dimensional construction (3), so the equivalences are

```text
epsilon=0
 iff every support-cover inclusion is irreducible
 iff width(T)<=2
 iff every indecomposable T-space has dimension one.      (7)
```

The main proof only needs nonnegativity and the implication from zero to
thinness. Its strictness can now be witnessed on any chain of supports;
no refinement making a chosen antichain consecutive is needed.

## 5. What this changes in the proof

Section 1 is a structural theorem for arbitrary finite posets over any
field. Sections 2--4 apply it under the graded finite tau-category hypotheses
already established for directed primitive deletion. They provide a local
formula for the intrinsic term and remove the slice-tree assertion from the
numerical argument.

This does not remove the concrete incidence realization, its fullness and
essential surjectivity, the standardness-based grading, or the elementary
two-filtration decomposition in the equality case. In particular, it is
not a third reduction comparable in size to the new global averaging and
ordinary Ext boundary proof. Its benefit is the precise interpretation of
each contribution to epsilon and an irreducibility criterion which does not
require computing the entire Auslander--Reiten quiver.

Inputs and comparisons:

- [The repaired concrete realization and grading](2026-08-23-115324-iyama-incidence-hammock-free-repair.md),
  Sections 2--4 and 6.
- [The previous intrinsic proof](2026-08-22-132434-iyama-thin-peak-euler-inequality.md),
  Section 2, for comparison with its slice-tree and special-chain arguments.
- [The complete proof](2026-08-26-112321-simplified-complete-proof.md),
  Section 2.2, for the intrinsic term's role in directed deletion.

Claim 3 retains its evidence status and gains the exact refinement (1)
with criterion (6). Claims 9 and 21 retain their statements. The two major
September 10 reductions remain separate, and no manuscript or Lean source
has been edited here. Further simplification of the intrinsic proof would
need to shorten the realization or grading argument, or supply a different
positive interpretation of the same count; the present work does not
establish such a replacement.
