# An ordinary cap for the even CN core transfer

Date: 2026-09-27. Constructing author: /root.
Status: proved/agent bridge. The actual CN-to-core transfer is a separate
authored dependency; this note does not independently audit that argument.

Let S be an ordinary selected strip pattern contained in columns≤h, with
a_h selected and b_h unselected. The supplied CN even-tail interface has
an extra vertex D with the following behavior:

1. A core source has the same recurrence on columns≤h as for the ordinary
   empty right ray. Each positive visit to b_h sends a rightward impulse
   whose sole additional proper kernel is D; it returns no positive input
   into the core.
2. D as an initial source enters the core through b_h with exactly the
   two-level state of the ordinary cap source b_(h+1). Subsequent core
   inputs have the zero-feedback response in item 1. The supplied fresh
   interface in fresh/cn-incoming-tail.md proves this statement even when
   an opposite physical boundary is reached. When the whole left
   continuation is ordinary, this specializes to the single leftward
   b-row ray described below.

This note realizes that interface by an ordinary selected strip. Keep S
on columns≤h. Leave both vertices a_(h+1),b_(h+1) unselected and select
both vertices in columnh+2. Identify D with b_(h+1).

## The core-entry impulse

Use θa_i=a_(i−1)+b_(i+1), θb_i=b_(i−1)+a_(i+1), and τ swapping rows.
For a unit positive entry from b_h into the added tail, take time0 at
its newly reached a_(h+1). The next θ-output is

    a_h + b_(h+2),

both selected. Hence all later positive tail coordinates are zero, and
at the following step −τa_(h+1)=−b_(h+1) contributes exactly one D to
the kernel. There is no output returning to b_h: the only left output
of a_(h+1) is the selected a_h. This tail response is independent of
all earlier core history. Arbitrary nonnegative entry pulses superpose:
the response has positive support only at a_(h+1), negative support only
at D, and these are distinct vertices. Thus the core evolution is exactly
the open-ray evolution, with the stated added D-kernel for each visit to b_h.

## The D-source

Start instead at D=b_(h+1). Its first positive output is b_h, while the
other output a_(h+2) is selected. At the next level, the a_(h+1) term from
θb_h cancels exactly the translated initial source τD=a_(h+1). Therefore
the only remaining unabsorbed propagation is the leftward b-row ray.
At a selected b_j it is absorbed; the next negative output is a_(j+1).
This is the stated kernel κ, with selected terms ignored. The same
calculation gives no proper kernel when the ray has no selected absorber.

More generally, the cap source reaches b_h with the stated two-level state.
Its later core behavior is determined by the original core recurrence;
every subsequent entry into a_(h+1) has the zero-feedback response above.
Thus the cap is a local replacement composable with any established
opposite-boundary realization, without an assumption about where the
leftward ray is first absorbed.

The extra source a_(h+1) itself has precisely K={D}. No source in the
core or at D has a_(h+1) as a proper kernel target, by the two calculations.
Thus this added vertex has no incoming kernel edge. Both selected cap
vertices have no role as relative-kernel sources.

## Height consequence

The augmented core-plus-D graph is exactly the restriction of this ordinary
capped-strip kernel graph after deleting the no-incoming a_(h+1) vertex.
Conversely restoring that vertex adds only its edge to D and cannot create
a cycle. Hence an acyclic augmented graph gives an acyclic capped ordinary
graph. The constructing authors' general ordinary-strip theorem now implies
source height≤3 and image height≤2 for the whole capped graph, and thus for
the augmented graph. In particular D has height≤2 because a_(h+1)→D in
the cap, even if D had no incoming edge in the augmented graph itself.

## Authored dependencies

The exact composable core transfer and the bound on every original
free-tail/fork source are separately supplied in fresh/cn-incoming-tail.md.
The latter uses right-add(T) approximations to bound Hom-projective
dimensions directly; no classification of all original tail kernel heights
is inferred here. The general ordinary-strip theorem and the opposite-end
reflection or transparent transfer remain separately attributed ingredients.
