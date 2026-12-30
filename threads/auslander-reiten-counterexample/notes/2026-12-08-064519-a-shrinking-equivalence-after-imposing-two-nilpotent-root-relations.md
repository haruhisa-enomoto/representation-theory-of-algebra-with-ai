# Nilpotent root pins and the image of insertion

Date: 2026-12-08T06:45:19+09:00
Agent: OpenAI Codex, finite-window discovery assignment, with the nilpotent relations proposed by the lead.
Status: proved/agent for the results and conditional implications stated below, without independent or owner review.

The successor on this chart is fully faithful, and its image is specified by two additional inversions between compact modules. At the proper marks the two new relations contribute two degree-two extensions, including between different marks.

Use the finite smooth dg chart of [the doubled odd cycle](2026-12-08-054344-inserting-two-positions-on-orthogonal-marked-odd-cycles.md). Objects have a time operator T, a doubling operator D, and three summands P, C, C₁=TCT⁻¹ with V=C+C₁. Write P for its image U as well. We identify a root endomorphism with its extension by zero when multiplying paths. The endomorphism D fixes P on both sides. The map T identifies C with C₁, and its remaining matrix is an isomorphism P⊕C₁→P⊕C. The linear endomorphisms z=CzP and w=PwC give positive and negative retained returns A⁺=C₁R₋(R₊(Tz)P)P and A⁻=PR₋(PR₊(wT⁻¹))C₁. These are computed by the four state cells of the preceding note. Set

    l = z+A⁺−D⁻¹A⁺−T⁻¹A⁺,           m = w+A⁻−A⁻D−A⁻T.

Thus l maps P into V and m maps V into P. The defining full matrix relation is Z=1−(DT)⁻¹T²D=l+m+c, where c=PcP. Denote the normalized multiplicative operator by A=1−Z and its root Schur complement by b=1−c−ml. It follows that b is invertible. In particular PA⁻¹=b⁻¹(P+m) and A⁻¹Pb=P+l. The following identities between degree-zero operators always refer to ordinary modules of the chart. In the dg presentation every defining equation is encoded by its indicated degree −1 generator.

Use the four root endomorphisms

    h⁺ = PR₊(Tz)P,                 k⁺ = PR₋(R₊(Tz)P)P,
    h⁻ = PR₊(wT⁻¹)P,               k⁻ = PR₋(PR₊(wT⁻¹))P.

The finite substitution F adding positions u=e₋₂ and v=e₋₁ before P preserves each root endomorphism. Forward return leaves the root-root part unchanged and backward return on an induced boundary input is i(−)π. The same identities show that F preserves

    K₊ = 1−c+k⁺+mD⁻¹A⁺,            K₋ = 1−k⁻.

For the mixed term use D′⁻¹iC₁=iD⁻¹C₁ and m′=imπ. Fix an integer e≥1. Adjoin independent root generators η⁺,η⁻ in degree −1 with dη±=(h±)ᵉ, and invert K₊ and K₋ on the root. Write S for this dg chart. The application takes e equal to the field characteristic, with e≥2. The nilpotence argument below works for any such exponent; it uses no binomial identity. On the two new cells the lift of F has coefficient one on the old pin cells. The finite state transport formulas imply F(h±)−h± is an explicit sum of left and right multiples of the old defining equations. A telescoping difference of powers therefore lifts the new differentials with additional terms in old degree −1 cells. The inversions are preserved in cohomology and hence after derived localization. All standard marks with zero auxiliary data are S-objects.

## The two nonlinear root equations

For every ordinary object put r=PTP and s=PT⁻¹P, understood as endomorphisms of P. The colors imply PT²P=r² and PT⁻²P=s². Indeed TP⊂P⊕C and TC=C₁; in the reverse direction T⁻¹P⊂P⊕C₁ and T⁻¹C₁=C. The same color identities and the state equations give

    PT A⁺ = h⁺r−rk⁺,                 A⁻T⁻¹P = s h⁻−k⁻s.

