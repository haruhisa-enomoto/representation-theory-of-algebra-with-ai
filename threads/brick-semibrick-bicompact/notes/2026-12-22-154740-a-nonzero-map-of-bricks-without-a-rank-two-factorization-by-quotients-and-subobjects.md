# A nonzero map of bricks without a rank-two factorization by quotients and subobjects

Date: 2026-12-22T15:47:40+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Over an infinite field k take arrows

    a:1→2,      b:2→1,      c:1→3,      x:3→3,

with relations ba and xx in **traversal** order (so 2→1→2
is zero). This is finite-dimensional since paths of length
at least five vanish. Use representations in arrow direction.

Take the uniserial B of word abcx. At 1 use basis v,w,
at 2 a vector u and at 3 vectors y,z. The nonzero actions
on basis vectors are

    av=u,       bu=w,       cw=y,       xy=z.

There is one basis vector at each successive radical layer
in the order v,u,w,y,z. The layers are simple, which gives
uniseriality by Nakayama. Take Q=B/kz. Both are bricks.
Indeed in either module, a proper nonzero image of an
endomorphism would have to be a proper suffix starting
in type 1 carrying the successive arrows of a prefix.
The only other occurrence of 1 starts with c and has a
zero a-action. Equivalently check the commuting matrices,
which give just scalars.

The projection B→Q cannot be replaced by a nonzero
composite of epimorphisms followed by monomorphisms
between bricks with each step in a rank-two wide.
Indeed the intermediate image would have to be both
a nonzero quotient of B and a submodule of Q. A prefix
ending in 3 has length four or five. Hence that image
is Q and the only nontrivial step would be B→Q itself.
Any wide containing these two contains S₃ by the kernel,
then the prefix with layers 1,2,1 by a further quotient.
Taking the image of the endomorphism from top to socle
gives S₁, and kernels and cokernels now give S₂ as well.
Such a wide is the whole rank-three category.

Here Q is in R(B) of [the two-semibrick test](2026-12-22-154709-nonzero-hom-by-two-semibricks-of-proper-sections.md).
In fact Q surjects onto all the other proper quotients,
so T_B=tors Q. This is an example with the stated map
in the canonical list itself.

The algebra is E-infinite. Keep the actions at 1,2 and
identify the space at 3 with that at 1 by taking c to be
the identity. For every nonzero λ∈k put xw=λv and xv=0.
For a morphism between parameters λ and μ the matrix on
1 and 3 must be the same, of the form

    v ↦ r v + h w,       w ↦ r w,

with scalar r on 2, by the other arrows. Commutation with
the loops forces h=0 and (λ−μ)r=0. This gives an infinite
semibrick of a fixed class. Thus this obstruction to a
rank-two refinement leaves the E-finite case open.
