# Unequal residue fields as leaves in the grading argument

Date: 2026-12-16T03:25:31+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

**Theorem.** Let K be separably closed, D a finite field extension of K, and F an additive functor from a finite K-linear coefficient category to finite-dimensional D-spaces. Here finite means Hom-finite, idempotent complete and with an additive generator. Assume finitely many orbits of maps U→F(X) at each fixed X and dim_D U. Work with the effective action after removing zero fibres. At each label whose residue field equals D assume its own action contains the scalar matrices over D. Then there are only finitely many indecomposable maps up to isomorphism.

The assumption on the action is automatic except for triples with a possible derivation. The purpose is to handle all the other field changes at once, without the quadratic flag and interval analysis of Qiyue Tang, [hexagon:2612.00327v2](https://hexagonmath.org/2612.00327v2). The preprint declares no human author. We use its elementary capacity and mixed rectangle arguments, lines 1154–1332 and 3019–3120. For the grading argument we specify the changes to [the local rows](2026-12-16-030717-local-rows-and-pair-bounds.md) and [the full subspace proof](2026-12-16-030842-discrete-subspace-problems-are-finite.md). Take the effective category as in those notes, so the functor can also start over an Artin local base with residue K. Its image on morphisms is K-linear.

## 1. Positions

All residue division rings are finite purely inseparable extension fields of K. Indeed their centers are such fields and hence separably closed, so any central division algebra over them is trivial. Put d=[D:K]. At a live label i let R be the effective own algebra, L its residue field, E=LD in an algebraic closure, l=[L:K], f=[E:K]. The unique simple L–D-bimodule is E since the multiplication map L⊗_K D→E has nilpotent kernel by taking common p-powers in positive characteristic.

If a radical layer has bimodule length m, test maps D^c into n copies of just this layer, using fixed D-linear lifts. Isomorphism implies equivalence on the layer under GL_n(L) and GL_c(D). The orbit count gives

    l n² + d c² − m f n c > 0.

The common K-scalars act trivially and the K-points of an affine space are dense. Take c=mfn/(2d) with denominators cleared. Thus m² f²/(ld)<4, so each nonzero layer is simple. For t such layers choose independently subspaces of dimension fn/(2d) in n copies of each. Lift their direct sum along the flag. Associated graded subspaces would have to be equivalent under the same GL_n(L). The big cells give t f²/(ld)<4. Consequently either L=D with one, two or three ordinary D-positions, or L≠D with a single position E. In the latter case R=L by faithfulness and

    p = char K ∈ {2,3},    L⊃D of degree p or L⊂D of index p.

Call these labels unequal. Their single position counts as one incidence, irrespective of its dimension over D. A label with L=D will be called equal.

Between equal labels the local proof applies over D. Only infinitude of the field was needed for its matrix, polygon and counting arguments. The scalar hypothesis makes all those spaces D-linear. Between an unequal and an equal label the operations are independent full D-linear maps to a terminal segment of the equal positions or from an initial segment. Indeed in the case L⊃D, both E and Hom_D(E,D) have dimension one over L. The relevant space is an L-subspace of a single Jordan block on account of the shift at the equal label. In the case L⊂D use D-scalars at the equal end for the same argument. The nonzero images between unequal positions need not be full. They require no classification. Each has joint kernel zero and images spanning the whole target over D, by the simple bimodule property at the two ends.

Consequently the relation of having a nonzero radical comparison on positions is still a strict partial order. For a specified path through equal positions one can compose partial injections as before. At an unequal position retained images span and joint kernels vanish. A mixed comparison can be taken independently on one position. Thus a path of comparisons still yields a nonzero comparison at its endpoints, and a cycle contradicts radical nilpotence by iteration. A path through an unequal position connecting two equal positions gives a prime unit, so it produces no new ties. All the paired chains and bounds are obtained just from the equal subproblem.

## 2. The grading and the separation

Apply Sections 1–3 of [the grading proof](2026-12-16-030842-discrete-subspace-problems-are-finite.md). Everything at an unequal label runs on a single incidence and therefore has no extra grading equation. Integer grades, finite restrictions and the lifting of short pairs operate as before. A nonzero mixed operation stays independent on restriction, and a comparison at an unequal pair retains its full original space whenever its incidence is present.

For the lifting of one object choose λ of prime order larger than both the order bound of that proof and the number of orbits of the shape. Choose the prime different from the characteristic. Such roots lie in K. The resulting twists act trivially on those orbits. Conjugation by the scaling normalizes the coefficient algebra. The spectral projection onto the eigenvalue one of L↦HLH₀⁻¹ is defined over K by primary decomposition, so the intersection of the permitted row algebra with that primary part gives the same permitted unit as in the earlier proof. More explicitly, apply this projection to the identity. After extension to an algebraic closure its formula is the sum of the products of the corresponding two spectral projectors. Its diagonal is the identity. Over K each irreducible polynomial has just one distinct root. Thus all primary summands of the heads and sources are actual subspaces over their individual fields indexed by these eigenvalues. Tensoring the multiplicity spaces with E over L preserves these primary summands. This yields the integer lift over the original fields. Use the sum of the K-dimensions of the vertex multiplicity spaces as an upper bound for the number of nonempty primary summands.

On an extremal lift, the count with dᵢ the number of incidences and tᵢ the number of incoming short pairs is unchanged. In particular an unequal label has dᵢ=1, tᵢ=0. We again obtain directed lower labels and the separation of the outgoing positions after deleting predecessors. Every effective lower corner is now a field. Every unequal label is a leaf.

## 3. Directedness and the dimension form

Form the same right peak algebra with dual fibres Hom_D(E,D) on unequal incidences. Transpose the rows using dual multiplicity spaces over the individual fields. The exact category of prinjective modules, its projectives, resolution, source and sink maps and almost split sequences work over K by de la Peña–Simson, Sections 2–3. The upper part is a product of copies of D.

The predecessor proof of Section 4 of [the grading proof](2026-12-16-030842-discrete-subspace-problems-are-finite.md) needs at most one **isomorphism type** in the sink source of each projective per component after removing strict predecessors and the vertex itself. Multiplicity is immaterial. For an equal label the proof is unchanged. Endomorphisms of the radical are detected at its one-dimensional upper positions. Independent mixed rectangles impose no equality between different positions. For an unequal label i, the radical of Pᵢ is detected at its unique upper space W=Hom_D(E,D). Thus its endomorphism algebra is a K-subalgebra of End_D(W) containing the left action of L. If L⊂D this algebra lies in D, hence is a field. If L⊃D the K-space W is one-dimensional over L. Hence it is a faithful simple module for the endomorphism algebra, which must be simple Artinian. In either case the radical is isotypic. Replacing its lower part by its projective cover preserves isotypy. Covers add, and each indecomposable summand stays indecomposable by detection and the superfluous kernel of its cover as in the earlier proof.

For clarity, if an isotype of the sink source sees one immediate successor in a given component, it sees every immediate successor there, since all such successors occur in the top of the lower cover or at a peak. Hence the unique possible arrow source from that component to an outside projective in the predecessor induction is unchanged. For a pure peak projective the sink source is zero.

Normalize the Euler form by d. Let f_i be the dimension over K of the field at a vertex divided by d, so it is 1 at all ordinary vertices including the upper ones, and p or 1/p at an unequal leaf. With x recording multiplicities over these fields the form q has diagonal coefficients f_i. Each distinct lower pair has coefficient the sum of its two action dimensions over K divided by d. Each incidence has negative coefficient minus the dimension over D of its position. Other coefficients are zero. This follows either from the length-one resolution or from the dimension count for the action. Every polar pairing β(e_i,e_j) is an integral multiple of both f_i and f_j by the two field actions. The form is strictly positive on the nonnegative real cone outside zero, by the same orbit count and rational kernel argument as before. Its negative off-diagonal terms are precisely the incidences. A positive off-diagonal term requires a common upper vertex.

The construction of the predecessor-closed union is unchanged. Its indecomposables are directing, so each has division endomorphisms and zero self-extension. On the union we therefore have

    q(x) = r = dim_K End(X)/d,       f_i x_i / r ∈ ℤ for all i.

Indeed each nonzero vertex multiplicity space carries a unital action of this division ring or its opposite by projection onto the head matrices. This bounds q(x) linearly in the norm of x, whereas strict positivity on the cone gives a quadratic lower bound. Hence only finitely many shapes occur. Discreteness now finishes the predecessor argument and gives the displayed formula on the whole category. This uses no closed-field assertion about the values of roots.

## 4. Measure multiplicities over the endomorphism field

**Shorter argument, 2026-12-16T04:16:56+09:00 by Codex.** The following change of coordinates works for the full sincere vector and also for each indecomposable extended by zero from a side of a cut. Write β for the polar form. If r<1 keep x. If r>1 use instead

    y_i=f_i x_i/r,        q′(y)=q((y_i/f_i)_i)=1/r.

The new coordinates are the dimensions of the head spaces over the endomorphism field, by Section 3. The diagonal coefficients are 1/f_i, and β′(e_i,e_j)=β(e_i,e_j)/(f_i f_j) is still divisible by both new diagonal coefficients. Thus in either case we have an integral vector of value at most 1/2, since r is a power of p. The corresponding real vector in the original coordinates is x or x/r. Ordinary vertices are unchanged as coordinate units.

If r=1, use the same change of units only at leaves of weight 1/p. Their coordinates are divisible by p by Section 3. The modified lattice now has an integral form, with diagonal entries 1 at ordinary vertices and p at all unequal leaves. Pairings with a leaf are divisible by p. The vector still has value one.

In all cases the support is unchanged. Each polar pairing with a unit is divisible by its diagonal coefficient and pairings with ordinary units are integral.

## 5. The two bounds on the support

Every paired operation still has the set H of ordinary vertices of Section 5 of [the grading proof](2026-12-16-030842-discrete-subspace-problems-are-finite.md), with indicator t of value one and β(t,e)=0 at each of its upper vertices. If r=1 the original argument excluding two orthogonal sets applies directly. Indeed all form values are integral, and if a pairing with a unit is positive it is at least that unit's diagonal coefficient. These are the only facts needed in the minimal-root subtraction there.

When r≠1 the vector z of value at most 1/2 cannot contain even one such H. Otherwise choose a minimal y between t and z of value at most 1/2 and set a=y−t≠0. Again β(y,e)≤0 on the support of a by minimality and divisibility, so

    0 ≥ β(y,a) = q(y)+q(a)−1.

This gives q(a)<1. Hence β(a,t)=q(y)−q(a)−1 is an integer strictly between −2 and 0, so equals −1 and q(a)=q(y). As before take G=t plus or minus an upper unit if one of those units pairs nontrivially with a, choosing the sign that decreases the pairing. Otherwise some lower endpoint has pairing at most −1, and we take twice its unit plus two of the upper units. Thus q(G)≤2 and β(a,G)≤−2. We obtain q(2a+G)≤0, impossible.

The paired operations therefore lie in a ball of radius six, and outside it all incidences are bridges. At a lower vertex c in the middle of a long segment of bridges the two sides are orthogonal after c is removed. The vertex c is ordinary since the unequal vertices are leaves. Take on each side a summand reaching the far end as in Section 6 of the grading proof, extending it by zero. Use only ordinary far endpoints. The argument there still applies since the sides share just the ordinary multiplicity at c. Section 4 above supplies on each side a nonnegative vector containing c and the far endpoint.

On a side with value at most 1/2, scaling to make the c-coordinate two gives a vector of value at most two. On any side with value one in the modified lattice the old path argument works as follows. Write v for the vector. If v_c≥2, rescale directly. If v_c=1 and β(v,e_c)≤0 use v+e_c. Otherwise the pairing equals one by integrality and positivity on subtraction. If another vertex h of the support pairs positively with c, choose a minimal root y≤v containing both. Positive pairings on its support are possible only at c,h, and then the respective coefficient is one and the pairing equals the diagonal weight. This follows by subtracting one unit as before. If y_c≥2 or β(y,e_c)≤0 we are done as before. In the remaining case β(y,e_c)=1 and β(y,y)=2 forces the pairing at h to be positive, hence equal to its weight. Now

    q(y+e_c−e_h) = 3−β(e_c,e_h) ≤ 2.

If there is no such positive neighbor, the pairing β(v,e_c)=1 means there is just one neighbor on the support, with pairing −1 and coefficient one. It is ordinary since a pairing at a modified leaf is divisible by p. Continue on the root v−e_c at that neighbor. The recursion either gives a path of ordinary vertices with adjacent pairing −1 and other distinct pairings zero, or returns a vector of value at most two and with initial coefficient two. In the latter case restore the deleted vertex with coefficient two, preserving the value. The recursion ends at a single vertex if there is no earlier return.

Two vectors of the latter kind, one on either side with c-coordinate two, would combine to give a nonzero nonnegative vector of value at most zero. This computation is in the original real cone, so rescaling and the modified lattice cause no problem. At least one side therefore gives the long form path. It uses only ordinary positions. Its projection provides the same forbidden alternating polygon on the equal subproblem. The diameter is bounded. Valencies and hence sizes are bounded as well. There are only finitely many forms with these sizes and the given coefficient dimensions. The inequality q(x)≤f_i x_i at any occupied vertex now bounds all dimensions uniformly. This proves the theorem.

## Canonical implications

All unequal-field positions can be retained in one grading proof. This removes the need to treat their quadratic and cubic flag configurations separately when the equal own actions are scalar-linear. The derivation on an equal triple is the remaining case for this method.
