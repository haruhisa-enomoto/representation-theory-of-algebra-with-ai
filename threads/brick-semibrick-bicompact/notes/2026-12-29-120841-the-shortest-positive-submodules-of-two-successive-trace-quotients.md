# Negative labels from the shortest positive submodules of two successive trace quotients

Date: 2026-12-29T12:08:41+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the algebraically closed [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md) B⊂F,
the strict torsion pair (t,f) with separator θ, and the torsion class 𝒦
of the minimum model. All modules below are finite left B-modules unless
indicated. Write p(X)=|θ[X]| and |X| for ordinary dimension. Positive
labels are nonzero t-modules with every proper submodule in f.
Negative labels are nonzero f-modules with every proper quotient in t.
We use [joint evaluation](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md),
the [mixed products of a pair of bricks](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md),
the [bounded positive submodule calculation](2026-12-20-054625-bounded-positive-submodules-after-removing-a-negative-label.md) and
the [uniform generator](2026-12-20-055810-uniform-generation-of-the-quotient-by-a-label-trace.md).

## The first quotient

Fix a sufficiently long negative label U. For positive labels V of arbitrarily large size write
H_V=Hom(U,V), W_V=V/(U⊗H_V). Call T visible when T is a positive label
embedding in W_V for arbitrarily large V. For each visible T fix the unique
nonsplit extension 0→U→E_T→T→0 up to isomorphism. The bounded positive submodule calculation
gives ext(T,U)=1, E_T∈f, hom(U,E_T)=1, E_T a brick.

The set of visible labels is nonempty and finite. For any T of minimum
ordinary dimension in this set, every nonzero map T→W_V for sufficiently
large V is injective, and E_T is a negative label. More generally the same
conclusion holds whenever every nonzero proper quotient of T contains no
visible positive sublabel.

Indeed the image of a nonzero noninjective map T→W_V belongs to t, hence
contains a positive label P of strictly smaller ordinary size. Such P are in
a fixed finite list by bounded size. For sufficiently large V every such P
must be visible, a contradiction. Suppose E_T has a nonzero proper f quotient.
Pass to a negative label quotient Y. The induced U→Y is nonzero since
Hom(T,Y)=0, hence injective. Realize Y as a submodule of an arbitrarily
long positive V. The composite E_T→Y→V→W_V factors through T and is nonzero.
Otherwise E_T→V would land in U⊗H_V and projection onto a suitable summand
would split U→E_T. This nonzero T→W_V has nonzero kernel, since the kernel
of E_T→Y is disjoint from the distinguished U. The contradiction proves the
assertion. The same statement applies termwise when V runs through any fixed
unbounded list of positives, using the corresponding visibility notion.

Furthermore the maps T→W_V are jointly injective. Here one may apply the
proof of 2026-12-20-050045 to the monicity just proved. Indeed choose one
fixed late stage A with simples in K. For U sufficiently long it acts on U
and all visible T since p(T)<p(U). The maps U→V are A-linear if V is large
enough, by the fixed-stage test. Hence W_V is an A-module, and all maps
T→W_V are A-linear by the torsion source test. All sums and kernels in the
first-dependence argument (including the specialized relation kernel) are
then A-modules or quotients of T in t and hence members of K. The
two-copy tests use T∈K and the proper quotients of T. For the
minimal-relation argument the class of modules admitting only injective
nonzero maps out of T is closed under submodules and extensions.
Thus the required equal-class and infinitesimal tests hold.

For large V, pullback to E_T and restriction along U give canonical
identifications (fixing the extension class η)
Hom(T,W_V) ≅ {a∈Hom(U,V) : a_*η=0} ≅ Hom(E_T,V).
For this, E_T→V→W_V induces T→W_V, with no ambiguity since Hom(T,V)=0.
Conversely the connecting image of any T→W_V is a⊗η and hence a_*η=0
after evaluating into V. Injectivity follows from Hom(T,V)=0 and
hom(T,U)=0. Consequently the full shared trace in V obtained from
T→W_V has dimension |U|hom(U,V)+|T|hom(E_T,V).
For the extension problem one still needs some T producing a negative
label and satisfying a_*η=0 for every a:U→F. Here we obtain extension
on a subspace of dimension at least c|V| on the positive tail, by
Claim 96 applied to the fixed negative label E_T.

### The first dependence

