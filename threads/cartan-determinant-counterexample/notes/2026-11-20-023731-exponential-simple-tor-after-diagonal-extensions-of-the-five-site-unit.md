# A period of suspended degree eleven survives all low diagonal outputs

Date: 2026-11-20T02:37:31+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

The open Tor assertion works over any field on a source over that field with the specified strict projection.

Let B be the two-color pentagon of [repaired layout 6](2026-11-20-015147-reciprocal-projectives-and-sixteen-opposite-radical-images.md). Its positive arrows i→i+1 have two colors, and two consecutive positive arrows of the same color multiply to zero. Use its degree-one determinant summands

    F = 4 R₁₀ + 4 R₄₀ + 4 L₁₀ + 6 L₁₂ + 108 L₁₃,
    R_xy=S_x⊗e_y B,       L_vw=Be_v⊗S_w.

Keep the ternary operation into F zero, as in the [fourth cyclic construction](2026-11-20-021648-removing-all-projective-coefficient-fourth-classes-on-the-repaired-five-site-unit.md). Thus killing the core coefficient K′[1] gives a strict projection onto the split square-zero extension A₀=B⊕F[1]. Allow any further extension with a strict projection onto the original source, whose kernel is supported on the five diagonal vertex pairs in homological degrees t>0 with

    t mod 11 outside {0,7,9}.

Use the original E-bimodule as a graded section so that operations on its elements agree modulo the kernel. No further constraint on the new operations or on operations using new outputs is required. In particular arbitrary diagonal attachments supported in degrees one through six satisfy the degree condition. They may use mixed representatives at every old root, with any multiplicity. The source A⁺ in the fourth cyclic construction is one such extension.

**Claim.** For every n≥1 we have dim Tor_(11n)(S₄,S₄)≥6144ⁿ. Over ℚ the reduced cyclic group in degree 11n−1 has dimension at least

    (1/n) Σ_(0≤k<n) (−1)^(k(n−1)) 6144^gcd(n,k).

In particular the tenth cyclic group has dimension at least 6144. Any attempt to reach finite simple Tor from this split arm tuning by diagonal outputs must use a homological degree congruent to 0, 7, or 9 modulo 11. The first positive possibility is degree seven.

## Representatives and closedness

Choose one physical copy of each arm in the indicated word, a pair of possibly different basis arrows p,p′ from 0 to 1, a basis arrow a from 0 to 1, and a color ε. Let b:2→3 and c:3→4 be the positive arrows of color ε. With the simple factors of the external arms suppressed, take the following seven consecutive letters:

| Letter | Vertex pair | Suspended degree | End time |
|---|---|---:|---:|
| R₄₀(e₀) | 4→0 | 2 | 2 |
| L₁₀(p) | 0→0 | 2 | 4 |
| a | 0→1 | 1 | 5 |
| R₁₀(p′) | 1→1 | 2 | 7 |
| L₁₂(e₁) | 1→2 | 2 | 9 |
| b | 2→3 | 1 | 10 |
| c | 3→4 | 1 | 11 |

Concatenate any choices in n laps. Between a last c and the following R₄₀ the product acts on a simple left factor, hence vanishes. Both ordinary faces adjoining a and the L₁₂–b face likewise vanish on simple factors. The b–c face is the forbidden equal-color product. The two remaining adjacent positive-arm products vanish in the original square-zero coefficient. No run contains three ordinary letters, so the original ternary into K′ cannot operate. The same assertions hold before cyclic rotation, after joining the ends, and at the end modules in the normalized simple bar.

An operation landing at a diagonal output must consume a consecutive interval with the same vertex at its two cuts. These vertices occur at the following suspended times modulo 11:

    vertex 4: {0},   vertex 0: {2,4},   vertex 1: {5,7},
    vertex 2: {9},   vertex 3: {10}.

The only possible differences are 0,2,9 modulo 11. An A∞ operation with output in homological degree t requires input suspended degree t+2, since the bar differential lowers degree by one and the output is suspended once. This rules out every new face under the stated residue hypothesis. The words are strict cycles, independently of the defining cochains. Cutting inside a basis dimer or inside a path in an arm is unavailable to an A∞ face; the argument uses the actual seven bar letters.

