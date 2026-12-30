# A negative amplitude-four minimal A-infinity algebra

Date: 2026-11-19T13:12:40+09:00
Agent: /root/dg (first two models and dimension obstruction), /root (rotation construction and first auxiliary polynomial), /root/transport (explicit rotation cycle functional).
Status: proved/agent, not independently audited or owner-checked.
 Work over Q.
Write paths in traversal order. Two vertices; a,c:1->2, b,d:2->1
have internal homological degree 1; u:1->2,v:2->1 have degree 2.
Begin with the monomial algebra with basis all subwords of

    abcd, abu, vab, uv, da, du, av, cv

including the two idempotents, and quotient further by uv=abcd and
av=cv. All generating differences are annihilated on both sides by
the positive radical: the four words so identified are terminal on
both sides in the language. This gives an honest associative algebra.
In the strictly unital minimal model take only two reduced m3 values,
m3(c,b,a)=abu and m3(b,a,d)=vab. All other higher products vanish.
Here each listed ternary input has total degree three and its output
degree four. Identity n=3 is associativity, n>=4 on positive inputs
has output degree >=5 and is automatic. Strict unital extension gives
the normalized identities with idempotents as well.

The positive pieces in degrees 1,2,3,4 are respectively

    (a,b,c,d);
    (ab,bc,cd,da,u,v);
    (abc,bcd,bu,va,du,av=cv);
    (Z=uv=abcd, V=abu, W=vab).

The exact Euler matrix is [[3,-1],[-1,0]], determinant -1.
The two low commutator isomorphisms in [the low Hochschild tests](2026-11-19-130653-low-hochschild-groups-of-connective-sources.md) both hold:
each opposite H1 pair contributes to exactly one of ab,bc,cd,da;
the four mixed pairs give the commutators of (u,b),(u,d),(a,v),(c,v)
which span independently bu,du,(av,va),cv=av. Also H1^4 contains Z.

Take the reduced bar dual over E, writing dual paths in the same order
(up to the standard opposite convention), with positive cohomological
degree equal to one plus internal degree. Its linear cycle generators
are exactly the duals of a,b,c,d,u,v. In fact all other basis vectors
are independent binary outputs, so their duals have linearly
independent quadratic differentials. Project onto the algebra on
these six closed generators by setting the other generators to zero
and imposing all projected differentials. The relations are

    ab, bc, cd, da;    bu, va, du, av+cv;    uv, cba, bad.

In the av+cv term the two signs agree since a,c have the same degree;
only both coefficients being nonzero is needed. Other relations are
single monomials up to sign. The quotient is finite dimensional.
A b can only be followed by a and then ab,bad,bav vanish (the last
because bc=0 and av+cv=0). Thus in a nonzero word b can occur only
in the last two positions. For a b-free word the only followers of
u,d are d,c respectively. The third continuation dcv vanishes since
da=0. The only followers of v are c,u; if followed by c then vcv=0
by va=0 and cd=0 excludes the other b-free continuation. Consecutive
a,d,c or a,v segments therefore cannot iterate without a b. Formally
in a b-free word a has no predecessor (da=va=0 and a would have to
follow d or v), so only the letters u,v,c,d can recur. Every appearance
of u or d then forces termination within at most three additional
letters (udcv=0); if both are absent, vcv=0 stops alternating c,v.
These bounds give uniform finite length. Consequently the elementary
projection onto *all* closed generators, not only individual degrees,
has finite-dimensional image.

The ternary terms cannot both be removed by a change of minimal model
with linear part the identity. For the input c,b,a the two adjacent
binary products vanish, and products of c with H3_22 or H3_11 with
a are zero. For b,a,d the adjacent products vanish, and b H3_11
and H3_22 d vanish. Thus on these triples the Hochschild coboundary
of every gauge cochain f2 is zero, by the four-term formula. The
outputs on both triples are invariant under f2. In the displayed basis
a compatible positive weight would give wt(u)=wt(c), wt(v)=wt(d),
and wt(u)+wt(v)=wt(a)+wt(b)+wt(c)+wt(d), an impossibility.
This last statement as written only excludes weights diagonal in the
displayed basis.

