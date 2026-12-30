# Every proper Rees enlargement creates a first-syzygy correction

Date: 2026-10-24T05:31:39+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Let A be a finite-dimensional algebra over any field k, and write J=rad A
and E=A/J. Let F and G be finite descending multiplicative filtrations,
with F^0 A=G^0 A=A, F^1 A=G^1 A=J, and F^r A contained in G^r A for
every r. Extend both filtrations by A in nonpositive degrees. Their Rees
algebras, inside A[t,t^-1], satisfy

    R=R_F(A) subset S=R_G(A).

Both are finite free over k[t], and they have the same localization at t.
The parameter t has degree -1. Put

    J_R=ker(R -> E[t]),       J_S=ker(S -> E[t]),
    Q=S/R,                    D=J_S/(S J_R).

The two quotient maps are induced by A->E. Their kernels are nilpotent,
since they lie in J[t,t^-1]. The module Q is a finite-dimensional
t-primary-torsion right R-module; D is a left S-module and a right R-module.

**Theorem.** There are natural identifications

    T_t(S tensor_R E[t]) = D = Q/(Q J_R).

In particular D is nonzero whenever F and G differ. Equivalently,
torsion-free basechange of the first-cover sequences of all simple modules
is possible only when R=S. Every proper such Rees inclusion fails to be
flat as a right R-module.

The term "first-cover sequence" includes its kernel. The projective map
onto each simple still basechanges to the usual surjection; it is the
basechanged old kernel that no longer equals the new kernel.

## 1. Computation of the torsion

Tensoring the quotient R/J_R=E[t] with S gives S/SJ_R. Its natural
surjection to S/J_S=E[t] has kernel D. Upon inverting t the map is an
isomorphism, because R and S have identical localizations. Therefore D
is t-primary torsion. Conversely E[t] is t-torsion-free, so every torsion
element of S/SJ_R belongs to D. This proves the first equality.

Both algebras surject onto E[t], and the map from R already does so.
Hence S=R+J_S, and R intersect J_S=J_R. It follows that

    Q ~= J_S/J_R

as right R-modules. Also SJ_R lies in J_S and contains J_R. The image
of the right action QJ_R is precisely SJ_R/J_R, so

    Q/(QJ_R) ~= J_S/SJ_R=D.

If D=0, then Q=QJ_R. Iteration gives Q=QJ_R^ell=0 once J^ell=0.
Thus S=R. Conversely R=S plainly implies D=0. No representation-type,
field-finiteness or finite-global-dimension hypothesis enters this argument.

If S were right R-flat, tensoring the injection t:E[t]->E[t] with S
would preserve injectivity, making S tensor_R E[t] t-torsion-free.
Thus every proper inclusion is nonflat.

## 2. The exact first-syzygy replacement

Apply the [torsion-free basechange formula](2026-10-24-045329-stretching-kills-height-but-transfers-exactness-defects.md) of Claim 83 to

    0 -> J_R -> R -> E[t] -> 0.

Writing N=(S tensor_R J_R)/T_t(S tensor_R J_R), it gives

    0 -> N -> J_S -> D -> 0.                       (1)

This can also be seen directly. The image of S tensor_R J_R in S is
SJ_R. Its kernel is t-primary torsion because the map becomes injective
after localization. Since S is t-torsion-free, that kernel is exactly
the entire torsion submodule. Thus N=SJ_R inside J_S.

If A is split basic, E is the direct sum of its simple modules. Taking
the corresponding right idempotent columns of (1) gives the correction
for each simple's first syzygy. At least one column D e_i is nonzero for
every proper enlargement. These corrections are not asserted to split.

Reduction modulo t gives the exact sequence

    0 -> Tor_1^(k[t])(D,k) -> N/tN -> J_S/tJ_S -> D/tD -> 0.         (2)

Here the two left terms J_S and N in (1) are free over k[t], so the
displayed Tor term is the entire left defect. Formula (2) keeps the usual
internal grading on Tor; no shift convention is suppressed by replacing
it with an unshifted kernel of multiplication by t.

For a finite t-primary-torsion module D, Tor_1^(k[t])(D,k) and D/tD
have the same ungraded k-dimension, by decomposing D into cyclic modules
k[t]/(t^a). Thus the correction creates and kills equally many vector-space
dimensions at the special fibre. Equality of total dimensions does not
identify the B_G-modules or their internal degrees, and does not supply
the new resolution.

## 3. Scope for the repair program

Increasing the finite full module category increases its categorical
radical filtration on the original projectives, so the theorem applies
whenever that enlargement changes the corner filtration. Adding an object
without changing the filtration gives R=S and is not excluded.

Claim 83 isolated two apparent requirements: reduce a projective-tail
height and avoid the earlier tensor-basechange torsion. The theorem shows
that requiring avoidance for all the original simple resolutions is too
strong: it forbids every proper Rees inclusion already at their first
syzygies. Successful repairs must explicitly replace those syzygies and
their subsequent resolutions. They cannot transport the entire old family
by torsion-free tensor product and merely split its tail.

In particular the successful fourteen-object to fifteen-object repair
necessarily has nonzero D. Its finite-global-dimension target does not
contradict this theorem: it uses new kernel structure. Determining the
individual columns of D there is a concrete way to identify that change.

This does not rule out a finite category with a good corner, a repair using
new resolutions, or a positive-grading construction not related by inclusion.
The [selective repair](2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md) shows that the required corrections can be made in a concrete infinite-to-finite example, and the [auxiliary-lattice criterion](2026-10-24-053139-finite-correction-criterion-with-auxiliary-lattices.md) gives a sufficient finite certificate that permits them. The full CDC goal remains open. No computation or data output is used.