Minimize among stage-module
targets for which all nonzero maps out of T are monic. If K⊂T^m
is the kernel for a minimal relation, then K∈f. Indeed any nonzero
torsion radical tK has independent coordinate maps to T after a scalar
change of multiplicity basis killing dependencies. Joint ordinary
epicity on the long positive T makes its image T^r, r>0, in that
basis, impossible by independence of the original maps. The claim
uses U long enough that all the visible T are long enough for that
joint epimorphism, by p(T)<p(U). Since f belongs to the test class,
one may minimize the kernel among stage targets as in 050045, with
a proper f quotient of K automatically a stage quotient. This yields
a negative label K in 𝒦 and the required
infinitesimal trace test as there.

## The second quotient

Take T of shortest visible size as above and write Y=E_T. Let i:U→Y,
π:Y→T be its arrows. For long V put Z=tr_U(V)+tr_Y(V), the sum of the images
of all maps from U and Y into V, and put W'=V/Z. Then

  Z≅U^a⊕Y^b,  b=hom(Y,V),   a=hom(U,V)−b.

Indeed the restrictions of the b independent Y maps give independent U maps.
Complete them to a basis of Hom(U,V). Their joint injections on U,
and in the quotient the joint injection T^b→W_V, give the decomposition.

Fix a sufficiently long positive label P with an ordinary injection P→W'
for arbitrarily long V. Write
A=Ext¹(P,U),  B'=Ext¹(P,Y),  g=i_*:A→B'.
Then

  dim B'≤1,   hom(Y,P)≤1.

If B'=0 then hom(Y,P)=0. In addition

  dim A≤1,    hom(U,P)≤1

unless dim B'=1 and g=0. In that exception
A=η Hom(P,T) with η represented by U→Y→T, and the map Hom(P,T)→A is
an isomorphism.

To prove this, observe that no nonzero b:U→P or b:Y→P can kill both A
and B' by pullback. Indeed its composite into W' would lift to V as seen
on the summands of Z, contrary to the definition of Z. Suppose now
c:Y→P pulls all B' back to zero. Then ci kills B' as well and kills A, since
pushing out any ξ∈A along ci is pushing out gξ along c, zero by the
mixed-products equivalence. Thus ci=0 and c factors through π. But π
kills all Ext¹(T,U) by pullback since that space is generated by η.
Hence c kills A as well, forcing c=0. Consequently the radical of
Hom(Y,P) against B' is zero. The two-radicals theorem of 050812 gives
the bounds, since all Y→P of nonzero value have the same orientation.

If B'=0 or g surjects, every U→P killing A also kills B', giving the
other bounds by the same argument. In the exceptional case the connecting
calculation follows since Hom(P,Y)=0. Furthermore if in that case the
radical of Hom(U,P) against A is nonzero, the boundary map followed by projection to B'^b is injective on
Hom(P,W') provided all nonzero maps P→W' are monomorphisms. Otherwise
a map in the kernel could be precomposed with a radical element to get
a nonzero map U→W' lifting into V.

If P is chosen of minimum size among positive sublabels of W' on an
unbounded sequence, all nonzero maps P→W' on its tail are indeed monic.
When p(P)<p(Y), every nonsplit extension 0→Y→X→P→0 has X a negative
label. The sign test puts X in f. If its proper f quotient is nonzero one
can choose a negative quotient J, which contains Y, and then embed J
in each long V. The induced P→W' cannot vanish since otherwise X→Z
would restrict to a nonzero map on Y. Then Hom(Y,U)=0 and End(Y)=k would
split the extension. A nonzero kernel is forced as before. This excludes
the proper quotient. The same argument for 0→U→X→P→0 works when
p(P)<p(U) and gξ≠0, since maps X→Z restricting nontrivially to U would
force ξ=0 or gξ=0 by hom(U,Y)=1.

The first-layer visibility proof only needs V positive. All second-layer
statements also hold on any unbounded prescribed subsequence where the
minima are taken accordingly. We now check that this minimum exists and that the minimizing labels
are long when U is long.

If W'=0 this would make the long brick V a sum of U,Y. Otherwise W'
is a quotient of W_V and so is generated by the fixed t module of Claim
118. A nonzero image of that generator contains a positive label of
size at most that of the generator, so a repeated type exists by bounded
finiteness. The proof that the Hom(Y,P)-radical vanishes and therefore
ext(P,Y)≤1 uses only Y,P∈𝒦, Hom(P,Y)=0 and the first half of the
two-radicals result, which needs no kernel equal-class test or long
hypothesis. Thus these assertions hold even for short positive P.
For a fixed positive P one has ext(P,Y)≥c_P |Y| along all long negative Y
by Claim 96. Since |Y|≥|U|, all P under consideration therefore become
long uniformly as U does. This also rules out short noninjective maps from
any fixed positive label to W' by taking an actual positive sublabel of the
image.
