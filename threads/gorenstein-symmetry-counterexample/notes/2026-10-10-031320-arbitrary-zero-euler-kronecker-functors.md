# Arbitrary zero-Euler Kronecker functors have no periodic object

Date: 2026-10-10T03:13:20+09:00
Agent: /root/regular_ext_construction
Status: `proved/agent`, not independently audited or owner-checked.
No matrix search, QPA computation, or expanded kernel allocation.

Let A be the ordinary r-arrow Kronecker algebra over any field k,
with r>=1. Let H:Perf(A)->Perf(A) be an enhanced exact perfect-kernel
functor whose action on K0(A) is zero. Then

    H^p(Z)=Z[t], p>=1, t an integer  =>  Z=0.            (1)

The projective images H(P_source) and H(P_sink) are initially arbitrary
and need not be isomorphic, proportional, or periodic. The result thus
closes the general zero-K0 fixed-object interface on wild Kronecker
algebras, including r=4, beyond the earlier normalized coefficient
theorem. It does not exclude arbitrary kernels with nonzero K0 action,
or analogous constructions over algebras with more vertices or relations.

The proof extends the actual Fitting-cone and recurrence method of
`/root/adjoint_construction`, recorded in
[the earlier normalized-coefficient theorem](2026-10-10-015012-normalized-kronecker-fixed-coefficients-are-zero.md).
The new steps are extraction of a common coefficient from an arbitrary
periodic object, the rectangular support bound, and the bounded-width
argument which does NOT require the coefficient itself to be periodic.

## 1. Conventions and elementary facts

Use right modules for r arrows from vertex0 to vertex1. Write P_0 for
the source projective, of dimension vector(1,r), and P_1 for the sink
projective, of dimension vector(0,1). An ordinary module M with vector
(a,b) has the standard projective presentation

    0 -> P_1^(ra) -> P_0^a direct_sum P_1^b -> M -> 0.   (2)

The map in (2) retains all actual arrow matrices of M. A functor applied
to (2) gives an actual cone, not only a K0 equality.

Since A is hereditary, every bounded derived object splits as a finite
sum of its cohomology modules placed in their cohomological degrees.
Further split those modules into indecomposables, using Krull--Schmidt.
For a nonzero bounded object Y define

    width(Y)=max{i:H^i(Y)!=0}-min{i:H^i(Y)!=0}.

A nonzero object with zero K0 class has width at least1, since an object
of width0 is a shifted nonzero module and has nonzero dimension vector.

We call an ordinary module M immortal for an exact functor F if
F^n(M)!=0 for every n>=1. Once an iterate is zero all later iterates
are zero. Consequently, if every iterate of a finite direct sum is
nonzero, at least one of its ordinary shifted summands is immortal.

## 2. Normalize the finite recurrence of a periodic object

Suppose, for a contradiction, that Z!=0 in (1). Replacing H by
G=H^p[-t] gives G(Z)=Z and G_*=0. Decompose

    Z=direct_sum_i X_i^(m_i),       X_i=C_i[-d_i], m_i>0,

with pairwise nonisomorphic shifted indecomposables. Every summand of
G(X_i) lies in this finite list. If M_(j,i) is its multiplicity, then
the positive integer vector m satisfies m=M m.

Along a directed cycle the inequalities m_j>=M_(j,i)m_i force every
edge weight to be1. They also force equality at each cyclic vertex,
so no additional incoming edge can enter that vertex. Thus the
recurrent components are permutation cycles, and the remaining graph
is acyclic with no path back into them. The latter vertices are killed
by a uniform power of G. There is at least one recurrent component.

Choose an exponent a long enough to kill all transient vertices and
divisible by every cycle length. Put F=G^a. Then F(Z)=Z, F_*=0, and
for each recurrent X_i,

    F(X_i)=X_i direct_sum T_i,       F(T_i)=0,            (3)

where T_i is a sum of shifted transient types. In particular
F^2(X_i)=F(X_i)!=0. Every transient ordinary module is killed by F.

There must be a nonzero transient type. Otherwise (3) would give
F(C_i)=C_i for a recurrent ordinary module, contradicting F_*=0 and
[C_i]!=0. In fact each recurrent type needs a nonzero T_i for this
same reason. We have therefore produced a nonzero ordinary module
annihilated by F, in addition to immortal ordinary modules whose
iterates have bounded width.

## 3. A killed module forces proportional projective images

Put B_0=F(P_0), B_1=F(P_1). Both have zero K0 class. They cannot both
be zero, since the projectives generate and F(Z)=Z!=0.

First suppose B_0 and B_1 are both nonzero. Choose an indecomposable
ordinary transient module T annihilated by F. It is not P_1. If its
dimension vector is(a,b), then a>0 and its arrow images span the sink
space: otherwise a complementary sink space splits off copies of P_1.
It therefore has a minimal projective presentation

    0 -> P_1^c -> P_0^a -> T -> 0,       c=ra-b.

Here c>0: if c=0, T is a sum of P_0, and its annihilation would force
B_0=0. Applying F gives an actual isomorphism

    B_1^c = B_0^a.                                     (4)

