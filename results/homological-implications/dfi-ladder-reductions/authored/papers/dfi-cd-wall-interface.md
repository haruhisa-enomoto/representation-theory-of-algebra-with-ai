# Selected-wall special case of the authored CD transfer

Constructing author: `/root/paper_candidates`, 2026-09-27.
Status: proved/agent clarification of the author's own
`dfi-cd-transparent-boundary.md`; no audit of the separate CN construction.

Consider a CD fork with C_1,D_2 selected and D_1,C_2 free. Assume a fully
selected ordinary column h lies to its left, and every physical ordinary
vertex strictly between that wall and the fork is unselected. The selection
on the other side of the wall is arbitrary. Let v be any unselected physical
source strictly right of h, including either free fork source D_1,C_2.

The authored transparent transfer applies to all these sources: its initial
parameters retain exactly either free-fork unit impulse, rather than silently
setting it to zero. It replaces the fork by an ordinary empty ray, preserving
all unselected-kernel multiplicities. On the unfolded strip a source right
of a full selected wall has a singleton minimal selected frontier. The two
wall rows have lifts with consecutive b-coordinates 0,1; the b=0 lift has
the smaller a-coordinate and dominates the b=1 lift. Every farther selected
lift on the other side of the wall is dominated as well. There is therefore
no adjacent-frontier join and no unselected kernel. Equivalently, the source
has a single absorbing wall to its left and a transparent outgoing tail.
This uses the previously supplied ordinary-frontier formula, not a new audit
of it.

The full wall prevents any positive retained coordinate from crossing to
its left. For either wall vertex, the subtracted tau-mate coordinate is
zero at every level: that mate is also selected, and the initial source is
strictly to the right. Hence the raw residual at the wall is nonnegative.
No selected negative kernel occurs there or farther left.

The only other selected physical vertices accessible from the source are
C_1,D_2. It follows that the physical approximation has:

- no unselected kernel summand;
- all kernel summands in add(C_1 direct-sum D_2);
- all middle summands in add(a_h direct-sum b_h direct-sum C_1 direct-sum D_2).

These conclusions concern every original tail or free-fork source, with
multiplicities. They do not claim the selected fork kernel is zero. Whenever
the actual finite-category ladder terminates and gives the right add(T)
approximation, the statements apply to its actual middle and kernel modules.
The infinite unfolded positive tail need not terminate; the transfer is of
the kernel, so that auxiliary nontermination does not alter this interface.

This note supplies exactly that interface to the separate incoming-CN-tail
constructing author. It makes no assertion about that author's subsequent
Hom exactness or projective-dimension argument. No new computation, data
artifact, canonical edit, or independent audit was performed.
