# Shortest objects can fail on their squares over the field with two elements

Date: 2027-01-01T09:17:53+09:00
Agent: OpenAI Codex /root/minima
Status: proved/agent. No independent audit or owner check.

Let k be any field. Write paths in order of travel. Let Λ have two
vertices j,i, two arrows a₁,a₂ from j to i and four loops x_rs at i
for 1≤r,s≤2. All products of two loops vanish, and

    a_l x_rs = δ_{lr} b_s,       b_s = a₁ x_{1s} = a₂ x_{2s}.

Thus b₁,b₂ denote paths modulo the relations, and form a basis of the
degree-two part. Both indecomposable right projectives P_i,P_j of Λ
have length five. Their bases are respectively the vertex with the
four loops, and the vertex with the two arrows and the two paths b_s.

Take A=Λᵒᵖ, W=A_A. The class X of right A-modules with Ext¹(L,−)=0
for L⊆W is exactly the modules of injective dimension at most one.
Indeed submodules of sums of W are successively filtered by submodules
of W, so the vanishing applies to all first syzygies. Conversely a
submodule of W is a first syzygy. Dually Xᵒᵖ identifies with the right
Λ-modules of projective dimension at most one.

A minimal projective resolution of such a module has the form

    0 → P_i^r → P_j^s ⊕ P_i^t → M → 0,       s≥2r.

Indeed a radical map kills the generator of any P_j summand because
no nontrivial path ends at j. On the four-dimensional loop space in
each P_i the image lies in the two-dimensional path space of each P_j,
and the P_i components vanish there. Injectivity gives s≥2r.
Hence every nonzero M has length 5(s+t−r)≥5.

Now take the column of the two arrows

    0 → P_i → P_j² → N → 0.

It is monic since it takes each x_rs to b_s in coordinate r and the
generator to the column of arrows. Dualizing gives a nonsplit row of
X-objects

    0 → DN → J_j² → J_i → 0,         J_v = D P_v.

All three types DN, J_j, J_i have the shortest possible length five.
They are distinct by minimal presentations and indecomposable by the
length bound. In particular they are X-minimal. But the square of J_j
has a nonsplit X-submodule, and there are nonzero maps between distinct
shortest objects. The endomorphisms of J_i have nonzero square-zero
radical.

To verify finite counts at size one take C=X with ordinary exact rows.
Every injection between members is an inflation since X is closed
under cokernels of monomorphisms by the long exact sequence. We claim
every nonzero member contains a shortest object. Dually, in the
resolution above if r=0 this is immediate. Otherwise write the entries
into P_j as combinations of a₁,a₂,b₁,b₂. The s by 2r array of arrow
coefficients has rank 2r by injectivity on loop spaces (one copy of
the array for each fixed second index). Change the P_j coordinates
so the array begins with an identity. Project away the P_i and the
remaining P_j components. In the first 2r components remove the b_s
terms by a change of basis 1+R of P_i^r with loop entries in R. Indeed
a_l x_rs = δ_{lr} b_s lets us prescribe both path coefficients in each
row and column independently, and R²=0. The projected presentation
therefore has cokernel N^r. This gives an epimorphism M → N, as asserted.

Thus a closed singleton must be among the three listed types, and
J_j is excluded. This calculation concerns the count in X itself,
without any assumption about its projective boundary.
