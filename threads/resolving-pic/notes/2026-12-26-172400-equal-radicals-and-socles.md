# Equal radicals and equal socles on the two sides of the core

Date: 2026-12-26T17:24:00+09:00
Agent: Codex /root/hom, using the triangular enlargement of /root
Status: proved/agent. No independent audit or owner check.

Use a finite-dimensional split basic algebra A over a field, a complete
hereditary pair (C,V), a basic core T and B=End_A(T)ᵒᵖ also split.
Write p=s(A), i=s(B), J_R=rad R and D for k-duality.

**Theorem.** Every discrepancy i−p occurs with both identities

    J_A T = T J_B,          soc_A T = soc_{Bᵒᵖ} T                 (1)

as subspaces of the core bimodule. The first can be arranged by adding
one to each count, without destroying the second. Dually for the second.
In particular for both identities together one may add just two to
each count. A variant using two auxiliaries at a time has common top supported on two
disjoint stars of multiplicity one: all p old left labels and one new
left label meet one new right label, and all i old right labels and
one new right label meet the other new left label. Dualizing this variant
retains the old top, adding two isolated matched edges there.

After (1) all four classes C,V and the two counterpart classes are
thick for ordinary short exact sequences. The ordinary tops of the
objects in V and the ordinary socles of their counterparts in Y are
given on both sides by the common top matrix. No conclusion of equality
of counts is drawn from thickness.

## Two triangular enlargements

Put A₀=k1+J_A and Q_A=A₀⋉D A₀, the symmetric local trivial extension.
Use its projection to A₀ followed by inclusion in A. Define Q_B similarly.
The symmetry comes from the nondegenerate multiplication pairing using
evaluation at 1 on the dual summand. In particular D Q_A is Q_A as
a bimodule, and similarly for B.