Let g=gcd(a,c). Comparing the multiplicity of every shifted
indecomposable in the two sides of (4) gives a nonzero bounded object B
with

    B_0=B^u,       B_1=B^v,
    u=c/g>0,       v=a/g>0.                            (5)

This is an actual Krull--Schmidt decomposition. Since v[B]=[B_1]=0
and K0(A)=Z^2 is torsion-free, [B]=0.

For now also allow the two one-zero cases, writing B_0=B^u, B_1=B^v
with (u,v)=(1,0) or (0,1). Define the integer linear form

    ell(a,b)=u a+v b-v r a.                            (6)

Whenever F(M)=0, (2) makes B^(vra) isomorphic to B^(ua+vb).
The finite positive total dimension of H^*(B) forces ell(M)=0.
Thus every transient ordinary module is balanced, meaning ell=0.
Applying ell to [F(C_i)]=0 in (3), all transient terms disappear and
give ell(C_i)=0 for every recurrent ordinary module as well.

If v=0, a balanced indecomposable is supported only at the sink,
so is P_1, which F kills. If u=0, a balanced module has b=ra. A
non-sink indecomposable with that dimension has its combined arrow
map k^r tensor k^a -> k^(ra) an isomorphism, hence is P_0^a;
indecomposability forces a=1. Again F kills it. Both contradict the
recurrent immortality in (3). We may therefore assume u,v>0 in (5).

We have reduced the problem to a common-coefficient functor, but with
NO assertion that B is periodic. The remaining sections remove that
extra hypothesis from the earlier argument.

## 4. Every power and the rectangular support bound

For n>=1 put

    B_n=F^(n-1)(B).

Then F^n(P_0)=B_n^u and F^n(P_1)=B_n^v. Applying F^n to (2) gives

    F^n(M)=Cone(B_n^(vra) --f_(n,M)--> B_n^(ua+vb)).    (7)

All images of the original arrows are retained in f_(n,M), including
off-diagonal Ext entries. The endomorphisms for different n can differ.
If M is balanced, (7) is an endomorphism cone of one finite power of B_n.

If M is unbalanced and B_n!=0, (7) gives a stronger support bound.
For ell(M)>0, in every degree i the cokernel on cohomology has
dimension at least ell(M) dim H^i(B_n). It injects into H^i(F^n M).
For ell(M)<0, the kernel has dimension at least -ell(M) dim H^i(B_n),
and is a quotient of H^(i-1)(F^n M). Therefore

    supp H^*(B_n)       is contained in supp H^*(F^n M), if ell(M)>0;
    supp H^*(B_n)-1     is contained in supp H^*(F^n M), if ell(M)<0.
                                                               (8)

In particular width(F^n M)>=width(B_n) for every unbalanced M.
This uses the actual cone long exact sequence. It is not an Euler
approximation to that cone.

## 5. A nonzero coefficient orbit cannot have bounded width

Lemma. Under (5), [B]=0 and F_*=0, suppose every B_n is nonzero.
Then the sequence width(B_n) is unbounded.

Assume instead it is bounded. Every [B_n] is zero. Decompose some B_n
as a sum of shifted ordinary indecomposables C_i[-d_i], retaining
their positive multiplicities. If there are unbalanced C_i, assign
each of them an offset

    s_i=d_i       if ell(C_i)>0,
    s_i=d_i-1     if ell(C_i)<0.

These offsets cannot all be equal. Indeed, if they all equalled s,
then the nonzero contributions to

    ell([B_n])=sum_i (-1)^(d_i) ell(C_i)

would all have the same sign (-1)^s, contradicting ell([B_n])=0.
Thus max s_i-min s_i>=1. Apply F^m to the decomposition of B_n and
use (8) on each unbalanced summand. Direct sums do not cancel
cohomology, so

    width(B_(m+n))>=width(B_m)+1       for every m>=1.   (9)

Iteration with this fixed n contradicts bounded width. Hence every
ordinary indecomposable cohomology summand of every B_n is balanced.

Consider all immortal ordinary indecomposables which occur in some B_n.
This set is nonempty: B is a finite sum of shifted modules, and if all
of them died then some B_n would be zero. For each such module M,

    w(M)=sup_(m>=1) width(F^m M)

is a finite integer, because F^m(M), up to its fixed shift, is a
summand of B_(m+n) for an n in which M occurs. Choose M with minimum
w(M)=w. It is balanced. By (7), F(M) is Cone(f:B^d->B^d).

In the finite-dimensional algebra End(B^d), the polynomial Fitting
idempotents split B^d=N direct_sum I so that f_N is nilpotent and
f_I invertible. These idempotents split in Perf(A), and N belongs to
add(B), retaining the actual derived endomorphism, including Ext
components. Consequently, for every m>=1,

    F^(m+1)(M)=Cone(F^m(f_N):F^m(N)->F^m(N)).            (10)

