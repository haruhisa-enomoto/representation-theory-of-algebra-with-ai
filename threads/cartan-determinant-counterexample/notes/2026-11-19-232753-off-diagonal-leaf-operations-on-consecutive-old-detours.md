# Off-diagonal old-leaf socles detect consecutive protected segments

Date: 2026-11-19T23:27:53+09:00
Agent: /root/transport (exterior readings and detection), /root (construction, cyclic comparison and passive simple Tor)
Status: proved/agent over ℚ, unaudited.

Work with the three-quotient model induced over the reverse quartics and all 1,200 paired diagonal socles. Write B for the ordinary algebra, R for the model before the present extension, and D for its quotient retaining the original degree-one lowers with square-zero products. Use the first spaces F and the protected segment spaces T from the [distinct-site construction](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-232307-five-old-sites-force-exponential-tor-after-diagonal-socle-extensions.md).

For each triple of distinct old sites x,y,z with x<z, take the physical words x→v→y→w→z, with v a satellite on the first arc and w a satellite on the second. Off-diagonal degree-eight outputs suffice to detect both protected segments whenever the cut at z is also a first. Attaching degree-nine copies of the same bimodules preserves the signed Euler matrix. The projection onto R induces isomorphisms on relative HC through degree ten. In particular the known 139 independent tenth classes persist.

## The two exterior cuts

At an old site write p_l:X→L_l for the quotient to the simple at leaf l and a_l:L_l→X[1] for its transverse arrow cocycle. Write q_l=a_l p_l. The restrictions of q₄ and q₅ form a basis of F*. For a,b,c∈{4,5} and the specified v,w, give one copy of

    W_ab = L_(a,x) ⊗ D_k L_(b,z)

the following degree-eight operation. On the four indicated lowers in the normalized open bar of D take, in site order, the initial cochain p_a, the identity at v, the first self-cochain q_c at y, the identity at w, and the terminal cochain a_b. Choose support on that physical list of lowers. The four suspended lowers contribute eight, the two first cochains contribute two. Total suspended input ten is the degree for output W_ab[8]. The open bar at the two specified primitives decomposes in D by physical lists. On the selected list its ordinary-cut model is an exterior tensor of ordinary bars. Thus the displayed tensor of cocycles defines a normalized bar cocycle supported on this list, and its pullback along R→D defines the new operation. All coefficients can be taken over ℚ. Give every new letter only its semisimple bimodule actions and make each reading vanish on a new input. The cocycle identity then gives the simultaneous strictly unital square-zero extension.

Apply the operation with first cuts F_x,F_y,F_z at the three indicated old sites. In splitting the x-cut, the inside cochain p_a has degree zero. Pair the remaining outside first cut with a_a. At z the operation consumes degree one via a_b. Pair the remaining outside scalar with p_b. Deconcatenation at the two sites is precisely cup composition, giving, up to the common bar sign, the tensor reading

    F_x(q_a) · δ_v · F_y(q_c) · δ_w · F_z(q_b).

Here δ_v and δ_w select the given physical middle choices, whose scalar cuts were normalized on the identities. There are no other contributions to this tested row since its word and the degrees of the two inside endpoint cochains are fixed.

For fixed b the choices of a,v,c,w restrict to a spanning set of (T_xy⊗T_yz)*. Indeed each directional space lies in its first space tensored with its physical middle space. Take a basis from this spanning set, retaining its physical label a for each selected row. Do this for b=4 and b=5. Thus at most 2 dim(T_xy) dim(T_yz) active output copies per triple suffice on the chosen coefficients. Their tested rows give an injection on T_xy⊗T_yz⊗F_z. A coefficient-independent version retains all candidate rows. A following satellite choice at z, together with any further exterior data, stays as an independent tensor factor. In particular this also detects tensors in which the z-first is entangled with that following middle via another protected directional kernel.

The positive mark at z is necessary for this leaf construction. With a terminal scalar it has insufficient degree for a_b. More generally a scalar self-cut at the non-simple brick X cannot give a nonzero homological reading by splitting the identity through a simple. A nonzero composite X→S→X would be an invertible multiple of the identity and would split X off S. The five-site walks have a first at each interior z, even when their final endpoint is scalar.

## What detection implies for old Tor

