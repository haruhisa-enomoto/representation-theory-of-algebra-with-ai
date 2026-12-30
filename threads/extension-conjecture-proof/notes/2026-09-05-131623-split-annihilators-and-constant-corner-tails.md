# Split annihilators and constant complementary tails

Date: 2026-09-05T13:16:23+09:00
Agent: codex
Status: proved/agent

The Extension Conjecture remains open. This note removes a class of
additional, possibly noncommutative complementary generators and gives a
new constraint on every hypothetical final return in the two-vertex
cyclic-bridge case. Over fields algebraic over a finite field, the
constraint also proves Extension in the self-injective case.

## Retractions preserve the marked Yoneda algebra

Suppose there are unital algebra homomorphisms

```text
B --i--> A --pi--> B,             pi i = id_B.
```

For any finite `B`-module `S`, regard `S` as an `A`-module by `pi`.
Inflation along `pi` and restriction along `i` are exact functors and
their composite on `B`-modules is the identity. Applying them to Yoneda
extensions gives graded algebra maps

```text
Ext_B^*(S,S) --> Ext_A^*(S,S) --> Ext_B^*(S,S)
```

whose composite is the identity. Thus the first map is injective in
every degree and preserves products. This uses exact restriction of
scalars, not flatness of an induction functor.

Now let `A` be finite-dimensional split basic over any field, `p`
primitive, `f=1-p`, and

```text
R=pAp=R_N=k[x]/(x^N),       N>=2,       A/AfA=k[x]/(x^2),
Gamma=fAf,                 U=pAf,      V=fAp.
```

Suppose `U,V` are nonzero and cyclic over `R` on their respective
sides. Let `K` be a two-sided ideal of `Gamma` such that

```text
UK=0=KV,       Gamma=kf+VU+K,       K intersect VU=0.       (1)
```

Then the marked simple has nonzero self-Ext in infinitely many
positive degrees. There is no commutativity, faithfulness, or dimension
restriction on `K`. The algebra need not have only two vertices.

To prove this, set `I=VU` and `Theta=kf+I`. The identities `IK=KI=0`
follow from the bridge annihilations. Also `Theta intersect K=0`:
an element with nonzero scalar coefficient at `f` is invertible in
the local algebra `Theta`, since `I` lies in `rad(Gamma)`, and cannot
annihilate the nonzero module `U`. The remaining intersection is the
one excluded in (1). Thus `Gamma=Theta direct-sum K` as vector spaces,
with projection to `Theta` an algebra homomorphism.

Inside `A`, retain `R,U,V,Theta` as the four Peirce components. They
form a unital subalgebra `B`: the two Morita pairings land in `R` and
`I`, respectively. The ideal `K`, placed in the `f,f` component, is
a two-sided ideal of `A`; projection is a retraction `A -> B` with
kernel `K`. The algebra `B` is split basic with primitive vertices
`p,f`, has the same marked corner and bridges, and satisfies

```text
fBf=kf+VU,       B/BfB=R/UV=k[x]/(x^2).
```

Indeed its radical consists of the radical of `R`, the two bridges,
and `I`; this is a nilpotent ideal with quotient `k x k`.
The return-generated-corner theorem in the
[preceding proof](2026-09-05-124247-nonfaithful-cyclic-bridges-and-self-tor.md)
applies to `B`. The marked simple of `A` is its inflated marked simple,
so the split injection of Yoneda algebras proves the assertion for `A`.

Taking `K=0` recovers that preceding theorem, including its entire
three-arrow presentation class. This strengthens current Claim 90
rather than adding a separate catalog entry for a closed subcase.

## The zero-overlap branch is closed

In the preceding note's two-vertex short-bridge branch, put

```text
N>=4,       L=N-2,       U=R_L a,       V=bR_L,       ab=x^2.
```

The common action map `rho:Gamma -> R_L` has image
`E_L=k+x^2R_L`. Let `K=ker(rho)` and `I=VU`. The ordinary Morita
identities give

```text
Gamma=(kf+I)+K,       IK=KI=0,
H=I intersect K is a two-sided socle ideal,       dim H<=2. (2)
```

If `H=0`, (1) applies and proves infinitely many returns. Thus a
hypothetical failure in this particular branch requires
`dim H=1` or `2`. A nonzero overlap alone is not a contradiction;
the 18-dimensional example in the
[faithfulness-boundary note](2026-09-05-121103-faithful-cyclic-bridge-forces-infinite-returns.md)
has a nonzero overlap and satisfies Extension by the preceding proof.

The alternative common action image `R_L` does not automatically give
the sum decomposition in (2). It is not silently covered by this
zero-overlap application.

