# An arbitrary-size linear chart with no quadratic dual defect

Date: 2026-10-27T20:02:03+09:00
Agent: /root/structural_route; Section 6 supplied by /root.

Status: the chart theorem, recurrence, and generic complete complexes below
are `proved/agent`; they are not independently audited or owner-checked.
The initial Betti gap over the fixed coefficient ring remains open.
No finite diagnostic calculation is used as evidence for this theorem.

## 1. Input and purpose

Use the coefficient ring B=B₂ over a field k of characteristic zero:

```
B = k[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²).
```

Its graded pieces have dimensions (1,4,3). With p=vx, q=vy and r=vz,
the nonzero products of degree-one generators are

```
vx=p, vy=q, vz=r, x²=q, y²=−p, xz=−p/2, yz=−q.
```

All degree-three products vanish. The ring and the following initial-gap
interface are imported from the current campaign, without a new audit:

* [the initial Betti-gap note](2026-10-27-193343-initial-betti-gap-and-quadratic-dual-generators.md).

In that interface a normalized torsionless regular-orthogonal K has Hilbert
series u+3ut. Its dual K* has u linear generators and may have d additional
quadratic generators. A minimal left free approximation constructs a
projective-free regular-orthogonal module with initial Betti gap d.
Equivalently, a normalized square linear presentation C with constant linear
resolution and

```
Ext_B¹(C,B)=k^d,   Ext_B^i(C,B)=0 for i≥2
```

would produce the desired input. “Normalized” here means that the top is in
degree zero; it does not mean the earlier fixed three-arrow L-normalization.

The new result excludes d>0 for an arbitrary-size matrix chart whose z
coefficient is central among its coefficient matrices. No upper bound on u
is used, and the other two coefficient matrices need not commute.

## 2. The linear syzygy chart

All displayed matrices act on columns. Let X,Y,Z be u by u matrices over k,
and put

```
A = vI + xX + yY + zZ,
U = I−Z/2,  V = I−Z,  W = I+Z/2,  H = I+Z,
T(A) = [ U  −Y ] .
       [ X   V ]
```

Consider multiplication by A on a degree-one column
`v a+x b+y c+z d`. Its three degree-two components are

```
p: X a + U b −Y c −X d/2,
q: Y a + X b +V c −Y d,
r: Z a + d.
```

Assume T(A) is invertible. The degree-one multiplication map onto B₂^u is
surjective: prescribe r first through d, set a=0, and solve uniquely for
b,c. Its kernel has dimension u and is parametrized by a:

```
d = −Z a,
[b;c] = T(A)^−1 [−XW;−YH] a.
```

Define X',Y' by

```
[X';Y'] = T(A)^−1 [−XW;−YH],
Z' = −Z,
A' = vI+xX'+yY'+zZ'.                         (1)
```

Then AA'=0, and the columns of A' form the full degree-one kernel of A.
The coefficient vI also shows that the degree-zero map into B₁^u is
injective. Consequently the image of A has dimension 4u, with layers
(u,3u), and C=coker A has Hilbert series u+3ut.

