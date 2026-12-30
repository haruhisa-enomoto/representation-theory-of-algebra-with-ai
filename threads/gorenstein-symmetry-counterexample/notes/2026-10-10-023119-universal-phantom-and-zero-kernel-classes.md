# The rational coefficient is a universal phantom, including its kernel category

Date: 2026-10-10T02:31:19+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

The ordinary25-dimensional Liu–Shen algebra A has the full projective
exceptional collection and the nonfull exceptional collection (E,F,G).
Let P be either admissible phantom orthogonal to B=thick(E,F,G).
For every smooth proper enhanced k-linear category C over k=Q,

    K0(C tensor P)=0.

In particular K0(P^op tensor P)=0. The identity, all Serre kernels,
and all perfect endofunctor kernels on P have zero class in the
Grothendieck group of the kernel category itself. This is stronger than
only the vanishing of their induced maps on K0(P).

## An integral matrix proof

Use left modules and the projective basis (P1,P2,P3), with ordinary
projective dimension vectors

    (1,4,13), (0,1,5), (0,0,1).

The source objects have ordinary dimension vectors

    E=(3,2,1), F=(1,1,1), G=(1,2,4).

Their projective-coordinate columns form the integral matrix

    M = [[3,1,1],[-10,-3,-2],[12,3,1]],
    M^-1 = [[3,2,1],[-14,-9,-4],[6,3,1]].

Direct integer multiplication gives both products equal to the identity.
These equalities can also be read from their finite projective resolutions;
no numerical generation criterion for thick categories is being used.

Put G0=K0(C), with no torsion-freeness assumption. Tensoring the full
projective exceptional collection of A with C gives a semiorthogonal
decomposition and identifies K0(C tensor Perf(A)) with G0^3. Tensoring
the exceptional collection of B similarly identifies K0(C tensor B)
with G0^3. Under these identifications the inclusion map is exactly
M acting on G0^3. Indeed a finite projective resolution of each E,F,G,
externally tensored with an object of C, gives its projective-coordinate
column, and these external objects generate the K0 group of each
semiorthogonal component.

The inverse integral matrix acts on any abelian group, so this inclusion
map is an isomorphism. On the other hand admissibility gives the direct
sum decomposition

    K0(C tensor Perf(A))
      = K0(C tensor B) direct_sum K0(C tensor P),

with the indicated inclusion as its first summand. Therefore the
second summand is zero. The other phantom orientation is an admissibly
Serre-rotated equivalent category and has the same conclusion.

Tensor products here mean the idempotent-complete perfect tensor products
of the enhanced categories. Smooth properness ensures that the relevant
admissible embeddings and their perfect-kernel adjoints tensor to the
stated semiorthogonal decompositions.

## Kernel and numerical consequences

Take C=P^op. The diagonal of P is perfect by smoothness and nonzero
because P is nonzero. Nevertheless its class is zero in K0(P^op tensor P).
Every other perfect kernel has zero class in this group as well.
The Euler pairing of any two kernels is consequently zero. For example

    chi(RHom_(P^op tensor P)(Delta,Delta))=0.

This conclusion does not identify the complexes with zero and does not
make an actual counit, unit or natural-transformation component invertible.
In particular it does not produce a finite coefficient satisfying an
object-level self-similarity relation. Dimension and compactness
obstructions established elsewhere remain applicable.

Hochschild homology also vanishes after tensoring P with any smooth
proper C, by the field-valued Kunneth formula and HH_*(P)=0. If C is
nonzero, C tensor P is nonzero: choose nonzero objects in both factors;
the tensor product of their identity classes is nonzero in the cohomology
of the external object's derived endomorphism complex. Thus the term
universal phantom has its usual meaning here.

## Literature and precise use

The literature framework is Gorchinskiy–Orlov, Geometric Phantom
Categories, arXiv:1209.6183v3, Proposition4.4; local
references/items/arxiv/1209.6183v3/source/arxiv-source.tex lines969–993
identify universal phantomness with a zero K-motive in the geometric
setting. The argument above is the elementary tensor-semiorthogonal
proof for this explicit algebraic coefficient, not an assertion that the
geometric proposition applies to an unspecified dg category without a
transport theorem. The Liu–Shen input is arXiv:2609.27191v1, local
draft5.tex lines1130–1137 for the two exceptional collections and the
phantom conclusion, together with the existing exact source modules.

For the campaign this rules out a further numerical repair test: passing
from objects of P to its finite perfect bimodule category does not
restore a nonzero Euler class that could distinguish the adjunction
sides. The localization and finite-return questions still require the
actual kernel maps and proper finite modules. No new computation or
GSC counterexample is established by this observation.