For the first, write H=R₊(Tz)P and W=H+VT⁻¹WTV for the backward state. Here PW=PH=h⁺P and A⁺=C₁T⁻¹WTP. The identity TC₁T⁻¹=P+C−TPT⁻¹ gives the formula. For the second take H=PR₊(wT⁻¹), whence WP=HP=h⁻P, and apply the same identity on the right.

Two identities with D will also be useful:

    PTD⁻¹ = PT² + r[(1−r)P+m]D⁻¹,
    DT⁻¹P = T⁻²P + P s − D(P+l)s².

For the first, DT A=T²D implies PTD⁻¹=PT²+PTZ D⁻¹. Project the same covariance to its root column to obtain PTZP=r−r², while PTZV=rm. For the second, inversion of covariance gives PA⁻¹T⁻¹P=PT⁻²P, or s+mT⁻¹P=b s². Hence AT⁻¹P=T⁻¹P+APs−P b s². The equality DT⁻¹P=T⁻²DT A T⁻¹P, together with T⁻²DT=DA⁻¹ and A⁻¹Pb=P+l, yields the formula.

Define two further root operators

    B₊ = K₊ + h⁺r − r(k⁺+1),
    B₋ = K₋ − s h⁻ + (k⁻+A⁻D l−b)s.

The exact nonlinear equations are

    r B₊ = h⁺r,                        B₋ s = −s h⁻.

Indeed, apply the first D identity to A⁺. The equality PT²C₁=rPTC₁ and PD⁻¹C₁=0 give PTD⁻¹A⁺=r(PTA⁺+mD⁻¹A⁺). The projected covariance r²=r(1−c)−PT A⁺+PTD⁻¹A⁺ gives the positive equation. For the other, A⁻T⁻²P=(A⁻T⁻¹P)s by the colors, so the second D identity gives A⁻DT⁻¹P=(s h⁻−k⁻s)s−A⁻Dl s². Substitute in s+mT⁻¹P=b s², using wT⁻¹P=0 and A⁻P=0. This proves the stated equation with its sign.

Let S′ be the derived Cohn localization of S at B₊ and B₋. On any F-object, r=s=0 and the two new operators become K₊,K₋. Conversely, in every ordinary S′-module iteration of r=h⁺r B₊⁻¹ and s=−B₋⁻¹s h⁻ gives r=s=0 by nilpotence.

## Reconstructing all ordinary input data

Let X be an ordinary S′-module of any dimension. Since r=s=0, the maps v=T⁻¹|P and u=T⁻²|P are split embeddings into C₁ and C, with dual rows v*=PT and u*=PT². Their images and P are pairwise orthogonal summands. The complement X₀ is the kernel of v* and u*. On X₀, take the old colors C−uu* and C₁−vv*. The map T identifies X₀ with the complement of v and P, because Tu=v and Tv=P. On this target identify u with P, preserving all other old summands. This gives an invertible T₀ on X₀ of the original raw type and exactly recovers T through the insertion formula. On these raw data the map J=i(1−C₀)+T⁻²i C₀ of the preceding note identifies X₀ with the complement of u and e₋₄=T⁻⁴|P, using their respective dual rows u*, e₋₄*=PT⁴.

The two D identities now give Dv=u and v*D⁻¹=u*. One additional step in each direction gives

    Du=e₋₄−DA⁻¹P·m u,                  u*D⁻¹=e₋₄*+(u*l)P.

For the first, use DT⁻¹v=T⁻²DT A u and Au=u−P m u. For the second multiply TD⁻¹=D⁻¹T²+T Z D⁻¹ on the left by PT, using v*D⁻¹=u* and PT²P=0. The color decomposition with r=s=0 gives PT⁴P=PT⁻⁴P=0. In the forward direction TP lies in C, T²P in C₁, T³P in P⊕C, and the fourth image in C⊕C₁. Reverse the colors for the negative powers. Apply P on the left of the first formula and on the right of the second. Since PA⁻¹P=b⁻¹ is invertible, this yields m u=u*l=0, followed by Du=e₋₄ and u*D⁻¹=e₋₄*. Thus D takes X₀ isomorphically to J(X₀). The automorphism D₀=J⁻¹Di of X₀ fixes P on both sides, and recovers D by insertion.