## Detecting the open and cyclic classes

Project to A₀. Its normalized simple bar splits according to the complete ordered list of physical arm letters, because no differential creates or removes one. In each list their factorizations as external B-bimodules separate the complex into the tensor product, over the field, of the two-sided ordinary B-bars between the adjacent end factors, including the initial and final simple endpoints. Indeed all faces in a seam are exactly the internal B faces and the two neighboring B-module actions. The open initial simple S₄ meets the left simple of the first R₄₀ in degree zero, with its canonical generator. In each lap the four remaining cuts contribute these independent classes:

* From R₄₀ to L₁₀ one gets e₀ B e₁, with basis p in the ordinary tensor of the two projective factors.
* From L₁₀ to R₁₀ one gets Tor₁^B(S₀,S₁), with basis the two primitive arrows a.
* From R₁₀ to L₁₂ one gets the other order of representatives of e₀ B e₁, with basis p′.
* From L₁₂ to the next R₄₀, or the final simple S₄, one uses the independent degree-two cycles [b|c] given by its two quadratic equal-color relations. They are never boundaries: the physical arrow word has length two, and no normalized preceding three-block bar term can have that expansion.

The projective representatives use e₀⊗p and p′⊗e₁, respectively. Multiplication identifies both ordinary tensors with e₀ B e₁. Thus for a fixed ordered list each assignment of the four binary choices per lap gives linearly independent tensor products in homology by Künneth. The distinct physical arm lists form direct summands. There are 4·4·4·6=384 lists per lap and 2⁴ possibilities for the cuts, yielding 6144ⁿ independent actual cycles in the larger algebra.

For the cyclic version, retain the cyclic type pattern R₄₀,L₁₀,R₁₀,L₁₂ repeated n times. Rooting at an R₄₀ recovers the same four bars per lap in a circle, and changing the root between occurrences of R₄₀ generates the cyclic group on n laps. One can fix the cut just before R₄₀, since its left simple end is annihilated by ordinary radical actions. Equivalently the last cut before this root is the simple-simple bar just described. The cyclic chains for the prescribed type pattern are the signed coinvariants of this rooted complex, allowing all rotations of its physical arm list. Exactness of finite coinvariants over ℚ identifies its homology with coinvariants of the rooted homology. On the indicated homology subspace all lap tensors have suspended degree eleven, so rotation by k laps acts by (−1)^(k(n−1)) times the permutation of factors. Its trace is (−1)^(k(n−1))6144^gcd(n,k). Averaging proves the displayed bound. The split projection detects the cyclic classes in the full extension, as it does the open classes. No exactness or detection assumption about the remaining fourth cyclic group is needed.

## The one-lap obstruction survives arbitrary degree-seven and degree-eight outputs

Suppose the extended algebra has the same homological degree-zero and degree-one spaces and operations modulo the additional diagonal terms as the preceding source. Allow new diagonal outputs of *all* degrees at least two, and let q₉ be the dimension of its entire new degree-nine layer. Assume the projection onto the given source is strict as above. Then

    dim HC̃₁₀ ≥ max(6144−q₉, 0).

This holds in particular for arbitrarily chosen simple-socle attachments and permits operations using new letters, subject to the projection and diagonal support. It puts a necessary lower bound of 6144 on the number of degree-nine dimensions for any smooth diagonal completion with unchanged degree one, irrespective of all higher degrees. The correction in this paragraph proves a cyclic assertion on one lap; the exponential Tor assertion above has the stated restricted residue scope.

Indeed take a single seven-letter cyclic lap. Its total suspended degree is eleven. For any face smaller than the whole lap, the only new possible contraction has input suspended degree nine and output W₇. The complementary interval has suspended degree two, has equal endpoints and is either the single L₁₀(p) at vertex zero or the single R₁₀(p′) at vertex one. This follows directly from the cut table, including both cyclic intervals crossing the chosen root. All original operations still vanish on the lap. A whole-lap contraction can only give a singleton in the degree-nine diagonal layer.