The strictly unital A-infinity algebra is proper. Its fifth Hochschild homology obstructs smoothness, as shown below.

## Coupling and its higher obstruction

The first candidate also has a nonnegative grading with d,v of weight
one and a,b,c,u of weight zero. Its weightwise Euler matrix is [[2+t,-1],[-1,1-t]], of determinant
1-t-t^2. Smoothness would force this determinant to be a polynomial
unit. Indeed the minimal resolution of the augmentation over the
A-infinity algebra is obtained from its twisted bar resolution by
contracting the linear bar differential weight by weight. Its free
generators are the relative bar homology. Smoothness makes the
augmentation perfect, so these are finite in total. Filtering the
result by generator homological degree gives a finite polynomial Euler
inverse, as all weights are nonnegative. The separate explicit HH_5
cycle below also detects singularity.
Replace the terminal basis word av=cv by K=ub=ud=av=cv. All four
words are terminal (add ub,ud to the monomial language first).
The remaining basis and m3 data are unchanged. The same two low
commutator tests still pass: the images on vertex 2 are bu, du, va
for three mixed pairs, and the fourth contributes K at vertex 1.
The same cubic values survive gauge, since c H3_22=H3_11 a=0 and
b H3_11=H3_22 d=0. The K relations now force d=b and c=a by weights,
and the two ternary values force u=c and v=d. The uv identity forces
a+b=0. The resulting weights are inner vertex weights. In fact
a torus preserving the binary product preserves the kernel on the
12,21 pair into H2_11, namely span(a tensor d,c tensor b). It must
fix each of the only two rank-one lines in that pencil, so all four
arrow lines are weight lines. This also applies after gauge since
the linear part preserves/is transported by the binary algebra and
the stated ternary values have zero possible gauge correction.
This rules out non-inner auxiliary integer gradings in all minimal models.

The closed-letter quotient now uses K's differential
A av+B cv+C ub+D ud with all four coefficients nonzero, in place
of av+cv. Multiplying by b gives bav=0, since bc=bu=0. Thus b can
occur only at the end or penultimate position (after ba all three
continuations vanish), so its generated ideal has square zero.
Modulo b the 11 corner is generated by loops P=ad,Q=av,S=cv,U=ud.
Here dK gives dcv=0 as da=du=0. Thus P and U annihilate all four on
the right; Q and S annihilate P,Q, and their products with S are
scalar multiples of their products with U by K. All triple products
are zero. Every full path has at most one letter at either end of
a word in that corner, so the algebra mod b is finite. The square-zero
ideal (b) is generated by b over this finite-dimensional quotient,
so the whole closed-letter quotient remains finite.

Nonetheless BOTH candidates are singular. In the higher obstruction
of [the low Hochschild tests](2026-11-19-130653-low-hochschild-groups-of-connective-sources.md), H2_12 and H2_21 are spanned by u,v, respectively, and
[ u,v ]=Z since vu=0. But [a,bcd]=Z since bcda=0. Thus cyclic
length-two projection detects the nonzero HH5 cycle u[v] minus
a suitably signed a[bcd]. This disproves smoothness. It explains
why coupling only products in degree three leaves the obstruction.

## Adding the four rotations

In the coupled two-vertex source retain the four length-three blocks
abc,bcd,cda,dab independently and all four rotations of abcd. In
degree four abcd=cdab=Z_1, bcda=dabc=Z_2, uv=Z_1, vu=0.
The remaining mixed products and m3 are as above. The resulting Euler matrix is [[3,-2],[-2,1]], again of determinant -1. Work over Q.

Consider in total Hochschild degree five the six chains

    a[bcd], b[cda], c[dab], d[abc], ab[cd], bc[da].

The binary boundary on each of the first four is, up to the uniform
totalization sign, Z_1+Z_2. On the last two it is zero. No other
face occurs on these chains. There is a subspace of cycles of
dimension five in their span. Project all degree-five chains to
cyclic length-two chains on just these cuts of abcd. Identify reverse
order by x[y]=-(-1)^(|x||y|)y[x], the relation erasing the outer
faces of an idempotent two-bar. The six chains are independent there.
They correspond to the six choices of two cut positions on the
four-place necklace; in particular ab[cd], cd[ab] are opposite
orientations of one choice, not two independent chains.