The preceding state identities give v*A⁺=0 and A⁻v=0. The C₁ part of e₋₄ lies in v(P), since T⁻³P⊂P⊕C₁ and T⁻¹ sends this into v(P)⊕C. Dually e₋₄* kills the kernel of v* inside C₁: on that kernel the successive forward images lie in C, C₁, P⊕C, and C⊕C₁. Expanding u*l and m u now yields u*z=0 and w u=0, respectively. The terms involving T⁻¹ or T use u*T⁻¹=v*, Tu=v. Therefore z,w,c have the required old blocks.

The four state matrices also come from unique old states. For a forward input iHπ the old block gives exactly W=H+(VT)W(T⁻¹V); the other eight blocks are forced by the displayed triangular formulas of the preceding note. The negative states have input H′=J₊(H). Subtract H′+l′H′r′+I H Iᵖ as in that note. The remaining equation for the difference Wₜ has the form Wₜ=i(lHr)π+l′Wₜr′. It is supported in V′ on both sides. On V′, l′=V′T⁻¹ takes the old nonroot into itself, takes v to u and takes u into the old nonroot. Precomposition by r′=TV′ has the same property for the corresponding row functionals. Hence the equations force the blocks involving extras to vanish, and the old block is W−H with W=H+lWr. This establishes the backwards formula in both directions, allowing arbitrary homogeneous solutions on the old nonroot part. The transport of the full relation and of the root operators now proves that the recovered object is an ordinary S-module. Morphisms are recovered by these same canonical summands. Every ordinary S′-module is therefore in the essential image of F.

## The relative derived Hom on ordinary modules

Here are details verifying that restriction to F-objects is fully faithful on derived morphisms. For ordinary modules X,Y, the cochain computing maps for a finite quasifree derived presentation over the split vertices has vertex gauges in degree zero, variations of the degree-zero generators in degree one, and the Jacobians of its defining relations in degree two. Before adding the nilpotent pins the relative cochain for insertion reduces to two root variation rows and columns. We give the cancellations, since equivalence of the ordinary representation categories does not establish derived equivalence on its own.

Let a=T′_Y⁻¹ δT′, b_D=D′_Y⁻¹ δD′ be right logarithmic variations on the two inserted objects. Write V′=iV⊕uP⊕vP. In the variable a, only P⊕C₁′ may occur on either side. The original T-matrix on P⊕C₁ is the old block; the remaining block is the new v. The relative vertex gauges v↔iC₁ and v↔v eliminate those same three blocks of a. For example the v-row of T′_Y⁻¹gT′_X is zero since no relative gauge lands at P, and its v-column vanishes since T′v=P and gP=0. What remains in a is α=|P⟩⟨v| and β=|v⟩⟨P|, each an arbitrary map P_X→P_Y.

For a forward auxiliary state at fixed earlier variables, the relative W variations can be chosen to have zero old block, since that block of F(W) is W. The relative state equation has linear part 1−N, where N uses l′=V′T′ and r′=T′⁻¹V′. An extra vector goes u→v→0 and similarly for a row functional; consequently N²=0 on this complementary part. For a backward state at fixed input the pure old W variation and pure old relation embed as old blocks, by the backward formula. In the relative equation one uses V′T′⁻¹ and T′V′, projecting away the old block. After one application both sides are supported in V′, where the old nonroot stays old and the extra flag is v→u→old. Hence N³=0 on the relative blocks. For the forward equations the embedding of an old relation may itself have extra blocks; a relative variation with zero old block has zero old residual, so the same calculation gives the quotient. The four equations are eliminated in their defining order. In the resulting Jacobian calculations the state equalities may be differentiated on the remaining relative rows modulo old relations; equivalently choose old shifts of the residuals according to the finite transport formulas. The two new pin generators add matching degree-two root slots in input and output comparison with coefficient identity; triangular change of basis cancels them in the relative cone.

