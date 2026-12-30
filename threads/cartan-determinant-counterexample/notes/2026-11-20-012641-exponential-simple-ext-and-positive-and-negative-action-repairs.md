# Exponential simple Ext from both arrow directions

Date: 2026-11-20T01:26:41+09:00
Agent: /root/transport, with the positive action modification by /root
Status: proved/agent over ℚ, unaudited.

Use the monomial algebra B on five vertices numbered modulo five. At each vertex there are two arrows of each sign ±1 with colors 0,1. A same-sign pair is legal exactly when its colors differ, every +− pair is legal, and every −+ pair is forbidden. All paths of length three vanish in B. Let D=B⊕K[1] have its ordinary actions and any compatible ternary operation on old inputs. In its dual normalized cobar the primitive arrows and duals y_ab of legal pairs have degree one and d y_ab=ab. A dual coefficient top U has degree two, with dU purely ordinary. A radical image has action terms and a purely ordinary ternary correction in its differential. For any legal triple put h_ABC=y_AB C+A y_BC, a closed degree-two expression. The following three groups of eight tops are used for the negative-prefix argument.

| Tops | Physical generator labels | Existing actions | Common open class support |
|---|---|---|---|
| H from 2 to 0 | double/1, eight suffixes | Both positive arrows from 1 to 2 on the left | −+−−, alternating last two minuses |
| V₃ from 3 to 3 | u/2/first, eight suffixes | Both positive arrows from 2 to 3 on the left | −++−, alternating middle pluses |
| V₄ from 4 to 4 | u/3/first, eight suffixes | Both positive arrows from 3 to 4 on the left | −++−, alternating middle pluses |

Each indicated action has a private radical image, no outgoing radical action, and no competing contribution to its image. None of these three blocks acts on the right. The one-run relocations and the modifications of the double/3 images preserve them. The same left-positive block exists from 0 to 0 on the eight u/4/first tops after the six image splits.

To verify the common open supports, a third class surviving in the intersection of the two left positive annihilators must have its first arrow negative. If it began with a positive arrow, prefixing a positive arrow of the same color would add a forbidden bond and preserve the original class. A cubic has two forbidden bonds. For the displacement −2 its three arrows would all have to be positive; at displacement 0 no cubic exists. For a quartic the eligible masks are 011,110,111. Prefixing a legal bond kills 011 and 111, the cases where the final two bonds are legal; it preserves 110. With initial sign negative, displacement −2 requires three negative arrows and one positive. The only order with both final bonds legal is −+−− with the last two colors opposite. At displacement zero the possible order is −++− with the positive colors opposite. In both cases the mask is 011. This gives eight physical words per block. These elementary open matching tests are also the left versions of the [two-color annihilator calculation](2026-11-20-002908-two-color-annihilators-and-exponential-tor-at-four-old-vertices.md).

Write the representative of each eligible word as A h_BCD, with h_BCD=y_BC D+B y_CD. For a negative prefix η_c of color c, the four words whose first color is 1−c give an ordinary coboundary because η_c A is legal. Thus for each fixed c the map U↦[η_c dU] on each eight-dimensional top space has rank at most four. At least four independent top combinations admit a purely ordinary degree-three correction to η_c U making it closed. Corrections are taken in the full cobar, since on old cochains its differential is the ordinary one.

## The positive-tail family

At each original start x=1,3,4 there are eight far tops U:x→x+2 with both negative right actions into private images and no left action. These are double/2, double/4 and double/0 in the physical labelling. The four previously shared far images are at original start x=2 and are not used. All one-run rotations affect different tops. Adding independent projective arms preserves the private action equations.

For the two negative successors b the private image equations force [dU]b=0. The eight possible ordinary third classes common to both annihilators have signs ++−+ and first two colors opposite. Indeed the only cubics of the required displacement have three negative arrows and two forbidden bonds, hence are monochromatic and survive appending the same color. Appending a forbidden bond also preserves any quartic. Appending a legal bond kills a quartic precisely for the masks 110 and 111. A word admissible for both negative successors must end positive and have its first two bonds legal, leaving precisely the claimed order and colors. This gives the eight representatives h_RST A. For a fixed positive successor a_c the four with terminal color 1−c give boundaries d(h_RST y_(A a_c)), since A a_c is legal. Thus the map U↦[dU]a_c from the eight tops has rank at most four. Choose four independent combinations u in its kernel and a purely ordinary primitive q with d q=(du)a_c. The full cocycle u a_c−q has the indicated leading term. Both colors may be retained.