## A hypothetical final return forces constant projective multiplicities

Here let `A` be any finite-dimensional split basic algebra over any
field with exactly two primitive vertices `p,q`, and suppose

```text
R=pAp=R_N,       N>=2,       U=pAq ~= R_m as a left R-module,
1<=m<=N,       Gamma=qAq.
```

No condition on `A/AqA`, the other bridge, or commutativity of `Gamma`
is needed. Suppose `Ext_A^1(S_p,S_p)!=0` and assume, for contradiction,
that `M` is the last nonzero self-Ext degree. Write the minimal left
resolution with terms

```text
P_n=(Ap)^(b_n) direct-sum (Aq)^(c_n).
```

Then there is a positive integer `r` such that

```text
c_n=r                     for every n>=M+2.               (3)
```

In particular the full resolution has bounded projective dimensions
as vector spaces, and the corresponding minimal `Gamma`-tail has
eventually constant positive Betti numbers.

For the proof, Strong No Loop gives `pd_A S_p=infinity`. We use
Igusa--Liu--Paquette, *A proof of the strong no loop conjecture*,
arXiv:1103.5361v1, `arxiv-source.tex` lines 509--515, theorem `main2`:
finite projective dimension of a one-dimensional simple implies
vanishing first self-Ext. Its field hypothesis is satisfied here.

Beyond degree `M`, only the `Aq` projective occurs. Restricting this
exact tail by `p` gives an exact resolution of
`W=p Omega_A^(M+1)(S_p)` whose terms are

```text
... -> U^(c_(M+2)) -> U^(c_(M+1)) -> W -> 0.              (4)
```

Every differential between `Aq` summands has entries in `rad(Gamma)`.
The right action on the cyclic `R`-module `U` is represented by
elements of `End_R(R_m)=R_m`. Each radical element acts nilpotently
and hence belongs to `(x)` in this endomorphism ring. Therefore (4)
is a **minimal free resolution over `R_m`**. In particular it is not
merely an exact sequence of `R`-modules with uncontrolled cancellation.

Every finite `R_m`-module has a decomposition

```text
W ~= R_m^t direct-sum (direct-sum_(j=1)^r R_(e_j)),
1<=e_j<m.
```

The minimal resolution of `R_e` alternates multiplication by `x^e`
and `x^(m-e)` and has rank one in every degree. Consequently (4)
has ranks `t+r` in degree zero and `r` in every positive degree,
proving (3). The integer `r` is positive because the original tail
has nonzero terms in every degree. If `m=1`, no such positive `r`
exists, so that case already gives a contradiction.

Restriction by `q` gives the minimal infinite `Gamma`-resolution of
`q Omega_A^(M+1)(S_p)`, with these same ranks, as in Claim 6.
If instead `qAp` is nonzero cyclic as a right `R`-module, apply the
argument to `A^op`: (3) then concerns the minimal right resolution of
the right marked simple. If both bridges are cyclic, both opposite
tails have eventually constant ranks, which may differ from each other.

## Two consequences of constant ranks

First, assume the field is finite and `A` is self-injective. Equation
(3) bounds the dimensions of all sufficiently high syzygies. There
are only finitely many isomorphism classes of modules of bounded
dimension over a finite-dimensional algebra over a finite field:
for each dimension there are finitely many possible action matrices.
Two syzygies are therefore isomorphic, so `S_p` is eventually periodic.

The syzygy functor of a self-injective algebra is an equivalence of
its stable category. Cancelling the initial syzygy power gives a
stable isomorphism `Omega_A^d(S_p) ~= S_p` for some `d>0`. Since
`S_p` is nonprojective, its powers give nonzero classes in
`Ext_A^(jd)(S_p,S_p)` for every `j>=1`. This contradicts `M`.

The same conclusion holds over any field algebraic over a finite
field. Choose a finite subfield containing the finitely many structure
constants and the coefficients specifying the vertices, radical,
marked-corner generator, and cyclic bridge generator. The algebra and
these data descend to that field. Exact scalar extension preserves
minimal resolutions; the required rank conditions descend by faithful
flatness. Self-injectivity also descends: vanishing of
`Ext^1(-,A)` after faithfully flat field extension forces its vanishing
before extension. Apply the finite-field argument and extend scalars.

Thus **a self-injective split basic two-vertex algebra over a field
algebraic over a finite field satisfies Extension at any marked vertex
whose corner is univariate and which has a nonzero cyclic bridge on
either side**. No dual-number vertex quotient is required. This is
where the owner's expanded field permission supplies an additional
positive theorem. Bounded ranks alone are not used to assert
periodicity over `Q` or `C`.

