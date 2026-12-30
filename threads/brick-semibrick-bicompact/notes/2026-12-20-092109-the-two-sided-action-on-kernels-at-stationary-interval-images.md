# Every visible element acts on both sides of each stationary kernel

Date: 2026-12-20T09:21:09+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Dependencies: 2026-12-20-091027-the-effective-stabilizer-of-a-lift-and-the-quotient-interval.md, 2026-12-12-210451,
2026-12-12-213539, 2026-12-16-080608 and 2026-12-16-082247.

Use the minimum model B, with original interval limit R and simple
target F. Suppose the interval simples stabilize. Write A=im(R→F),
a finite algebra. Use the increasing finite interval images
B_i=im(S_i→R) whose union is R. For sufficiently late i these
surject onto A and have the same simple restrictions and rank.

Fix i on that tail. For every finite quotient R→Q through which
R→A factors, with J=ker(B_i→Q), the conclusion below holds
when B_i→Q is onto.

    If a∈B_i has nonzero image in A, then aJ≠0 and Ja≠0.          (1)

In particular both the left and the right socle of B_i are
annihilated in A. No such B_i is a retract by an algebra map
through which R→A factors.

## Proof

Use integral g near the strict separator θ in direction, with
ordinary modules M_g as in the minimum model. Write

    C_i(g)=B_i⊗_B M_g.

For every fixed i, extension of the two-term resolution of M_g
gives a resolution of C_i(g) by the ordinary Tor test against
D((B_i)_B)∈t. The unit onto C_i(g) is epic by the sign on
D(B_i/B)∈f. The signs are those of 2026-12-12-210451. The
induced resolution is presilting since C_i(g) belongs to Fac M_g
on restriction. The projective lattice of B_i identifies with
that of B by the rank and stabilized simple comparison.
Consequently B_i has local integral coverage at the transported
θ, and the module obtained by any such covered g in this
identification is C_i(g). Morita equivalence may be used to take
B_i basic for all numerical fan tests. In the original coordinates

    dim End_{B_i} C_i(g) = gᵀ L_i g,                               (2)

where L_i is the matrix of old corner dimensions. This follows
from the resolution and restriction adjunction.

The restricted pair (t,f) on B_i-mod is a torsion pair by the
interval signs. Its labels restrict to B-labels. For all
sufficiently long B-labels the B_i-action factors through A,
since they admit A by the stage test, and the action on either
label sign is unique by the corresponding source or target test.
They are faithful over A. Hence the induced torsion pair on
B_i/B_i a B_i has bounded label lengths on both sides. Indeed
submodules and quotients of a module over this quotient still
belong to it. For this last observation the restricted pair on
the quotient is formed by taking the original decomposition,
whose two terms are automatically annihilated by the ideal.

Choose a nearby integral weight from strictly below θ in the
old coordinates. Its torsion class after restriction to the
quotient just described is exactly that induced pair by the
bounded label signs and strict separation. The same is true on
the upper side. The classes of such lower and upper choices
converge from within t and f on their respective sides. In
particular fix a lower full chamber L over B_i with its torsion
class inside t containing the induced positive class in the
quotient. The containment L⊆t follows directly from negativity
on nonzero members of f by choosing the old weight coordinatewise
below θ. All sufficiently close integral weights then have their
strict torsion class containing L, and restrict to the same pair
on the quotient. We can use a common neighborhood for these
conditions with a fixed element a.

Now (5) and (6) of 2026-12-20-091027-the-effective-stabilizer-of-a-lift-and-the-quotient-interval.md give

    dim im(End_{B_i} C_i(g) → Endₖ(a C_i(g))) ≥ c_i ‖g‖²          (3)

for some c_i>0. To give the details, set X=f_L C_i(g). Then
X/(B_i a B_i)X is in the induced positive class and the submodule
of X annihilated by B_i a B_i is in the induced negative class.
Thus the image of every endomorphism of X killing aX is zero.
The strict positive bound for dim End X in (6) applies because
the transported θ is missing. Otherwise a weak interval of
functorially finite classes could occur at θ. Here θ is strictly
separating on the transported pair, so coverage would place it
in a full chamber, forcing a functorially finite pair with bounded
label lengths. The long B-labels with their A-actions contradict
this. The lower bound applies using only local integral coverage.
It descends to (3) by surjectivity in (6).

Assume aJ=0. For j≥i each endomorphism of C_i(g) extends to
one of C_j(g) and then to one of Q⊗_B M_g by functoriality of
induction, since B_j→Q exists. The quotient C_i(g)→Q⊗_B M_g
has kernel J C_i(g) because B_i surjects onto Q. Any endomorphism
whose extension to C_j(g) vanishes thus has image in J C_i(g),
and kills a C_i(g) by the assumption. Consequently (3) gives

    c_i ‖g‖² ≤ dim End_{B_j} C_j(g).

For fixed j let g approach θ in direction and use (2) to get
c_i ‖θ‖²≤θᵀ L_j θ. This contradicts its convergence to zero
in 2026-12-12-210451. The opposite argument proves Ja≠0.
Apply (1) to Q=A and use J⊆rad B_i to get the socle assertion.
For a retraction take Q=B_i, which would give J=0.