Use x=3 to go from 3 to 1, x=1 from 1 to 4, and x=4 from 4 to 2. At x=4 append a second positive 2→3 arrow of the same color as the preceding 1→2 arrow. Project the entire cobar to the path algebra on the selected tops and both positive colors of 0→1, 1→2, 2→3, 3→4, imposing zero on every consecutive ordinary pair except the equal-color paths 1→2→3. Give this algebra zero differential. No legal dimer survives, three consecutive old arrows vanish, every dimer symbol is erased, and every action involving a retained U has a negative arrow. These facts check the map on every differential, for arbitrary κ including its components on other summands. It sends every correcting q to zero. At each of the three segments the two colors distinguish two four-dimensional spaces. Concatenation embeds their tensor products in every period, as the top symbols separate ordinary strings across junctions and the sole double old bond is explicitly retained. This proves

    dim Tor^D_(10n)(S₃,S₃) ≥ 512ⁿ.

The equality of dimensions of ordinary simple Tor and Ext in a fixed degree uses vector-space duality (the vertex 3 is the same at both ends). The bounds transfer to the old simple in the ordinary scalar host by the old-endpoint identification of Claim 193.

## The independent negative-prefix family

Use an H with its negative 3→2 prefix, giving closed degree-three classes from 3 to 0. At V₃ prefix the indicated negative 4→3 arrow, then multiply on the left by the 0→4 negative arrow of the same color. This gives closed degree-four classes from 0 to 3. Project onto the path algebra retaining these H,V₃ symbols and both colors on the three negative edges, killing all ordinary pairs except the two equal-color 0→4→3 paths. Give the target zero differential and erase all other symbols. No legal ordinary dimer survives. No string of three old arrows survives. Each radical action involving a retained top uses a positive arrow. Thus this is a chain-algebra map for every compatible κ, including arbitrary classes on independent determinant arms. The ordinary corrections map to zero.

Each of the two colors gives four independent leading words on its open segment, and the two colors are distinguished by a physical arrow. Their products, and all iterated products of complete periods, are independent, since each top separates neighboring ordinary strings and the only retained adjacent ordinary pair is the designated forbidden bond. Consequently

    dim Tor^D_(7n)(S₃,S₃) ≥ 64ⁿ.

Alternatively use V₄ to go from 0 to 4 with one negative prefix, and V₃ to go from 4 to 3 with one negative prefix. Together with H from 3 to 0 the three factors have degree three and at least eight choices apiece. A projection killing *all* consecutive old steps now detects every concatenation, giving

    dim Tor^D_(9n)(S₃,S₃) ≥ 512ⁿ.

Both inequalities persist if every right-far block acquires additional positive actions, provided the three specified left blocks and their private images retain their hypotheses. For the original revised core one also has the positive-tail bound proved below of 512ⁿ in degree 10n.

## A simultaneous action modification

At the prescribed point, the eight tops U at (1,3) have different words dU=h_RST A, of signs ++−+, one for each eligible choice. If A is positive of color p, add a private right action U a_(1−p) using the positive arrow from 3 to 4. Put its fresh image S at (1,4), with

    dS=U a_(1−p)−h_RST y_(A a_(1−p)).

This is /root's modification. Similarly choose for each H at (2,0) its prescribed word dH=A h_BCD. Here A is negative of color p from 2, and its successor on the left is η_(1−p) from 3 to 2. Add a private left action into a fresh image T at (3,0), with

    dT=η_(1−p) H + y_(η_(1−p) A) h_BCD.