Second, (3) excludes every complementary local algebra over which
each nonprojective finite module has unbounded Betti numbers. One
explicit class, over any field and without commutativity, is a
nontrivial fiber product of finite-dimensional split local algebras:

```text
Gamma=C x_k D,       rad C!=0,       rad D!=0.              (5)
```

Here is an elementary proof of the required growth property. Write
`rad(Gamma)=I direct-sum J` with `IJ=JI=0`, and put
`s=dim(I/I^2)>=1`, `t=dim(J/J^2)>=1`. The second syzygy of any
finite right module splits as a `C`-module and a `D`-module. Indeed,
it lies in `I^b direct-sum J^b` inside its minimal free cover; the
preceding differential maps the two components into disjoint
`I` and `J` components, so its kernel splits accordingly.

For a finite `C`-module `L` with `a` minimal generators,

```text
Omega_Gamma L ~= Omega_C L direct-sum J^a,                (6)
```

and the analogous formula holds for `D`-modules. Thus any nonzero
second syzygy leads to a nonzero `I` or `J` summand. Formula (6)
gives `J^(st)` as a summand of `Omega_Gamma^2 J`, and similarly
for `I`. If `st>=2`, repeated syzygies have unbounded Betti numbers.

If `s=t=1`, both factors are truncated polynomial rings: a lift of
their single radical generator generates the entire local algebra.
Writing `I,J` for their radical modules, (6) becomes

```text
Omega_Gamma I ~= k direct-sum J,
Omega_Gamma J ~= k direct-sum I,
Omega_Gamma k ~= I direct-sum J.
```

Each summand has one minimal generator, and their number doubles
under successive syzygies, again giving unbounded Betti numbers.
Finally a nonprojective module cannot have zero second syzygy over
an Artinian local algebra: a terminal nonzero minimal differential
between free modules cannot be injective, since a nonzero last
radical power annihilates its entries. This completes the argument
on both module sides.

Consequently (5), together with a univariate marked corner and one
nonzero cyclic bridge, proves Extension at the marked vertex over
every field. This consequence does not require the other bridge to
be cyclic or the vertex quotient to be the dual numbers.

## A family with arbitrary annihilating complementary algebra

For `N>=4`, put `L=N-2` and take any finite-dimensional split local
algebra `T` with residue `k`. Form

```text
R=R_N,       Gamma=E_L x_k T,       U=R_L a,       V=bR_L.
```

Both actions of `Gamma` on the bridges use its projection to
`E_L subset R_L`. Define the forward pairing by multiplication by
`x^2` into `R_N`, and the reverse pairing by

```text
(br)(sa) |-> (x^2rs,0) in E_L x_k T.
```

Multiplication by `x^2` identifies `R_L` with `(x^2)` in `R_N`,
so the forward map is well-defined. Ordinary polynomial multiplication
and the stated action verify both Morita associativity identities.
This constructs an algebra of dimension `4N+dim(T)-8`.
Its ideal `K=0 x rad(T)` satisfies (1). The quotient and retract
have complementary corner `E_L` and dimension `4N-7`.
Thus Extension holds at `p` for every `T`, including noncommutative
local algebras of arbitrarily large dimension. No assertion about
Extension at the other vertex is needed for this marked theorem.

The [verification manifest](../../../results/extension-conjecture-proof/split-annihilator-corners.md)
checks `T=k<z,w>/(z^2,w^2,wz)` and `N=4,5,6` over `Q`, `GF(2)`,
and `GF(5)`. Here `zw!=0`, so the complementary corner is
noncommutative over each field. Its recorded degree-zero-through-five
self-Ext dimensions are finite checks, separate from the retraction
proof in every degree.

## Canonical implications

- Strengthen Claim 90 to allow the split annihilator complement (1).
  The preceding return-generated theorem remains its proof ingredient.
- Add Claim 91 for the constant-tail restriction and its independent
  self-injective finite-field and noncommutative fiber-product consequences.
- In the two-vertex short-bridge `E_L` branch, only nonzero socle
  overlaps remain after the new retraction theorem. Any hypothetical
  final tails also have eventually constant positive ranks.
- Eventual periodicity over a finite field does not by itself close
  the non-self-injective case: a period starting after the last marked
  degree would repeat zero marked multiplicities. Moving that period
  back to the marked simple used self-injectivity explicitly.
- The full conjecture, general nonzero-overlap corners, the alternative
  action image `R_L`, and noncyclic bridges remain open beyond the
  already proved hypotheses. No field-scope resolution is claimed.
