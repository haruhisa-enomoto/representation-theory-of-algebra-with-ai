# Independent exact specialization of all four finitistic dimensions

Date: 2027-01-01T07:32:00+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let C=ℤ[t₁,…,t_d], X=Spec C. Specify four functions
f_L,B_L,f_R,B_R on X with values in {0,1,…,∞}.
There is a single finite free algebra table over C
with these little and big left and right finitistic
dimensions over every field if and only if, separately
on each side,

* f≤B and f=0 iff B=0,
* {f≥n} and {B<n} are uniformly computably enumerable
  unions of constructible tests.

In particular there is **no further condition linking
the two sides**. The table can be made connected with
split semisimple quotient, radical sixth power zero and
Dᵇ(A-mod)=thick(A⊕DA) on every fibre. For d=0 one can
use at most 16 simple modules. If all prescribed values
are positive, one can use a connected split basic table
with 12 simples and radical fifth power zero, for any d.

For positive values at most two the same independence
already holds for connected split basic algebras with
seven simples and radical cube zero.

## 1. Joining the two constructions

Use the [full one-sided classification](2027-01-01-073036-exact-specialization-of-both-finitistic-dimensions-including-zero.md)
or, for positive values, the [positive classification](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md),
both at proved/agent status. Necessity already follows.
For sufficiency make algebras A₁,A₂ realizing the
respective prescribed pairs on the left and zero on
the right. On each choose a main block of the proof
there and the right module D_i given by its disk D_a
at vertices 1,0, pulled back by scaling when that is
used. Extend by zero elsewhere. This is a module by
the projection to the block. It is killed by the
square of the radical, even where the scaling makes
the single arrow action vanish. The square-zero ideals
and the added connections from that construction
annihilate it.

Form the triangular algebra

    A = ( A₁          0    )
        ( D₂⊗D₁      A₂ᵒᵖ  )

where the tensor is over the ground ring and D₂ acts
as a left module for A₂ᵒᵖ. It is free with the same
fixed terms on every field specialization. The new
connecting products use at most one radical factor
on either side, so the two stated radical bounds
follow from those on the diagonal blocks. The two
nonzero modules and connectedness of each block give
connectedness.

Take a minimal finite-length projective resolution of
a left A-module, with either finite or arbitrary terms.
Restriction to the A₁ vertices is a minimal projective
resolution there, allowing zero. The final nonzero
term in positive degree cannot have a projective from
the A₂ᵒᵖ vertices. Indeed for every primitive vertex
there is an element at that vertex of the right socle
of A₂ᵒᵖ in the old square-zero ideal, from the left
simple copies of the disk summands of A₂. This is
still true at scaling zero. Those elements are also
killed by multiplication into D₂⊗D₁. Hence a radical
map out of such a projective kills a nonzero element,
contradicting injectivity. This proves both left upper
bounds.

For the lower bounds, all displayed witness resolutions
on A₁ in the cited proofs have

    H_j(D₁⊗_{A₁} P)=0                       (j≥1)

for their minimal resolutions P. Indeed this test is
zero on other blocks and an exact disk on the columns
of the chosen main block. For the witnesses that are
quotients by embeddings into the ideal, the degree-zero
homology on the embedded module is zero as well, from
the same disks. The positive witnesses at scaling zero
of a particular block, if any, come from a different
block. Thus inducing the resolution along the first
vertex block of A gives a resolution of a module of
the same size class. On the first block it is the old
resolution, and on the second the positive homology
vanishes by the displayed test. Minimality and the
last degree are preserved. This proves both equalities
on the left. Applying the argument with A₁ and A₂
interchanged gives the right equalities.

For thick generation, the first syzygy of DA still
contains all simples on the A₁ vertices as summands.
Indeed the old simple copies in the radical at 1 are
in the square-zero ideals killed by the new products.
They remain independent modulo the radical square
and outnumber the relevant socle multiplicities in
DA, which have not changed. The old right socle at 1
still gives the required projective in the cover.
The same argument over the opposite algebra gives all
right simples on the A₂ vertices. Dualizing those
thick inclusions gives the remaining left simples.

## 2. The small range at radical cube zero

For functions with values in {1,2}, on each side use
the three-simple [pd-two construction](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md)
with input H₁ from [§2 of the positive classification](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md#2-input-algebras-deciding-an-indexed-pair-of-tests).
These results are used at proved/agent status. They
give precisely the desired tests for attaining two.
Again choose D_i=D_a.

To keep the radical cube zero insert a vertex carrying
the algebra K=k[x,y]/(x,y)², defined by the same table
over C. Write S for its simple module. Use instead of
the single connection the two bimodules

    S⊗D₁             from A₁ to K,
    D₂⊗S             from K to A₂ᵒᵖ,

with product zero. All products with two radical
factors acting on any such bimodule vanish. The
socle elements x at the middle vertex in both
directions exclude that projective from the last
term of a minimal positive resolution, exactly as
for A₂ᵒᵖ above. For the lower witnesses on A₁ the
test D₁ still has zero positive homology. This is
immediate for the resolution in (1) of the pd-two
proof and for its single b₀ injection in degree one.
The same applies on the opposite side. The two
independent radical generators at the middle vertex
give its simple in the first syzygy of the dual
regular module by the same socle argument. This
proves the remaining assertions.