The defining full relation on V′×V′ is particularly simple since VZV=0 and every contribution from l,m,c has a root on at least one side. The pure b_D differential into its relative blocks (at least one index in u,v) is

    b_D ↦ −b_D + Π(T′_Y⁻¹ b_D T′_X A′_X).

Here Π selects the relative V′×V′ blocks. Indeed the unrestricted raw derivative is (T′_Y⁻¹ b_D T′_X)A′_X−A′_Y b_D. The linear operator after −b_D lowers the flag of any extra index v→u→old and never moves an old nonroot into an extra after projection. On the source, precomposition by T′_X A′_X preserves this row-functional flag: A′ kills neither extra but acts identically there; an old nonroot functional vanishes on T′A′ applied to u,v because these are taken to v,P. No extra index can survive two steps. Thus this square block is invertible for arbitrary X,Y, including infinite-dimensional modules. These are all new relative D slots.

There remain four full-relation rows with root on one side and u or v on the other. The new z=|u⟩⟨P| and w=|P⟩⟨u| map identically to the corresponding u rows. For z the first positive time step of T′z hits target P and source nonroot, since T′v=P and P T′P=0. Its part selected by the source root therefore vanishes. The complementary forward state equation has the solution W=T′z since one survivor factor kills it immediately; the old block and homogeneous parts are accounted for by the state cancellation above. The retained negative state is zero. Interchange the arguments for w. This leaves the two v rows.

Their matrix, up to choice of row signs, is

    α ↦ (k⁻_Y−1)α−α h⁻_X,
    β ↦ β K₊_X−h⁺_Y β.

To justify using these two rows on arbitrary modules, we specify the lift of F on the full degree −1 relation. This accounts for all old state residuals even when the old homogeneous state equation has solutions. Work first in the raw algebra, without imposing the relations, and let E=Z−(l+m+c), Q⁺=W⁺−H⁺−VT⁻¹W⁺ TV and Q⁻ the corresponding negative-clock backward state residual. Use the raw invertible A=(DT)⁻¹T²D, not an inverse modulo relations. The following exact expressions belong to the free bimodule spanned by E,Q⁺,Q⁻:

    rB₊−h⁺r = PT E (P−D⁻¹A⁺) + (1−r)P Q⁺ T P,
    B₋s+s h⁻ = (1−L P)E₀ − PT⁻¹Q⁻P(1−s) + L E J,
    E₀ = −(P+m)E A⁻¹T⁻¹P,
    L = A⁻D A⁻¹,                  J=Ps−T⁻¹P−(P+l)s².

Here equality means the raw identities after substituting the displayed residuals, and the right sides give specific lifts before substitution. For the positive formula the state equation with residual gives PTA⁺=h⁺r−rk⁺+PQ⁺TP. Also PTZP=r−r² and PTZV=rm+PTEV. Applying PTD⁻¹=PT²+PTZ D⁻¹ to A⁺ and then using PTZP=r−r² gives the stated formula. For the negative one, (P+m)(1−l−m−c)=bP gives E₀=s+mT⁻¹P−bs². Also (1−l−m−c)(P+l)=Pb. Therefore the raw covariance yields DT⁻¹P=T⁻²P+Ps−D(P+l)s²+D A⁻¹(E J−P E₀). Apply A⁻ on the left, use A⁻T⁻²P=(A⁻T⁻¹P)s and A⁻T⁻¹P=s h⁻−k⁻s+PT⁻¹Q⁻P, and substitute in E₀=s+mT⁻¹P−bs². This gives the formula including both signs.

