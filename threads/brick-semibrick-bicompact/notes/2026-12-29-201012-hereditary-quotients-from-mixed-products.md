# A hereditary quotient from mixed extension products

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

This strengthens the [graded path test](2026-12-29-201012-mixed-products-at-a-fixed-top.md). It produces
an actual hereditary quotient, allowing inhomogeneous relations
in A. In particular the surviving quiver itself must be Dynkin
on an E-finite support. The construction also makes sense without
any E-finiteness hypothesis.

Take a basic finite-dimensional algebra A over an algebraically
closed field and J=rad A. All modules are finite left modules.
Fix X and a set of vertices I. Write

    U_i=e_i(X/JX),        H_i=Ext¹_A(S_i,X),
    B_{ji}=e_j(J/J²)e_i,  b=Σ_{i,j∈I} dim B_{ji},
    c=ext¹_A(X,X).

For p∈B_{ji} write μ_p:H_i→U_j for the mixed product defined
by pairing p with u_* h for h∈H_i and u∈U_j*. Using X⊂D with
D injective, lift a representative of h:S_i→D/X to y∈e_i D.
Then

    μ_p(h) = p y mod JX

as in the graded path test.

Set r=b(c+1)+c. There are subspaces H_i′⊆H_i of codimension at
most b r such that for

    B′_{ji}=B_{ji}/{p : μ_p(H_i′)=0}

all nonzero arrows in each B′_{ji} have rank greater than r on
H_i′. Indeed restrict iteratively to kernels of nonzero maps on
the current spaces of ranks at most r until none remain. At
most b restrictions are needed since the surviving arrow dimension
decreases each time.

Let Q have vertices I and arrow spaces B′_{ji} from i to j.
Then Q is acyclic, and there exists a surjective algebra map

    A → kQ

giving the prescribed projections on the vertices and arrow
spaces. Paths are multiplied in composition order in kQ.
The map may have higher terms on lifts of arrows in A.

## The order of vertices

Set d_i=−1 if U_i=0. Otherwise take d_i largest such that
there is x∈e_i(X∩J^{d_i}D) nonzero on the top of X.
Choose u:X→S_i taking x to the fixed simple generator.
For h∈H_i with h u=0 in Ext¹_A(X,X), a lift of h may be
taken in J^{d_i}D. Indeed represent h by S_i→D/X. Its
composition with u lifts to a map X→D and then extends to
an A-endomorphism of D, by the zero boundary and injectivity.
Evaluating this endomorphism at x gives the desired lift.
The condition on h costs at most c dimensions. Consequently
if p:i→j survives then d_j≥d_i+1, by applying p to such a
lift with μ_p(h)≠0. The same conclusion when U_i=0 follows
from U_j≠0. This proves acyclicity.

## A simultaneous choice of lifts

Choose bases of the spaces B′_{ji}, using their members as
the arrows of Q. In vertex order we choose h_i∈H_i′ with
lifts y_i∈e_i D and for every arrow a:i→j a functional
u_a∈U_j* satisfying

    u_a μ_p(h_i) = λ_a(p)      for all p∈B_{ji},
    h_j u_a = 0                in Ext¹_A(X,X),

where λ_a is the coordinate on the projected arrow a.
At i the second requirement for all incoming arrows costs
at most b c dimensions. For every outgoing block one can
choose h_i in the remaining subspace so that p↦μ_p(h_i) is
injective on that whole B′_{ji}. For each nonzero p the
kernel has codimension greater than b there. Thus the incidence
over the projectivization of that block misses a nonempty
open set. Intersect the finitely many open sets and choose
the outgoing u_a by duality. At sinks h_i=0 is allowed.

For each arrow a:i→j, choose an A-endomorphism D_a of D with

    D_a x ≡ u_a(x) y_j  mod X                for all x∈X.

Here u_a acts on X by passage to the j-top. Such D_a exist by
the second requirement and injectivity, as in the vertex order.

## Compatible modules for every path

For a path w with successive vertices i₀,…,i_m and arrows
a₁,…,a_m, m≥1, set

    z_l = D_{a_{m−1}}⋯D_{a_{l+1}} y_{i_l}        (0≤l<m),
    V_l = X + Σ_{l≤s<m} k z_s                    (0≤l≤m),
    V_{m+1}=ker u_{a_m} ⊂ X.

Empty products are identities. Choose z_m∈e_{i_m}X with
u_{a_m}(z_m)=1. These are submodules with one-dimensional
successive quotients, and for p∈J one has

    p z_l ≡ λ_{a_{l+1}}(p) z_{l+1}  mod V_{l+2}    (0≤l<m),

where the coordinate is read on the corresponding arrow block.
In fact p y_{i_l}∈X, and the first endomorphism applied to this
vector has the specified value modulo X. The remaining product
applied to X lies in V_{l+2} by successive application of the
same lift property. For l=m−1 use the definition of u_{a_m}
directly. Each z_l lies in its given vertex. Descending induction
now gives stability and z_l∉V_{l+1}, since J V_{l+1}⊆V_{l+2}
and the specified coordinate is nonzero on some p.

Give M_w=V₀/V_{m+1} the ordered basis of z₀,…,z_m. For a path
of length zero at i use the ordinary simple S_i with its given
generator. In these bases every consecutive subquotient of M_w
is the chosen module for the corresponding subpath, with the
same coordinates. For suffixes this follows from the construction.
For a prefix ending at i_s with 0<s<m, apply

    D_{a_{m−1}}⋯D_{a_s}

to the construction for that prefix, mapping to V₀/V_{s+1}.
On its earlier z_l this gives exactly the displayed z_l of w.
On X the value modulo V_{s+1} is u_{a_s}(x) z_s, so it descends
through the last kernel of the prefix. This is an isomorphism
in the indicated bases. The one-vertex assertion is immediate,
and combining suffixes and prefixes proves the general case.

## The algebra map

Write t_w(a) for the last row, first column entry of the action
of a on M_w. Its matrices are lower triangular. Their entries
between any two positions are precisely the t-values for the
intervening subpaths by the preceding compatibility. Matrix
multiplication therefore gives

    t_w(ab)=Σ_{w=v u} t_v(a)t_u(b)

including the trivial cuts. Consequently a↦Σ_w t_w(a) w is a
unital algebra map A→kQ. On the primitive vertices and modulo
the square of the radical it is the claimed projection. It is
surjective since Q is acyclic and all paths are products of
arrows. Explicitly the lifts of arrows give every path modulo
longer paths, and one works downwards from the maximum length.

If modules supported on I form an E-finite category, so does
the quotient kQ by the equal-class test. The hereditary criterion
then makes Q a disjoint union of Dynkin diagrams. In particular
this applies to the positive vertices and all late labels at a
sufficiently late fixed genuine stage, as in the graded path test,
and dually on the negative vertices.

## The case of simple arrow spaces

If dim B_{ji}≤1 for i≠j on I, the original threshold c+b in
the graded path test suffices without increasing it to r.
One can instead use a single u_j for all incoming arrows,
requiring only nonvanishing on each of the indicated μ_p(h_i).
At vertex j such u_j exist by avoidance of finitely many
proper subspaces. For each incoming arrow scale its functional
u_a to give the prescribed coordinate. The condition on h_j
therefore costs at most c dimensions. Loops have already been
excluded by the vertex order. The rest of the proof is unchanged.