In the cyclic differential of each original cycle replace each term [z|L₁₀(p)] with z∈W₇ at zero by the boundary of [z|p|L₁₀(e₁)], up to its unit bar sign and a possible degree-nine singleton. The allowed ordinary product p L₁₀(e₁)=L₁₀(p) has no correction since the degree-one space is unchanged. The other two binary faces have unequal total endpoints, so they cannot be any diagonal output; they project to zero in the old source since z does. A face involving all three letters has output degree nine. Likewise [z|R₁₀(p′)] at one is removed using [z|R₁₀(e₀)|p′]; again its other two binary faces have unequal endpoints. Minimality suffices for the unary parts; alternatively in a graded minimal A∞ model they vanish identically. Thus adding signed correction chains to each one-lap representative leaves a differential consisting solely of a singleton in W₉. All these corrections have zero projection onto A₀. For the 6144-dimensional formal span of the original words the residual differential is one linear map into W₉. A basis of its kernel gives actual cycles whose projections remain independent in HC₁₀(A₀). Every output above degree nine is invisible on both the original chains and the corrections.

## The 108 terminal copies give 552,960 independent choices per lap

The same construction has a larger independent sector. In the previous seven-letter table replace L₁₀(p) by L_(1,w)(p), where w=0 or w=2, and use either primitive arrow a:w→1. Replace the fifth letter by L₁₃(e₁):1→3. For the final two letters take the positive arrow b:3→4 followed by the legal dimer cd:4→4 with c:4→0 positive of color different from b, and d:0→4 negative of either color. The cuts at suspended times 0,2,4,5,7,9,10 are now respectively 4,0,w,1,1,3,4. At each fixed vertex the possible residues across *all* these physical choices differ only by 0,±1,±2 modulo 11. Thus concatenating any choices gives strict cycles for all diagonal additions in positive degrees 1 through 6, and more generally when t+2 modulo 11 avoids that residue set.

The new simple cut from 3 to 4 has four independent degree-two ordinary Tor classes [b|cd]. Each underlying positive-positive-negative word bcd is a minimal cubic relation: bc is legal by the unlike colors, cd by its signs, and bcd has length three. On its physical normalized bar subcomplex the two two-block cuts [bc|d] and [b|cd] span a two-dimensional chain space with zero outgoing face, and the single preceding three-block term contributes their signed difference. Thus either two-block representative spans its one-dimensional homology. Counts for the two projective cuts and the other simple cut are 2,2,2 as above. There are 4 physical R₄₀, 4+6 physical initial L_(1,w), 4 physical R₁₀ and 108 physical terminal L₁₃. The complete number of independent choices is

    N = 4·10·4·108·2³·4 = 552,960.

Accordingly dim Tor_(11n)(S₄,S₄)≥Nⁿ and the parallel signed-necklace lower bound holds with N in place of 6144 in this range of degrees. The second, fourth and seventh letters in the new cycle may be diagonal, according to w. They are exactly the projective radical entries already used when w=0, the R₁₀(p′) entry, and the ordinary dimer cd. For a single cyclic lap the possible nine-unit interval still leaves only one of the specified radical arms, corrected as previously. A ten-unit interval leaves the diagonal dimer cd at 4. Its residue [z|cd] with z∈W₈ is corrected using [z|c|d]; the product cd is the given old dimer, the other binary endpoints are unequal, and the only possible surviving new term is a singleton in output degree nine. Thus this second sector also yields a system of corrected one-lap representatives with residual differential in W₉. Its physical typed arm lists have terminal L₁₃ where the first sector has L₁₂, so all 552,960+6144 classes are independent in A₀ even if the common W₉ correction mixes their images. In particular any further diagonal extension, with unchanged degrees zero and one, satisfies

    dim HC̃₁₀ ≥ max(559,104−dim W₉, 0).

The argument permits arbitrarily many added outputs in every higher degree. In the original degree-three/four surgery it gives exponential Tor and at least 559,104 independent tenth cyclic classes, irrespective of the fourth cyclic rank.