Let R' be the extension and let D' be the extension of D by the same socle readings. There is a map R'→D' over R→D. In the open bar of D' factor out words with at least two added letters. Their span is a subcomplex since a new letter is annihilated by the old augmentation ideal. The kernel of projection of this quotient onto the old open bar of D has exactly one new letter and only ordinary cut differentials. Use the inflated coefficient modules D_kX and X at the ends, as for the original walks.

The connecting homomorphism into this kernel is the sum of single contractions into the new socles. Fix one eligible pair of consecutive segments in the old open word and project to the summand with its new letter at that position. The number of surviving physical lowers before the new letter distinguishes different occurrences even on a repeated walk. The output copy distinguishes the triple and the chosen row. Pair its two changed cuts as above, retaining all other cuts. This is a reading on the homology of the one-letter kernel by the ordinary cut Künneth formula. The tested connecting map is injective on the protected tensor space at the chosen window, tensored with its remaining marked data. Naturality along R'→D' therefore prevents any nonzero class in the specified old protected family from lifting to R'. The statement concerns the image of Tor(R')→Tor(R); new Tor classes may involve the added letters.

Every simple directed cycle of distinct old sites and length at least three has an eligible window. The two-step shift permutes the vertices and fixes none. If every endpoint were smaller than its initial vertex, summing over the permutation would give a strict inequality between identical sums. Thus some triple has x<z. With cyclic rooting chosen there, its first two segments have an interior z. With any prescribed root and a scalar final end, two full periods suffice to guarantee such an interior occurrence. Only increasing old endpoint pairs occur among the new bimodules.

## Euler matrix and relative cyclic homology

For each active W_ab[8] add one square-zero W_ab[9], with zero producing operations. Their underlying ordinary bimodules have identical signed Euler entries with opposite signs. The old operations and graded spaces are preserved under the projection, so the signed Euler matrix agrees entry by entry.

Let K be the kernel on relative cyclic bar complexes of the projection R'→R. A word containing a degree-eight letter from x to z must return across the distinct old sites. The least possible return is one suspended degree-two lower z→x, giving cyclic degree ten. A degree-nine letter first allows a return in degree eleven. Two new letters also start above degree ten. The only potential term at ten has W_ab[8], the direct old lower X_z⊗D_kX_x, and scalar cuts. The scalar cut at x is dual to Hom(L_(a,x),X_x)=0. By the ordinary cut Künneth formula every such scalar chain admits an ordinary cut primitive. The primitive adds only one ordinary input to the two-letter word. No old two-extension can use it, and no new reading acts with a new input. Hence H_t(K)=0 for t≤10. The long exact sequence gives the claimed isomorphisms.

The [139-dimensional lower bound](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-232307-active-euler-companions-for-the-remaining-281-old-leaf-readings.md) for relative HC₁₀ of the completed 1,200-pair model therefore survives this extension, even though these off-diagonal readings remove the indicated old Tor family from the image of projection.

## Tor from the degree-nine copies

Fix x<z and leaf labels a,b for which there are h physical degree-nine copies of L_(a,x)⊗D L_(b,z). Write J for any one of them and V=X_z⊗DX_x for the old lower on z→x. Each J has zero producing operations. The algebra therefore projects onto B with just these h copies and V as positive letters, with all positive products zero. No operation can produce V. Every operation producing an eighth-degree copy has discarded output.

In the original algebra take the open two-sided bar at the simple endpoints D L_(a,x) and L_(a,x). Repeat J|V exactly n times, choosing its physical J independently in each position. Use the identity on the initial simple, the scalar cut dual to the quotient p_b at each z, and the first cut dual to a_a at each return to x, including the final endpoint. These are ordinary cut cycles. Each V has only one adjacent ordinary input; it cannot activate a two-extension. J admits only its semisimple actions, and no old higher operation can consume these separated lowers. The resulting words are cycles. In the projected algebra their cut homology is the tensor product of the stated nonzero factors on independent ordered words. Consequently

    dim Tor_(13n)(D L_(a,x), L_(a,x)) ≥ hⁿ.

Each period has suspended degrees ten for J, two for V and one for the ordinary first. In the coefficient-independent construction retaining all rows, x=0,z=4 and any fixed a,b give h=600. Indeed there are three choices of the intermediate old y, ten satellite choices on each of the two increasing arcs, and two choices of c. These are the newly introduced passive periods. The HC₁₀ obstruction also applies when there are no passive ninth copies and the eighth copies are used alone.