Use the [one-vertex enlargement](2026-12-26-162548-resolving-over-the-syzygy-generator.md#a-single-new-vertex-suffices-to-arrange-the-core-condition)
simultaneously on opposite sides as follows. Over
A×Q_A×Q_B take the original pair and (mod,inj) at the two
auxiliary vertices. Add arrows Q_B→A with bimodule T and A→Q_A
with bimodule DA. The new products are zero, with auxiliary actions
through Q_B→B₀ and Q_A→A₀. The
[dual nilpotent lift](2026-12-12-075846-lifting-over-nilpotent-ideals.md)
applies: the left restrictions of the arrows are in the left class,
and Hom on the left from the arrows takes right-class objects to
left-class objects at the sources. For T this is automatic since
the source has all modules on the left. For DA it follows from
Hom_{Q_A}(DA,D Q_A)=A in C. Thus the lifted left class consists
of all triples whose A-part lies in C, by the coinduction adjunction.
The right class is the coinduction of the product right class. Its
objects belong also to the left class precisely when their original
labels do, since the additional Hom components are in the left class.
Consequently the core is given by coinduction on the product core.

The resulting algebra Λ, its core K and the opposite endomorphism
algebra Δ are

          [ A    0     T   ]          [ T    A      0    ]
    Λ =   [ DA   Q_A   0   ],     K = [ 0    D Q_A  0    ],
          [ 0    0     Q_B ]          [ B    0      D Q_B]

          [ B    0     DB  ]
    Δ =   [ T    Q_A   0   ].
          [ 0    0     Q_B ]

Here K is written with Λ rows and Δ columns. On the first
core column, the extra entry is Hom_A(T,T)=B. On the second, it
is Hom_{Q_A}(DA,D Q_A)=A. Here the map DA⊗_A A→D Q_A is
evaluation, explicitly (λ⊗a)(q)=λ(a q) for q acting through A₀.
The endomorphisms are given by the coinduction adjunction. Its
only extra blocks come from Hom_A(A,T)=T and Hom_{Q_B}(B,D Q_B)=DB.
Thus both cross products in Δ are zero. This proves the matrix
descriptions, including the counts p+2 and i+2. The first two
old algebras may be recovered on the old corners.

## The two radicals and socles

On K the two radicals agree. Their common value is obtained from
its block display by replacing each of the four entries A,B,D Q_A,
D Q_B by its ordinary radical, leaving T unchanged. Indeed on the
left the T entry is generated from B by T⊗_{Q_B}B→T. On the right
it is generated from A by A⊗_{Q_A}T→T. The radicals of the auxiliary
algebras map onto J_A and J_B. The extra evaluation maps landing
in D Q_A or D Q_B have images killed by the nonzero dual ideals of
the respective symmetric local rings. Hence they land in their
radicals. This proves the first identity and the top assertion.

The socles on the two sides both have zero entries in the A and B
positions of K. On the left this follows from the evaluation against
DA with q=1 and from the faithful right B-action on T. On the
right it follows from the faithful left A-action on T and evaluation
against DB. On the D Q_A,D Q_B entries both socles are the simple
socles of the symmetric local rings, as the outgoing cross actions
on those entries are zero. On the T entry the two socles are exactly
the original ones. Thus equality of the original socles is preserved.
Apply the construction to the dual pair and then dualize back to
obtain the second identity. This proves (1) and the stated effect on
a preexisting equal top.

## A single auxiliary vertex

The auxiliary vertices can be identified. Take Q to be the symmetric
local trivial extension of k1⊕J_A⊕J_B with J_A J_B=J_B J_A=0.
Use the two projections to A₀,B₀. On A×Q take the old pair and
(mod Q,inj Q), with both arrows as before, again imposing zero
products of two arrows. The same coinduction proof gives

    Λ = [ A   T  ],      K = [ T   A  ],     Δ = [ B   DB ],
        [ DA  Q  ]          [ B   D Q]          [ T   Q  ]

with both cross products zero in each algebra. Indeed the two
additional maps in the endomorphism computation go respectively
from A to T and from B to D Q. They are zero on the other row,
so their products vanish even with the vertices identified. The
radical and socle calculations are unchanged. The common top
now has the p old left labels meeting the new right label, the
i old right labels meeting the new left label, and a single
edge between the two new labels. Dualizing adds just one
matched edge to a preexisting equal top.

## Exactness and ordinary extremal layers

For the following assertions use (1) in the original labels A,B,T.
Let H=Hom_A(T,−), L=T⊗_B−, and write Y=H(V), Z for the counterpart
pair. The common top matrix D₀ has no zero row or column. Indeed
each vertex summand on each side of the bimodule is nonzero by
faithfulness, and its top on the other side is nonzero. Thus H
detects nonzero modules by looking at socles and L does by looking
at tops. For a map in V, an epimorphism stays an epimorphism under
H since applying L gives the original map and L detects nonzero
cokernels. The kernel of the image epimorphism belongs to Y because
Y is resolving. Exactness of L on Y shows that the original kernel
is in V. This proves thickness of V. Dually a monomorphism in Y
remains monic under L by applying H, giving thickness of Y since
V is coresolving. Applying the argument to DT and the dual pair
uses the common socle, and gives thickness of C and Z.

For a B-module N and an A-module X, taking composition columns,

    top_A(L N) = D₀ top_B(N),         soc_B(H X) = D₀ᵗ soc_A(X).

Indeed the first follows by tensoring with T/J_A T, semisimple
on both sides. For the second use Hom_A(T/T J_B,X). In particular
these hold together on every corresponding pair X=L N, N=H X
in V and Y. Also

    H(J_A X)=J_B H X              for X in V.

The inclusion from right to left follows from the common radical.
On tops the map from Y₀=H X to H(top_A X) induces the map sending
a top vector y in Y₀ to the linear map t↦t⊗y into
(T/J_A T)⊗_{B/J_B} top_B Y₀. This detects nonzero top vectors
because D₀ has no zero column. Hence the reverse inclusion.

## Scope

In particular any nonzero discrepancy can coexist with equality
of the radicals, equality of the socles, thickness of both sides of
each pair, and the displayed strong control on the top incidence
matrix. These restrictions do not yet compare the two counts.
