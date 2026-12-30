# Recovering stable modules from a projective base change orbit

Date: 2026-12-16T06:52:20+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Let A be basic and finite dimensional over algebraically closed k.
Take a full sign partition I,J of its primitive idempotents, both
parts nonempty, and put e=Σ_{i∈I} e_i and f=1−e. Use the
[hereditary restriction](2026-12-06-213112-nonnegative-hereditary-roots-on-presilting-rays.md)
to the bipartite quiver Q with arrows i→j a basis of e_j A e_i
for i∈I, j∈J. Use left modules, P_i=A e_i. Fix a two-term presilting differential

    L : ⊕_{j∈J} P_j^{q_j} → ⊕_{i∈I} P_i^{p_i}

with p_i,q_j strictly positive and set g=(p,−q). We write its
entries in evaluation order. For a Q-representation Y, replace each
entry x∈e_j A e_i by the linear map Y(x):Y_i→Y_j, obtaining

    D=L_Y : ⊕_i Y_i^{p_i} → ⊕_j Y_j^{q_j}.

This uses only Q. For A-modules it gives Hom_A(L,Y).
Call the images of the differential under all changes of bases
of both projective terms its orbit. These include changes using
the radical of A.

## The test

Write d₊=Σ_{i∈I} dim Y_i, d₋=Σ_{j∈J} dim Y_j and
m=1+max(d₊²,d₋²). The following conditions are equivalent.

1. Every differential in the orbit of L^{⊕m} evaluates invertibly
   on Y.
2. Y has a filtration by restrictions of g-stable A-modules Z
   with L_Z invertible.
3. For every h≥1 every differential in the orbit of L^{⊕h}
   evaluates invertibly on Y.

In particular for g-stable Y over Q the test recovers precisely
the A-actions inverting L, and the action is unique. In general
the filtration in condition 2 is in Q-modules. An arbitrary
extension there need not lift. The Z in condition 2 are exactly the
stable A-modules at g by the usual semistable category theorem.
All the tested orbits are open.

There is also a stability assertion on the presentation side.
If L is indecomposable presilting, take the **transposed**
coefficient matrices of the differential as a Q-representation
of dimension (p,q), writing each map k^{p_i}→k^{q_j} in
evaluation order. This representation is stable at every strictly
positive linear combination of the weight vectors

    ( (dim Z_i)_{i∈I}, (−dim Z_j)_{j∈J} )

for the g-stable A-modules Z. This holds for every representative
of the projective orbit, including the [tree representatives](2026-12-06-220120-tree-representatives-and-bounded-pieces-of-rigid-presentations.md).
In particular the simultaneous endomorphisms of the coefficient
tuple are just scalars throughout that orbit.

## First reductions

Condition 2 implies 3 by the action of projective automorphisms on
evaluations at A-modules and block triangularity on a filtration.
Condition 3 implies 1. Suppose 1 holds. Thus L_Y itself is invertible,
and each subrepresentation gives an injective evaluation by
restriction. This says g[Y]=0 and g[U]≤0 on all subrepresentations U.
Pass to the stable factors in the semistable category. Evaluation
of each differential on the filtration is block triangular with
square diagonal blocks. Thus each factor still satisfies condition
1 with the given m, which is at least its own bound. We can assume
Y nonzero stable and D invertible.

## The inverse blocks

Use as maps on the vertex spaces all Y(x) and all blocks of D⁻¹,
the latter going in the reverse direction. These maps together
with the vertex projections generate the full matrix algebra on
⊕Y_i (over all vertices). Indeed a subrepresentation preserved by
the inverse blocks has invertible evaluation and hence weight
zero. Stability gives irreducibility, so the assertion follows by
matrix density. In elementary terms, the space is a simple module
with scalar endomorphisms over this generated algebra, and the
orbit of a tuple of independent vectors spans the full product:
any proper submodule of that product would be annihilated by a
nonzero scalar row to the simple module.

In particular on the sum of negative spaces the matrix blocks
of paths formed from the pairs

    Y(x) (D⁻¹)_{v,w}

and the vertex idempotents span the full algebra. Here v denotes
an individual positive slot, w an individual negative slot.
It suffices to take paths of at most d₋²−1 pairs. Indeed equality
of consecutive spans implies stabilization, and dimension starts
at least at one. Use the reverse pairs on the positive spaces for
the analogous assertion there.

## Recovering multiplication on the negative side

Fix a negative slot u at vertex i, and z∈e_j A e_i with j negative.
Choose a negative slot w at j. For a differential T denote by T_z
the evaluated single row with entries Y(zx), for x the corresponding
entries of row u of T. Denote by T_Y its full evaluation.
In particular L_z is defined without any presumed action of z.

