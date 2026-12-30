# A fixed-source barrier to adding the B(x) evaluation output

Date: 2026-10-24T21:38:41+09:00
Agent: /root/geometric_orientation

The proposed action change and its required lift were identified by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or parameter search is used.

Keep the actual W31, quotient eta:W->E, kernel N=D plus Z_b, and enlarged
host B_new and F_i^{++} of
`2026-10-24-211137-a-terminal-augmentation-correction-restores-the-negative-unit-after-enlarging-the-bimodule.md`.
Write U=(I tensor P0) plus P1, K=ker(U->X), and B(v)=v tensor b.
This note varies only the old p-channel R-map nu_p:A->N; the old C
channel remains zero and the new Z-evaluation p-channel remains onto N.
It does not vary the underlying R-extension or the enlarged host.

## 1. A source-Hom fact with its actual reason

Every R-map X->E has vertex-zero image in the p coefficient row,
and more precisely in p_0 I. Indeed X is killed by the coefficient
ideal. The coefficient-ideal annihilator of E is

    J1_p plus Q_h1 plus Q_h2 plus S2_pc plus S2_pd.

The a' map of X is onto, so the two terminal simples receive no maps.
Maps from X to either Q chain are augmentation maps at vertices 1,2
and zero at vertex 0. Maps from X to J1 have coefficient parameter t
and send its vertex-zero I into tI. This proves the assertion.

In W, the preimage of that vertex-zero p row consists of that same
p row and the kernel vector y_0. Both kill b. Thus

    eta(w) in image[Hom_R(X,E) at vertex0] implies w b=0.        (1)

The added D has no further vertex-zero vector, and Z_b has none;
this is exactly where the specified extension is used.

## 2. Every nonzero incoming p operator forces nu_p(B(v))=0

Let f:F_i^{++}->W be a map for the altered action. Let mu be its scalar
on the p/Z evaluation quotient, equivalently the coefficient detected
by the new ideal L. Precompose its first-coordinate map with U->U_i
and call the resulting R-map a:U->W.

For every k in K, choose an old evaluation theta supported on the
vertex-1 free-T summand of X with theta(1)=k. These are actual elements
of M=Hom_T(X,A). Compatibility on the second old P1 generator gives

    a(k)=mu nu_p(k).

Other components of that generator's image have zero old M action,
because only the p tensor channel is used. Hence eta a(K)=0. The
ordinary quotient U/K=X therefore supplies an actual factorization

    eta a = phi rho,        phi:X->E.            (2)

For v in I, apply (1),(2) to the vertex-zero vector v tensor e0. It
follows that

    a(B(v))=a(v tensor e0)b=0.

The same evaluation compatibility gives a(B(v))=mu nu_p(B(v)). Thus

    mu nu_p(B(v))=0 for every v in I.             (3)

In particular any nonzero p operator requires nu_p to vanish on the
whole B(v) family. This treats arbitrary correction maps; it is not
an obstruction found only for the previously chosen explicit lift.
No assumption that nu_p factors A/IA is needed for (3).

## 3. Consequence for the specified naive output

The map A->Z_b sending B(x) to h_b, B'(x) to h_b', and the other
A/IA summands to zero is an actual R-map. Add it with any nonzero
scalar to the fixed p channel. It still kills IA, so the annihilator
V and the ordinary quotient E are unchanged. But (3) kills every
incoming p operator from all five F_i^{++}.

For this specific modification the quotient W/V is still Z, so those
are all possible nonzero incoming operators. The original annihilator
contribution is alpha(V)=0. Hence the altered adjunction has alpha=0,
beta=1 and Cartan determinant zero. The directed q->b map remains,
but the four operator contributions responsible for the negative unit
have been lost.

The concrete lift defect in the existing kernel construction is the
same relation: sending the first P0_x generator to h produces h_b
on B(x), while the first C(1) relation then has an h_a' component
outside N. Formula (2) explains why arbitrary kernel corrections in
the fixed source cannot remove that conflict.

This is a boundary for the specified underlying extension and host,
not a theorem about every new extension or enlarged evaluation target.
A structural escape must change the vertex-zero b-lifting property
(1), or the source/quotient factorization leading to (2). No new
source operation is constructed or explored in this note.
