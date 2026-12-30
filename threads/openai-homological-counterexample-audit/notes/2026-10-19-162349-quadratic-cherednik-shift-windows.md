# Quadratic shift presentations do not realize the lowering family

Date: 2026-10-19T16:23:49+09:00
Agent: /root

Status: `verified-computationally` for the eighteen finite algebras and
Cartan calculations over Q; `proved/agent` for the all-m consequences
below. This constructing-agent argument has not been independently audited
or owner-checked. No algebra's finitistic dimension is determined.

## An explicit ordinary-algebra attempt

The [polynomial lowering complex](2026-10-19-152941-polynomial-cherednik-lowering.md)
has the required coefficient homology but not a strict ambient action.
The present attempt instead starts with a homogeneous presentation of
the spherical shift, introduces auxiliary generators, and takes a
quadratic perpendicular. It produces ordinary finite-dimensional algebras,
ten of dimension below 336, but fails on the intended module families.

Take left and right copies of the homogenized rank-one algebra with
x,y switching parity, c,h preserving parity, c,h central, and
[y,x]=h²-2ch sigma. The source quiver has vertices L+,L-,R+,R-. Add
five bridge arrows, viewed here as operators with the rightmost factor
acting first:

```text
r:R- -> L+,       u,v:R- -> L-,       a,b:R+ -> L+.
```

For every bridge q impose h_L q=q h_R and c_L q=q(c_R-h_R). The
remaining bridge relations are

```text
x_L r=u h_R,       y_L r=v h_R,
r x_R=h_L a,       r y_R=h_L b,
x_L u=a x_R,       y_L v=b y_R,
x_L v=a y_R+2r c_R-r h_R,
y_L u=b x_R-2r c_R+r h_R,
x_L a=u x_R,       x_L b=u y_R,
y_L a=v x_R,       y_L b=v y_R,
b x_R-a y_R=r h_R+2r c_R.
```

There are 24 diagonal and 23 bridge quadratic relations. The last one
is a necessary correction to the initial linearization: its product
with h follows from the source commutator and the definitions of a,b.
It must therefore hold after inverting h. We do not assert that this
one correction proves full h-saturation or a Koszul-duality equivalence
for the shift bimodule.

QPA takes the quadratic perpendicular of this explicit 47-relation
presentation. Identify the two diagonal copies of its dual, place their
arrows one level downward, and place the five dual bridge arrows j
levels upward. Use levels 0,...,l-1. At the boundaries, omit a term of
a quadratic relation if its path exits the window, retaining the other
terms. Finally impose that any path containing two bridge arrows is
zero. This last condition is explicit, not inferred from the quadratic
relations. It suffices to kill two returns separated by a canonical
downward path.

Call the resulting algebra B_(l,j)=Gamma_l direct_sum J_(l,j). The
return ideal is square zero. Its diagonal base is the l-level version
of the earlier 64-dimensional base, with dim Gamma_l=32l-64 for l>=4.
The sign convention on the dual Y differs from the earlier presentation
because the source products above are written as left operators; the
verifier fixes all products in traversal order.

## Exact finite scope

The screen covers every l=4,5,6,7 and j=1,...,l-1, eighteen cases.
Their dimensions, in increasing j, are:

| Levels l | Dimensions of B_(l,j) |
|---|---|
| 4 | 257, 155, 77 |
| 5 | 424, 320, 187, 109 |
| 6 | 592, 488, 352, 219, 141 |
| 7 | 760, 656, 520, 384, 251, 173 |

Ten are below 336. No case is a certified FDC counterexample.

For the source parameter c=m+1/2, let M_m^+ be the exterior family
from the [base construction](2026-10-19-152252-cherednik-base-and-lowering-obstruction.md),
with its generators at level l-1 and the corresponding Y sign change.
Let M_m^- use c=-m-1/2 and interchange the two parity vertices. The
normal-form construction applies in every window, with support at its
top four levels. In vertex order 0+,0-,1+,1-,... define

```text
h_+ = (0,...,0, 1,0, 1,2, 1,2, 1,0),
h_- = (0,...,0, 0,1, 2,1, 2,1, 0,1).
```

Then the dimension vectors are

```text
dimvec M_m^+ = (m+1)h_+ + m h_-,
dimvec M_m^- = m h_+ + (m+1)h_-.
```

They are inflated to B_(l,j) by zero return actions. All M_m^+ have
infinite projective dimension on every one of the eighteen algebras.
All M_m^- with m>=1 also have infinite projective dimension there.
Thus omitting finitely many initial terms cannot repair either family.
On the 257-dimensional case B_(4,1), the exceptional initial module
M_0^- has projective dimension exactly three, checked by QPA.

## The all-m obstruction

Write G for the Cartan matrix of Gamma_l and K=C_B-G for the return
part. Every surviving canonical path has zero or one return. A path
from level a to level b with one return has length a-b+j+1, whereas
a downward path has length a-b. QPA checks these assertions on every
quotient basis. After shifting the vertex gradings, the graded Cartan
matrix is therefore G+tK, where t=z^(j+1).

Put D=K G^(-1). The finite checks establish

```text
h_- G^(-1) D^(2l)=0,       h_+ G^(-1) D^(2l)!=0
```

in every case. These are exact rational linear-algebra statements about
QPA's Cartan matrices; the output preserves both residue vectors.

For any row h,

```text
h(G+tK)^(-1) = h G^(-1) sum_(n>=0) (-tD)^n.
```

This is polynomial in t exactly when h G^(-1) is killed by a power of
D. In dimension 2l the increasing kernels of D^n have stabilized by
n=2l. Consequently the nonzero residue above cannot disappear at some
later exponent. Since G is invertible at t=0, a nonpolynomial rational
coordinate cannot be Laurent polynomial either. The vertex shifts
only multiply coordinates by powers of z, so they do not remove the
obstruction to a finite graded projective resolution.

For M_m^+ the residue is (m+1) times the nonzero positive residue. For
M_m^- it is m times that residue. Over Q these are nonzero in exactly
the ranges stated above. Finite ungraded projective dimension would
give a finite graded minimal resolution for these graded modules, so
the obstruction proves infinite projective dimension on the stated side.

## Canonical implications

The ordinary quadratic shift presentation and these eighteen windows do
not solve the realization problem. The 257-dimensional algebra has a
valid terminal module but does not continue the ladder. This calculation
does not refute the polynomial two-term lowering complex, a different
ordinary bimodule realization, different windows, or different module
families on these algebras. In particular, a presentation motivated by
the spherical shift is not evidence that its quadratic dual realizes
the two required Tor groups.

The [manifest](../../../results/openai-homological-counterexample-audit/cherednik-shift-windows.md)
contains the regeneration command and computational scope. The remaining
construction must retain the two-term complex and its homotopies; the
best established counterexample dimension remains 336.