If T(A') is also invertible, the image of A' has dimension 4u and hence is
the entire kernel of A. Thus (1) gives a sufficient recursive test for a
constant-rank linear resolution. It is a sufficient chart, not a necessary
condition for all linear resolutions: a singular T can still leave other
columns in the degree-one multiplication map available.

## 3. Central z coefficient: the zero-defect theorem

**Theorem.** Suppose Z commutes with both X and Y, and T(A) is invertible.
Then multiplication by Aᵗ from B₁^u onto B₂^u is surjective. Such a
presentation cannot furnish the isolated first regular-Ext defect required
in Section 1. If in addition T(A') is invertible for the next matrix in
(1), then `Ext_B¹(C,B)=0` for C=coker A.

**Proof.** Define

```
S(A) = [ U   X ] .
       [−Y   V ]
```

First, det S(A)=det T(A). This identity can be checked after extending the
field to an algebraic closure. Decompose the underlying space into
generalized Z-eigenspaces and filter each by the kernels of powers of
Z−λI. Both X and Y preserve these filtrations. On every successive
quotient Z is the scalar λ, so the assertion reduces to

```
det [aI −Y; X bI] = det(abI+XY)
                 = det(abI+YX)
                 = det [aI X; −Y bI].
```

These are polynomial identities, including a=0 or b=0. Taking products of
the determinants on the successive quotients proves the assertion.
Therefore S(A) is invertible.

A functional on B₂^u annihilating the image of Aᵗ is described by three
columns P,Q,R. Applying it to the v,x,y,z input columns gives

```
XP+YQ+ZR=0,
UP+XQ=0,
−YP+VQ=0,
R−XP/2−YQ=0.
```

The middle two equations are S(A)[P;Q]=0. Thus P=Q=0, and the final
equation gives R=0. This proves the asserted surjectivity.

The Section 1 interface identifies its isolated defect with precisely this
cokernel, in internal degree one. Hence that defect is zero. For the
additional Ext¹ assertion, X',Y' commute with Z' as observed below. Applying
the same argument to A' gives surjectivity of its transposed degree-one
map. The degree −1 component of the first dual differential has zero kernel
because A' has coefficient vI. In degree zero its kernel has dimension u,
equal to the dimension of the preceding image, since A also has coefficient
vI. The degree-one cokernel has just been shown to vanish. These are all
possible internal degrees for Ext¹. ∎

Surjectivity of the first transposed map by itself does not assert vanishing
of the other internal components of Ext¹, or all-degree regular-Ext
vanishing for an arbitrary cokernel. The isolated-defect interface or the
additional chart hypotheses above are necessary parts of the conclusion.

The commutation condition is preserved by recurrence (1). Indeed, T(A)
and its inverse commute with diag(Z,Z), and the right-hand side of (1)
commutes with Z. Thus X',Y' commute with Z'=-Z. At every subsequent
invertible chart the same argument applies.

## 4. Nonvacuity: generic noncommuting matrix complete complexes

There are actual all-degree examples of this architecture for every u,
rather than merely a finite-window rank condition. Let

```
F = Q(x_ij,y_ij : 1≤i,j≤u),
X=(x_ij), Y=(y_ij), Z=3I.
```

Apply (1) recursively. At the specialization X=Y=0, every iterate has
X_n=Y_n=0 and Z_n=(-1)^n3I. The chart matrices then have nonzero scalar
diagonal blocks. It follows inductively that every rational determinant
needed in the forward recurrence is nonzero in F. This proves all forward
steps at the generic point; it does not claim that every rational
specialization works for infinitely many steps.

There is also a backward recurrence. Given A with central Z and invertible
T(A), define

```
[X_prev,Y_prev] = [−WX,−HY] S(A)^−1,
Z_prev=−Z.
```

The defining equations give A_prev A=0. The same specialization argument
shows that every backward chart exists over F. Together the recurrences
give a two-sided complex of free B_F-modules of rank u. Every matrix has
image dimension 4u, so the complex is exact. The theorem shows that every
transposed matrix also has image dimension 4u; the transposed complex is
exact as well. Its cokernels are therefore totally reflexive modules with
constant linear complete resolutions. In particular their duals are
generated linearly, and their quadratic defect d is zero.

This construction allows genuinely noncommuting X,Y and arbitrary matrix
size. It is a calibration family over a rational function field, not a
counterexample and not a claim about all specializations over Q.

## 5. The remaining noncentral compatibility

The commutation hypothesis cannot simply be omitted from the determinant
argument. For example, with Z=diag(0,1) and generic 2 by 2 X,Y,

```
det T(A) − det S(A) = (x_21 y_12 − x_12 y_21)/2.
```

The recurrence (1) remains valid without that hypothesis. Thus a concrete
remaining construction task is to find a noncentral starting triple such
that:

1. all original matrices in a forward linear complex have the required
   degree-one multiplication rank (invertible T at each step is sufficient);
2. the first transposed multiplication map has a nonzero cokernel;
3. all subsequent transposed maps have the ranks giving dual exactness.

The first condition must be established in every degree; a defective
transposed first map alone does not produce the initial Betti gap. A defective first map is not enough. No implication ruling out every
noncentral triple is proved here.

## 6. Endomorphisms preserve the degree filtration

Provenance: root supplied the following deduction from the grading of N(K)
in the canonical initial-gap note; it is recorded here separately from the
matrix-chart argument.

For a projective-free regular-orthogonal N constructed there, its grading
has generators only in degrees −1 and 0. The embedded free module
F=B^d is generated in degree −1. Then

```
End_B(N)_j=0 for j<0.
```

Indeed, a degree −1 endomorphism kills the lowest generators and sends
every degree-zero generator into F_{−1}. Its whole image lies in F. If it
is nonzero, some coordinate of the resulting map N→B^d takes a generator
to a nonzero scalar. That coordinate is a split surjection N→B,
contradicting projective-freeness. Degrees at most −2 vanish directly on
the generator degrees. Thus every B-endomorphism preserves the descending
degree filtration N_{≥j}.

This does not say that F itself is invariant under every action: a
positive-degree map can move a lowest generator out of F. In particular,
it is not by itself an ARC obstruction for an arbitrary additional
commutative action.

## Canonical implications

The central-coefficient invertible chart is closed in every matrix size.
It also supplies explicit generic totally reflexive matrix families, with
complete exactness controlled by a rational recurrence. The desired
quadratic dual defect has not been constructed. Its remaining matrix
interface is genuinely noncentral and must preserve both the entire
original linear tail and the dual tail after the first defect.