On ℓ+1 copies, 1≤ℓ≤m−1, take a block upper bidiagonal differential
with copies of L on the diagonal and arbitrary differentials
T₁,…,T_ℓ on the first superdiagonal. This is in the orbit of
the sum. Indeed each superdiagonal can be cleared successively
by projective row and column operations since every T is a sum
of a multiple of L on each side by presilting. Add an unchanged
direct summand of copies of L to reach m when necessary.

Now add t times z times row u of the first block row to row w
of the last, using t∈k. This is an invertible projective change
for every t. The determinant of its evaluation is constant in t
since it never vanishes and k is algebraically closed. Differentiate
at zero. Write E_w for insertion into slot w in the negative sum.
The logarithmic derivative is the trace of the change times the
inverse. The only changed blocks are in the first two columns of
the last block row, with derivatives E_w L_z and E_w (T₁)_z.
Using the last block column of the inverse and dropping an overall
sign gives

    tr( ((T₁)_z − L_z D⁻¹ (T₁)_Y) D⁻¹
            (T₂)_Y D⁻¹ ⋯ (T_ℓ)_Y D⁻¹ E_w ) = 0.                    (1)

For ℓ=1 the product after the first D⁻¹ is E_w. For fixed T₁,
vary the other T's with a single nonzero entry at a time.
The maps after the first D⁻¹ span all maps from Y_j to the
negative sum, as w and ℓ vary. Indeed the slot choices allow
any successive inverse blocks and arrows with matching vertices
in a path, with arbitrary final output slot. The empty path uses
the choices of w alone. At most d₋²−1 pairs suffice by the
preceding section. Thus by the full rectangular trace pairing,

    T_z = L_z D⁻¹ T_Y                       for every T.            (2)

The images of all incoming arrows span each negative space by
invertibility of D. Using T with one entry in any row other than
u makes the left side zero, so L_z D⁻¹ vanishes on every slot
except u. On slot u it defines a map Y_i→Y_j, denoted by Y(z),
satisfying

    Y(z x) = Y(z) Y(x)                       (x∈fAe).

This determines it independently of u, with the equation read
on compatible blocks. The maps so obtained are linear, unital
and multiplicative on fAf by testing on incoming arrow images.
The argument with duals, opposite algebra and transposed
differential (the dual of projectives into the regular module)
recovers the action of eAe on the positive side, giving
Y(xz)=Y(x)Y(z) there. The bound uses d₊² on that side.

## Completing the action and the assertion for coefficients

It remains to recover eAf. The positive spaces are jointly
detected by all outgoing arrows, by injectivity of D. For b∈eAf
define Y(b) on the negative sum by

    Y(b) Σ Y(x_i)z_i = Σ Y(bx_i)z_i,             x_i∈fAe,

where z_i are in the positive sum. Applying any Y(x) to the
right side gives Y(xb)Σ Y(x_i)z_i by the two diagonal actions
just recovered. Thus the rule is well defined and gives both
required products with fAe. Products with the diagonal actions
follow by evaluating on the same generators. This is the unique
A-action extending the arrows. Stability over A follows at once
from stability over Q, proving 2.

For the coefficient assertion, invertibility at each Z implies
the semistability inequality on every subrepresentation of the
transposed coefficient tuple, by restricting the tensor sum of
its matrices with the arrow matrices on Z. There are n−1
independent dimension vectors of these stable Z when L is
indecomposable, by the [presilting ray calculation](2026-12-06-213112-nonnegative-hereditary-roots-on-presilting-rays.md#finiteness-for-real-and-isotropic-coefficients).
Thus equality at a strictly positive combination implies that
the subdimension vector is proportional to (p,q). This is
primitive by completion, proving stability.

## Scope

For an arbitrary differential L of the indicated shape, the
filtration conclusion is still equivalent to testing the orbits
of **all** upper bidiagonal differentials with copies of L on
the diagonal, testing the same total number m of copies and
including shorter lists padded by unchanged copies. Indeed on
an A-module inverting L every such differential evaluates
invertibly, and the proof of (1) only used these orbits. Testing
just the direct sum under changes of bases in our original
statement used presilting to clear the superdiagonals.

## Canonical implications

This strengthens the coefficient conclusion of the hereditary
restriction argument from generic Schur roots to stability in the
whole projective orbit. It also recovers the stable objects from
finite tests on projective changes of bases, independently of
coverage at other weights. It does not bound the number of rays.
