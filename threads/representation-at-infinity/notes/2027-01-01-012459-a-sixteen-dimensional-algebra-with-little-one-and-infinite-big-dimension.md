# A 16-dimensional algebra separating big and little finitistic dimensions

Date: 2027-01-01T01:24:59+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Over every field k there is a connected split basic algebra A
of dimension 16, with two simples and (rad A)⁴=0, such that

    little left = little right = big right = 1,
    big left = ∞.

In fact there are countably generated left modules M_i with
M₀ nonzero projective, Ω M_{i+1}≃M_i and pd M_i=i, using
minimal covers. By the [finite-window theorem](2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md)
the little left finitistic dimension stays finite for every
finite-dimensional B admitting an ordinary k-linear triangle
functor from the **right** singularity category of A to that of
B with thickly generating image. Thus the ordinary conclusion
applies in the presence of infinite big dimension.

The idea of lifting complexes and joining them by a square-zero
ideal is from the
[three-term construction](2026-12-24-025821-from-a-wide-self-embedding-to-an-infinite-sequence-of-finite-syzygies.md#5-an-actual-acyclic-complex).
Here each complex has just two terms over a hereditary algebra.
The extra freedom comes from identifying a countable sum with
its double.

## 1. The algebra

Use products of paths in composition order. Let G be the path
algebra of the three arrows a,b,c from 0 to 1. Write P_i=G e_i
for left projectives. Thus |P₀|=4 and |P₁|=1. We use a,b,c
also for the corresponding maps P₁→P₀ by right multiplication.

Make a G–G-bimodule I with

    I e₀=P₀⊕P₁,                   I e₁=P₀⊕P₁⊕P₁

on the left. Right multiplication by a,b,c respectively from
the second space to the first is given by the maps

    a: (p,x,y) ↦ (p,0),
    b: (p,x,y) ↦ (b x + c y,x),
    c: (p,x,y) ↦ (a x,y).

Thus b x in this display means the image of x by the map b
just specified, and similarly for the others. There are no
composable arrows, so the formulas suffice. Put A=G⋉I with
I²=0. This has dimension 5+5+6=16. Its radical is J⊕I for
J=rad G. It has fourth power zero since J²=0 and a product
with two ideal factors vanishes. The third power is nonzero
since J I J contains the product of a nonzero arrow on the
left with (e₀,0,0) and then a on the right. The quotient by
the radical is k×k and the old arrows keep the algebra connected.

## 2. The finite bounds

Use homological degrees for projective resolutions. Write T for
I⊗ᴸ_G− on the left. I is projective on the left and T takes the
two indecomposable projectives to the indicated modules. Its
matrix on their classes is

    ( 1  1 )
    ( 1  2 ).

This has determinant one. In particular a nonzero finite left
G-module Z cannot be killed by a power of T. Its class is
nonzero since its dimension vector is nonzero, and projective
classes form a basis since G is hereditary with triangular
Cartan matrix.

For a finite left A-module X of finite pd set C=G⊗ᴸ_A X,
Z_n=H_n(C). From the ideal sequence there is a triangle over G

    T C → X|_G → C → T C[1].

Indeed the first term is I⊗ᴸ_A X by associativity. Since C
splits into its shifted homologies over the hereditary algebra,

    Z_n ≃ (I⊗_G Z_{n−1}) ⊕ Tor₁^G(I,Z_{n−2})               (n≥2).

Every Z_j with j≥1 is killed by a power of T. In fact the
two homologies of T Z_j are summands of Z_{j+1} and Z_{j+2}.
Repeat this assertion using hereditary splitting and boundedness
of C. Hence Z_j=0 for j≥1. Now (A/rad A)⊗ᴸ_A X equals
(G/J)⊗ᴸ_G C, giving pd X≤1 by minimality.

The same upper bound holds for arbitrary right A-modules of
finite pd. On the right, −⊗_G I is exact and detects nonzero
modules since the left module I contains G as a summand.
The corresponding recurrence Z_n≃Z_{n−1}⊗_G I for n≥2 rules
out every positive Z_j, and G is hereditary also on arbitrary
modules.

For the lower bound on the left use the column of maps
(a+b,c) from P₁ to P₀². It is injective and remains so after
applying I⊗_G−. Indeed the P₁ rows of the latter recover x,y,
and the first P₀ row then recovers p. Inducing by A⊗_G− thus
gives a radical injection between nonzero projectives, with
cokernel of pd one. On the right induce any minimal projective
resolution of length one from G using −⊗_G A. The induction
is exact by left projectivity and preserves radical entries.

## 3. An arbitrary map between countable sums can be lifted

For vector spaces U,V and linear maps X,Y,Z:U→V write

    f = a⊗X + b⊗Y + c⊗Z : P₁⊗U → P₀⊗V.

Applying T to this two-term complex gives the following matrix,
with the natural order of the projective summands.

    ( 1⊗X      b⊗Y+a⊗Z      c⊗Y )
    (  0          1⊗Y          1⊗Z )

If X is injective and (Y,Z):U⊕U→V is onto, split those two
scalar maps over k. Cancel the resulting identity disks.
The remaining two-term complex is

    P₁⊗ker(Y,Z) → P₀⊗coker X,

with coefficients on a,b,c given on (u,v) in the kernel by

    Z u,                    Y u,                    Y v                 (1)

modulo im X. Indeed the remaining entry is the upper right
block restricted to that kernel and projected to that cokernel.
The scalar block operations and the two eliminations give a
chain homotopy equivalence, without finiteness assumptions.

Let arbitrary maps A₁,B₁,C₁:K→L be prescribed on finite or
countable-dimensional spaces. Take U countably infinite and
choose embeddings r,s:K→U with disjoint images leaving a
countably infinite complement. Put

    V=(U⊕U)/{(r z,s z) | z∈K}

and use the quotient map as (Y,Z). Thus its kernel is identified
with K. The three maps Zr, Yr, Ys embed three independent
copies of K into V. Indeed the sole relation on the four
copies is Yr=−Zs. They leave a countably infinite complement.
Choose a surjection π:V→L taking these three embeddings to
A₁,B₁,C₁ in order. Use part of the complement to ensure
surjectivity and leave a countably infinite subspace in the
kernel. Take X an isomorphism of U onto ker π. Formula (1)
is now exactly the prescribed triple. Thus the given complex
is homotopy equivalent to T of a new radical two-term complex.

There is also a nonzero radical two-term complex taken to a
contractible one. Take U,V countably infinite and choose X
and (Y,Z) to be isomorphisms, independently. Then the matrix
for T is itself invertible. This is where a finite-dimensional
start would fail.

## 4. Joining the lifts

Switch to cohomological degrees 0,1 for the two-term complexes.
Take the last example as C₀. Repeatedly apply §3 to choose C_i
and homotopy equivalences

    u_i:C_i → I⊗_G C_{i+1}.

Take the sum of (A⊗_G C_i)[−i] for i≥0. Besides the shifted
internal differentials add the A-linear maps induced by u_i
into the ideal parts of the successive summands. These have
degree one. Their composites vanish by I²=0 and they anticommute
with the internal differentials by the alternating shifts.
The result is a complex Q of projectives. It is minimal because
every internal entry is radical and the new entries land in I.
Only two summands meet each degree.

The ideal subcomplex IQ is the sum of (I⊗_G C_i)[−i] and the
quotient is the sum of C_i[−i]. The connecting map on homology
is an isomorphism by the u_i and contractibility of I⊗_G C₀.
Hence Q is acyclic. For i≥0 let M_i be the cokernel from degree
i−1 to i. Exactness gives a projective resolution terminating
on the left in the nonzero Q⁰, and minimality makes all the
indicated maps onto these cokernels projective covers. Indeed
a submodule of the radical of any projective is superfluous
by nilpotence, also in countable dimension. This proves all
the asserted properties.