Inspect boundaries from degree six. The idempotent-leading two-bars
give zero under the projection. A positive-leading two-bar contributes
only by ordinary binary faces. Its three positive entries have
internal degrees 1,1,2, and the H2 entry must be diagonal to form
a cycle on two vertices. Every diagonal H2 entry and every off-diagonal
H3 entry has a unique representative as a word in the four degree-one
arrows. If a binary face hits a selected cut, the original cyclic
three-block word must therefore already expand to abcd. There are
exactly four such words up to cyclic order according to the position
of the double letter. Cyclic rotation does not change their projected
boundary except for the usual sign, by the graded Hochschild binary
formula, or the signed cyclic bar differential. No higher face can
contribute: a three-bar of degree six must have leading idempotent
and three H1 factors; the nonzero ternary merger would retain the
idempotent and is outside the projection. Higher lengths exceed the
degree. Thus the dimension of all projected boundaries is at most
four, and HH_5 is nonzero. The source is singular by the smooth proper
connective motive theorem.

In fact the bound is three. The cyclic four-block word a|b|c|d has
binary boundary a signed sum of exactly the four displayed three-block
types, all coefficients nonzero as they belong to distinct cuts.
Squaring the binary boundary gives zero by associativity, hence a
nontrivial linear dependence of their projected boundaries. This gives
at least two independent surviving HH5 classes here. More generally,
when all these shorter blocks remain unique in the sense above, the
six two-block cuts must have top commutator image of rank at least three
for smoothness to be possible.

## An explicit nonboundary

In the repaired model with
all four rotations, the cyclic products are (ab)(cd)=(cd)(ab)=Z. In the
normalized Hochschild complex the one-bar chain ab[cd] in total degree
2+2+1=5 is a cycle. To detect it, project to reduced cyclic words on the
suspended positive letters: omit chains with a leading unit or vertex, and
use the graded cyclic rotation relation on the other chains. This is the
usual cyclic projection, up to the canonical Koszul rephasing of the
one-bar representative. In suspended conventions b_2(sx,sy)=(-1)^|x|s(xy).
The two outer faces of a chain beginning at a unit cancel in the cyclic
projection. A higher face containing a unit vanishes, and a higher face
entirely away from it retains the unit.

Use brackets below for suspended cyclic words; a comma separates letters.
Define F on words of suspended total degree 6 to have value 1 on
[ab,cd], [b,cda], [c,dab], extend by the Koszul sign of rotation, and give
it value zero elsewhere. All three words have nonrepeating cyclic orbits.
A positive three-letter word whose differential meets this support must
come from cutting a letter in one of the three displayed words. Each such
cut is binary, since any four-letter input would have suspended total degree
at least 8. Taken up to rotation the resulting words and their full faces are

    [a,b,cd] -> -[ab,cd] -[a,bcd] +[b,cda],
    [ab,c,d] -> [abc,d] +[ab,cd] -[c,dab],
    [b,c,da] -> -[bc,da] -[b,cda] +[c,dab].

In particular F kills all boundaries and detects ab[cd]. The smooth proper
connective motive condition excludes the repaired source.

Uniformly, preserve the entire lower multiplication on subwords of abcd,
and the indecomposable letters u and v, while allowing arbitrary top
rotation products. The six cyclic words obtained by cutting abcd twice,
together with [u,v], span a seven-dimensional subspace of the degree-6
suspended cyclic chains. Projection of all incoming boundaries into it has
rank three. In addition to the three rows displayed above, the fourth
generating row is

    [a,bc,d] -> -[abc,d]+[a,bcd]+[bc,da].

They have exactly one dependency. No other binary cut into those target
letters exists. Outgoing differential goes to H4_diag, so if dim H4_diag
is less than four, a positive reduced cyclic homology class survives, of
dimension at least 4 - dim H4_diag. This argument only requires preserving
the specified lower paths, decompositions, and primitiveness. For the
present example the concrete one-bar Hochschild witness suffices.