Immortality makes F^m(N) nonzero. A nilpotent endomorphism of a
nonzero bounded object Y has cone with exact bottom degree one below
that of Y and exact top degree equal to that of Y. This follows from
its nonzero kernel in the bottom cohomology and nonzero cokernel in
the top cohomology. Thus

    width(Cone(nilpotent endomorphism of Y))=width(Y)+1.

Equation(10) gives width(F^m N)<=w-1 for all m>=1. At least one
ordinary shifted summand M' of N is immortal; otherwise their finite
number would make N eventually zero. It occurs in B, so belongs to
the set over which w was minimized. But its images are summands of
F^m N up to shift, giving w(M')<=w-1, a contradiction. This proves
the lemma.

## 6. No balanced immortal module has a bounded-width orbit

Lemma. Under (5), [B]=0 and F_*=0, there is no balanced ordinary
module M such that every F^n(M) is nonzero and their widths are bounded.

Suppose such modules exist and choose one with minimum finite integer

    w=sup_(n>=1) width(F^n M).

As before, F(M) is an endomorphism cone of B^d. Take its nilpotent
Fitting summand N in add(B). Equation(10) again yields

    F^m N!=0,       width(F^m N)<=w-1       for all m>=1.

Choose an immortal ordinary indecomposable summand M' of N. If it is
balanced, it contradicts minimality of w. If it is unbalanced, (8)
gives

    width(B_m)<=width(F^m M')<=w-1       for all m>=1.

Every B_m is nonzero, since F^m M is nonzero and (7) expresses that
image using B_m. The last inequality contradicts the lemma in section5.
Both cases are impossible, proving the second lemma.

Notice why this is stronger than the previous fixed-coefficient
argument. The smaller-width summand need not itself be periodic or
belong to the original periodic object. If it is balanced, minimizing
over bounded-width immortal modules suffices. If it is unbalanced,
the rectangular support bound controls the entire coefficient orbit.

## 7. Finish the arbitrary periodic-object obstruction

Return to the functor F and the recurrent ordinary modules C_i from
sections2--3. Each C_i is balanced. By (3), F(C_i)!=0 and
F^n(C_i)=F(C_i) for all n>=1. It is therefore an immortal balanced
ordinary module with bounded width. Section6 excludes it.

This contradiction proves (1). In particular there is no nonzero
fixed object of an arbitrary zero-K0 perfect functor on the ordinary
wild r-arrow Kronecker category, even with different projective-image
coefficients and even if no initially specified point module is killed.

The proof constructs the needed killed module from a hypothetical
periodic object; it does not impose that annihilation as an extra
hypothesis. The full argument works over every field and for every
r>=1. No reduction to a numerical eigenvalue test for the functor is
made: actual projective presentations, exact cones, finite recurrence,
Krull--Schmidt multiplicities, and nilpotent Fitting maps are essential.

## 8. Corrections through arbitrary Kronecker coefficients

Let P be a smooth proper enhanced category with K0(P)=0, let
D=Perf(k Kr_r), and let a:P->D and b:D->P be perfect-kernel functors.
Let W be an autoequivalence of P and theta:W->b a any actual enhanced
natural map. Its cone C and its right adjoint are conservative.

Indeed, C(Z)=0 implies WZ is isomorphic to b a Z. Put Y=aZ and
H=a W^(-1) b. Then H(Y) is isomorphic to Y. The induced K0 map of H
is zero because it factors through K0(P). The theorem implies Y=0,
and then WZ=0 and Z=0.

Taking right adjoints gives

    C^R = Cone(a^R b^R -> W^(-1))[-1].

If C^R(Z)=0, then Z is isomorphic to W a^R b^R Z. Apply b^R and
put Y=b^R Z. The zero-K0 functor H'=b^R W a^R on D fixes Y, so
Y=0 and then Z=0. Smooth properness ensures that all these adjoints
remain compact perfect-kernel functors.

Consequently an eventual counit or unit test for C reduces, by
conservativity of its powers or of its right adjoint's powers, to the
actual counit or unit being an isomorphism. Since both adjoints are
conservative, either makes the adjunction an equivalence. Thus these
arbitrary Kronecker-factored corrections cannot provide asymmetric
intrinsic tests, including for wild r. This consequence does not impose
a common projective-image coefficient or a prescribed killed module.

## 9. Record scope

The same conclusion holds for a map b a→W. A zero cone again gives
the isomorphism WZ≅b a Z used above; the reversed adjoint comparison
likewise gives the same fixed-object equation. The direction of the
comparison map does not change either conservativity argument.

This is a constructing proof extending the earlier normalized method,
not an independent audit of claim38. That claim is used only for method
provenance; all additional steps and all needed formulas are given here.
There is no generated data file, QPA certificate, canonical edit, or
unfinished computation. A nonzero GSC counterexample is not claimed.

## Canonical implications

Claim38 now excludes every nonzero shifted periodic object of every
zero-K0 perfect-kernel functor on an ordinary r-arrow Kronecker category,
r>=1. It also excludes arbitrary Kronecker-factored comparison corrections
on a smooth proper phantom. The common-coefficient assumption is removed.