Replace E,Q by the free degree −1 generators of their equations and denote the resulting two degree −1 paths by Ψ±. Their differentials are the two left sides. Along the raw F-substitution r and s are strictly zero independently of the old equations, so any initial chain lift F₀ sends Ψ± to cycles. Add to the image of the full relation generator the degree −1 matrix

    v H₊ P + P H₋ v*,              H₊=−F₀(Ψ₊),    H₋=F₀(Ψ₋).

All differential identities remain valid. The images of the other cells, including the pin cells, can be kept: the pins use only state and root return operators, so the corrections to their images can use state cells without any full-relation cell. On an inserted raw object the positive expression responds to this change by H₊, since PT′=v* and D′⁻¹A⁺ is supported in V′. The negative responds by −H₋. Indeed T′⁻¹P=v, A′⁻¹v=v strictly by the raw covariance defect formula, and J=−v. The coefficient is −[(1−L P)(P+m)+L] on H₋, whose value on the P summand is −1 since mP=0. Both cross coefficients are zero. Thus the chosen chain substitution satisfies F(Ψ±)=0 strictly, as identities of degree −1 paths.

These paths consequently give well-defined linear functionals on the relative *relation* rows, vanishing on the image of every old relation generator. They extract the two remaining rows with coefficients ±1, by the same calculation on the two remaining formal full-relation entries. Differentiating their raw differentials on inserted modules gives precisely the displayed Sylvester maps, since δr=β, δs=−α, r=s=0 and B± restrict to K±. This derivation does not assume that old state variations can solve an inhomogeneous equation. Over S the first row is invertible because K₋ on Y is invertible and h⁻ on X is nilpotent; the second because K₊ on X is invertible and h⁺ on Y is nilpotent. Left and right multiplication commute and the inverse in each case is the finite geometric sum. This proves the relative cochain is acyclic on all ordinary pairs. Derived inversion at K± keeps exactly those modules on which they are invertible on cohomology and is fully faithful there, so the original finite-cell calculation applies to the localized modules.

For unbounded dg modules the same finite-cell comparison can be filtered by its three columns. Tensoring the quasifree diagonal resolution with a module is the standard two-term bimodule resolution by its vertices and its noncommutative differentials; separating degree-zero from degree −1 arrows produces the three columns used here. The differential preserving column is the one on the underlying complexes, the part advancing one column is the gauge action or the Fox derivative of a degree-zero defining word, and terms that use the action of degree −1 generators from a gauge advance two columns. The finite geometric pivoting on the degree-zero part of the hereditary localization can equivalently be done using ordinary invertible raw matrices. Over a field the first associated cohomology consists, for each internal degree, of products of ordinary degree-zero module pairs Hom(HʲX,Hʲ⁺ᵠY). Products over j are exact. Insertion is t-exact and these are its usual actions on cohomology. The relative comparison vanishes after the ordinary Jacobian differential by the preceding argument, independently of the subsequent two-column terms. The bounded filtration therefore gives zero total relative Hom. This proves full faithfulness for all derived modules, including regular ones.

Finally a complex is S′-local precisely when B± act invertibly on its root cohomology: the inverted maps are endomorphisms of one compact root representable in degree zero. Every such cohomology module has just been recovered as an insertion. The fully faithful exact F preserves sums and products, being a finite matrix substitution on underlying complexes (it has a left adjoint as well). Its image is closed under extensions, sequential colimits and sequential limits. The usual truncations of complexes of a connective dg algebra recover the object: build bounded intervals from their cohomology, pass to bounded-above intervals by the inverse limit in the lower truncation, then take the filtered colimit over the upper truncation. Cohomology commutes with the required products and filtered colimits over a field. Hence the full image of F is D(S′). This is a shrinking equivalence from D(S) to its further localization by two compact cones. In particular its image localization is compactly generated. This establishes the unsigned regular-module transfer assumption via the two-sided finite-window lifting theorem; it does not by itself supply the presilting signed marks.
