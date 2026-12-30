# Minimal submodules produce an elementary trace without a Loewy-two hypothesis

Date: 2026-09-16T22:21:52+09:00
Agent: /root
Status: proved/agent

## The existence theorem

Let A satisfy the split-basic, algebraically closed, rank-two
global-dimension-four negative-determinant hypotheses used in Claim 59.
Use right modules, with pd T_a=4, pd T_d=3 and P_d the shorter
indecomposable projective. Put M=rad P_d.

There is a nonzero nonprojective submodule H of M such that

    pd H<=2,       End_A(H)=k,

and evaluation

    Hom_A(H,A) tensor_k H -> A                         (1)

is injective. Consequently its image I is a nonzero square-zero ideal
in rad A, of projective dimension at most two on both sides. The
quotient criterion of Claim 62 applies.

One can take H of smallest k-dimension among the nonzero submodules
of M with projective dimension at most two. Such H has the stronger
properties:

- Every proper nonzero submodule of H has projective dimension three.
- Every proper nonzero quotient of H has projective dimension four.
- Its top is T_a^t for some t>0.
- Every nonzero map H->P with P projective is injective.
- Every submodule of H^n of projective dimension at most two
  belongs to add(H).

No cyclicity or Loewy-length-two assertion is made. In particular,
this existence theorem does not imply the terminal equality kappa m=xy
from the earlier Loewy-two route.

## 1. Choose a minimal submodule

The eligible family is nonempty because pd M=2. Choose H with the
smallest positive dimension in that family.

Every submodule of a projective has projective dimension at most
three: dimension shift in 0->N->P->P/N->0 and gl.dim A=4 prove this.
It follows that every proper nonzero submodule of H has projective
dimension exactly three.

The module H is nonprojective. Its Loewy length is at most that of
rad P_d, which is strictly smaller than the Loewy length of either
indecomposable projective.

If 0!=N is a proper submodule of H, the sequence
0->N->H->H/N->0, with pd N=3 and pd H<=2, gives pd(H/N)=4.
For example the nonzero final Ext of N shifts to Ext^4 of H/N.
This proves the assertions concerning submodules and quotients.

## 2. Maps into projectives and the endomorphism ring

Let f:H->P be nonzero, with P projective. Its image is a submodule
of a projective, so has projective dimension at most three.
The kernel sequence gives

    pd ker f <= max(pd H, pd(im f)-1) <=2.

A nonzero kernel would therefore be an eligible proper submodule
of H, contradicting minimality. Thus f is injective.

The same argument applies to a nonzero endomorphism of H, since
its image is a submodule of H<=P_d. Every nonzero endomorphism is
injective, hence invertible. End_A(H) is a finite-dimensional
division algebra over the algebraically closed field k, so is k.

## 3. Submodules of finite sums

We prove by induction on n that a submodule N<=H^n with pd N<=2
is a sum of copies of H.

Project N onto the last H-summand and let N_0 be the kernel.
The image is a submodule of a projective, of projective dimension
at most three. Thus pd N_0<=2. If N_0=0, the module N embeds in H;
minimality makes its image either zero or all of H.

If N_0!=0, induction supplies a copy of H in N_0, hence in N.
Any embedding H->H^n is a nonzero tuple of scalars because End(H)=k,
and therefore splits in H^n. After a scalar change of summand basis,
that copy is the first coordinate. Since N contains it,

    N = H direct_sum (N intersect H^(n-1)).

The second summand has projective dimension at most two, so induction
finishes the proof. This also establishes the claim when N_0 is a
sum of several copies: only one copy is needed at each step.

## 4. Evaluation is injective

Let L=Hom_A(H,A), and let N be the kernel of (1).
Its source is a finite direct sum of copies of H, and its image
is a right ideal of A. Therefore pd N<=2. Section 3 gives N in add(H).

Choose a basis of L. Any map H->L tensor_k H is then a tuple of
scalars. Composing with evaluation gives precisely the corresponding
linear combination of the chosen basis maps H->A. A nonzero map
H->L tensor_k H cannot therefore have image in the evaluation kernel.
Since every nonzero object in add(H) contains a copy of H, N=0.

The image I is nonzero because the inclusion H<=A is one of the
maps in L.

The remaining trace properties now follow by the elementary argument
of Claim 62. For completeness, H is an indecomposable nonprojective
module, so all maps H->A land in rad A. Every endomorphism of H
factoring through a projective is zero, since a nonzero one would
be invertible and make H projective. Thus HI=0 and I^2=0.

The dual of a projective presentation makes L a second syzygy.
Since the left global dimension is four, pd L<=2. The bimodule
isomorphism I~=L tensor_k H gives projective dimension at most
two on both sides.

## 5. The top is supported at a

Put H'=H e_a A. The quotient H/H' is supported only at d, hence
is semisimple, since there are no loops. Its projective dimension
is at most three. The kernel sequence gives pd H'<=2.

The submodule H' is nonzero: otherwise H itself would be a nonzero
semisimple sum of T_d, of projective dimension three. By minimality,
H'=H. Thus H is generated at a and has top T_a^t, t>0.

The radical layers below that top have not been controlled. If H has
Loewy length greater than two, its nonzero Loewy-two quotient has
projective dimension four by Section 1. It cannot simply replace H
in the earlier good-Loewy-two argument.

## A slightly more general mechanism

Sections 1--4 require only the following data: gl.dim A<=4, an
algebraically closed field, and a nonzero submodule M of a projective
with pd M<=2 and no nonzero projective submodule. The Loewy-length
argument verifies the last condition for M=rad P_d in the campaign.

This is why the existence argument uses the shorter projective and
global dimension four. A submodule of a projective has pd<=3, so
kernels of maps from a pd<=2 module again have pd<=2. The analogous
argument at a larger global dimension would not preserve the bound
two and is not asserted.

## Consequence for the campaign

The square-zero trace route no longer depends on proving that a good
cyclic or Loewy-two ideal exists. Every hypothetical negative example
in the stated dimension-four scope has the elementary trace (1).

The unresolved questions are now:

- Can lambda=dim(H tensor_A Hom_A(H,A)) be forced to vanish for
  at least one such minimal H?
- If lambda=0, can the quotient be used within the campaign scope?
  Claim 62's strengthened dimension statement shows that the quotient
  is necessarily of global dimension six when both projective
  dimensions are two; otherwise its degree-five connecting map may
  still require control.

The special top, Loewy-length and terminal-rank formulas for the earlier
cyclic ideals cannot be transferred to this H without proof. The
general trace-quotient theorem does transfer, because its hypotheses
are exactly the properties established above.

## Canonical implications

- Add the unconditional minimal-submodule existence mechanism as Claim 63.
- Use the minimal trace as the foreground route, with no good-Loewy-two
  existence assumption.
- Retain Claims 59--61 for their stronger conditional structure; their
  cyclic and Loewy-two assertions remain separate.
- The conjecture remains unresolved.