The degree-one sign in d(ηH) and the positive sign in d(yh) give cancellation. Impose zero radical actions on and beyond each new image. The added ordinary bimodule actions all end in its radical socle, hence extend the bimodule associatively with radical square zero. The other differentials are unchanged and their squares remain zero. Neither new image starts at 0 or ends at 1, and the old joint action kernels can only shrink. Both missing socle components are preserved. The added dimension matrix has eight at each of (1,4) and (3,0).

At the prescribed class, for every color c the four active tops give exactly the kernel of ordinary postmultiplication or premultiplication on the corresponding eight-top space. The other four give distinct nonzero open-word classes, since a new same-color bond is forbidden. With the indicated ordinary primitives, the eight corrected positive factors at (1,4) and the eight corrected negative factors at (3,0) are now literal boundaries, so all of the displayed periodic representatives using that factor are boundaries. For general compatible classes the ordinary maps at each color still have rank at most four and the specified four acting directions still lie in their kernels. Equality is a nonempty open condition, as witnessed by the prescribed classes. On its locus, any degree-three corrected factor with the same leading words differs from a linear combination of the indicated boundaries by a purely ordinary cocycle. This makes no assertion about survival of that ordinary cocycle.

Sharing one image between the two colors saves no effective rank in this particular projection. At an individual cut there are at least eight independent correctable leading vectors, the direct sum of four in each physical color. Project to the algebra retaining the corresponding tops and positive successor, or negative prefix. Each image generator can impose at most one linear relation in that entire degree-three space, even if both colors enter it. Thus removing all eight leading vectors by such actions requires at least eight independent relations at that cut. An already existing image can supply one if its old terms are killed in the same projection; this alone does not make the corresponding corrected class a literal boundary in the full algebra. The private construction above does.

## Graph for the exhibited one-sided classes

For the positive construction use one or two positive ordinary arrows after a right-far top, with a repeated color in the two-arrow case. An unmodified x→x+2 block gives edges x→x+3 and x→x+4. The guaranteed untouched starts are 1,3,4. Even if the modified double-run block at x=2 supplies both edges, removing the uniform contribution at x=1 leaves no directed cycle among these blocks. Indeed 2 has only endpoints 0,1, vertex 3 can reach 1,2, and 4 can reach 2,3.

For the negative construction prefix a left block by one or two equal-color negative arrows. The H block gives 3→0 and 4→0. The diagonal blocks at 0,3,4 give, respectively, 1,2→0; 4,0→3; and 0,1→4. Every directed cycle in this graph uses H. The new left action removes the common H contribution and the remaining diagonal graph is acyclic. These two graph statements concern the displayed uniform positive-tail and negative-prefix classes with up to two consecutive old arrows. They do not exclude other Tor classes or establish smoothness for the modified bimodule.

## Positive successors at three far sites

Let D=B⊕K[1] be the five-site two-stage model. The vertices are read modulo five. Its two ordinary arrows of either sign have colors 0 and 1. A pair of equal signs is legal exactly when the two colors differ, each +− pair is legal, and each −+ pair is forbidden. All length-three paths vanish in B. Use the dual normalized cobar convention in which an ordinary arrow and the dual y_ab of a legal dimer both have cohomological degree one, and d y_ab=ab. A physical coefficient top U has dual degree two. Its differential f_U is a closed, purely ordinary degree-three cochain.

The revised core retains the following direct action blocks at each x=1,3,4. There are eight physical tops U:x→x+2. They have no left actions, and their only right actions use the two negative arrows b₀,b₁ from x+2 to x+1. Each Ub_c has its own image, with no competing action into that image. The merged core gives these actions. In the neighboring far changes only the double-run block with starting vertex 2 is modified. The new far partners change other tops and images. The one-run opening choices move the individual one-run tops. In the physical generator table the double-run blocks used here are the eight labels at each of double/2, double/4 and double/0, whose respective starts are 1,3,4. Arbitrary additional *direct-summand* coefficient arms are permitted, with any compatible ternary class on the whole module.

For any such ternary class the simple Ext algebra at vertex 3 contains a free associative algebra on at least 512 degree-ten generators. In particular

    dim Tor^D_(10n)(S₃,S₃) = dim Ext_D^(10n)(S₃,S₃) ≥ 512ⁿ     (n≥1).

Here the same vertex is used for the right and left simple in Tor; finite-dimensional duality identifies the dimensions in each degree. In particular D is not smooth. By the old-endpoint comparison in the scalar realization, the same numerical inequality holds at this old simple of the corresponding ordinary algebra.

## Adjoining a positive arrow to a far top

The differential of each of the two private images has a term U b_c and an ordinary cochain. Its square requires [f_U]b_c=0 in ordinary open cohomology for c=0,1. Their common annihilator in open degree three at x→x+2 is spanned by the eight quartics of signs ++−+ whose first two positive colors differ. The colors of the negative arrow and of the final positive arrow are arbitrary. For completeness, a nonzero ordinary third class is cubic with both bonds forbidden, or quartic with legal mask 110, 011 or 111. At these endpoints the two monochrome negative cubics each survive appending one of b₀,b₁. A quartic survives appending a forbidden bond since the matching complex on the legal dimers is unchanged. Upon appending a legal bond the open matching complex kills the class for initial masks 110 and 111 and preserves it for 011. Thus for one negative color b the additional permissible quartics have signs +++−, positive colors alternating, and final negative color opposite b. No such word works for both colors. The open-word computation gives the full annihilator calculation.

For each retained ++−+ class there is a representative h_ABC D, where h_ABC=y_AB C+A y_BC and D is the final positive arrow. Take a positive arrow a_c from x+2 to x+3 of color c. When D has color 1−c, the pair D a_c is legal. Then h_ABC D a_c is the ordinary boundary of h_ABC y_(D a_c), up to sign. Of the eight available quartics at most four can therefore contribute to [f_U] a_c. The map

    span{the eight U at x} → H⁴(ordinary cobar)(x,x+3),    U ↦ [f_U] a_c

has kernel of dimension at least four. For a vector u in its kernel choose a purely ordinary degree-three cochain q_u with d q_u=(du)a_c. The element u a_c−q_u is a cocycle of the *full* cobar. The ordinary subalgebra has only the dimer differentials, so taking this ordinary primitive introduces no coefficient error. This constructs four linearly independent top combinations for each color at each of the three sites.

## A projection that detects all products

Take the path algebra on the 24 chosen tops and both positive colors of each of the four ordinary edges

    0→1,    1→2,    2→3,    3→4.

Give it zero differential and impose monomial relations killing every consecutive pair of ordinary arrows except the two equal-color paths 1→2→3. There are no nonzero three-consecutive-ordinary-arrow words. Keep the indicated symbols in the full dual cobar and send every other nonidentity generator, including every dimer, to zero. This is a dg algebra map. Every nonzero retained ordinary pair has equal colors and hence can never be d y_ab. All purely ordinary ternary images map to zero since they have three old letters and every dimer is erased. Finally every action term involving a retained U has an accompanying negative arrow, which maps to zero. This argument applies to the entire differential on every omitted symbol, including the degree-two components on direct determinant summands.

The corrected degree-three class u a_c−q_u maps to u a_c. At a fixed x one may use the two colors simultaneously: the two resulting sets of images end with different physical arrows, and each is independent. Denote the resulting space of at least eight cocycles by V_x. For x=4 instead take the same corrected cocycles and multiply each by the positive 2→3 arrow of its terminal color c. These degree-four cocycles form a space V′₄ of dimension at least eight in cohomology, since the two resulting 1→2→3 paths are precisely the allowed equal-color paths.

Now take the three successive factors

    V₃: 3→1,       V₁: 1→4,       V′₄: 4→3.

Their degrees are 3,3,4. Products of any number of these complete periods survive independently. In the target their images are linear combinations of normal words with three top symbols in each period, followed respectively by one, one and two positive arrows. No forbidden adjacent pair can appear at a junction, because the following block starts with a top. Reading the top symbols and the colors recovers the three tensor positions in every period. Concatenation therefore embeds the tensor powers of the three independent image spaces, proving the stated bound. The argument uses only the three far blocks, without a condition on the right B-module e₀K or on any particular choice of κ.
