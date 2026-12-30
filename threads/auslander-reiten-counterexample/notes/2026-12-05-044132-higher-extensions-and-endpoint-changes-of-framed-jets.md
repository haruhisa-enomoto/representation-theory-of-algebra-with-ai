# Higher extensions and endpoint changes of framed jets

Date: 2026-12-05T04:41:32+09:00
Agent: OpenAI Codex, graded discovery assignment for the one-sided resolution and lead for the two-ended extension.
Status: proved/agent, without independent or owner check.

## The one-sided presentation

Use the ordinary two-vertex ring of [the framed jet construction](2026-12-05-034043-mutually-hom-orthogonal-framed-jets-over-a-prime-field.md), prior to adjoining optional inverses. Write Tᵢx=fᵢ(x)Tᵢ, Tᵢa=a, Tᵢb=cᵢb and xb=0, where fᵢ(0)=0. There are h substitution operators. The ring has a finite triangular semifree nonpositive dg model. Adjoin degree −1 letters Hᵢ,Aᵢ,Bᵢ,K with differentials equal to those four relation types in their stated order, taking the left side minus the right side. Adjoin a degree −2 letter Lᵢ from W to V with

    dLᵢ=Hᵢ b−Tᵢ K+fᵢ(x) Bᵢ+cᵢ(fᵢ(x)/x) K.

Applying d gives zero by direct substitution. The dg augmentation sends all negative letters to zero. To prove this is a resolution, expand each negative letter into the leading word of its defining relation (Tᵢx,Tᵢa,Tᵢb,xb, or Tᵢxb). Order expanded monomials by the number of T's and then by the sum, over each occurrence of x, of D to the number of T's lying to its left, where D exceeds every degree of the fᵢ. This is a well-founded lexicographic pair of nonnegative integers. In any surrounding words Tᵢx→fᵢ(x)Tᵢ strictly decreases this measure, as do Tᵢa→a and Tᵢb→cᵢb. The second and third lower terms in dLᵢ also lower the measure except for the displayed −TᵢK, of the same measure as Hᵢb. The associated graded differential replaces each degree −1 letter by its leading word and replaces Lᵢ by Hᵢb−TᵢK.

For a fixed expanded word the forbidden pairs are disjoint except at triples Tᵢxb. Isolated forbidden pairs give the two-term identity complex of marked and unmarked words. For an overlapping triple the four possibilities (unmarked, first pair marked, second pair marked, whole triple marked) form an exact diamond in degrees 0,−1,−2. Distinct clusters tensor independently with the usual signs. Thus every expanded word with any forbidden occurrence gives an acyclic complex and each normal word gives one degree-zero copy. The ordinary algebra has exactly these normal words as its basis: the only critical overlap Tᵢxb reduces to zero in both ways since fᵢ(0)=0, and the same well-founded measure proves termination. Induction on that measure proves the claimed dg quasi-isomorphism.

For jets Eₙ,Eₘ use the finite universal-forms bimodule resolution of the semifree model. Its cochain groups in degrees 0 through 3 have dimensions

    1+nm,     (h+1)nm+2m,     h nm+(2h+1)m,     hm.

Indeed a degree −j arrow in the semifree resolution contributes in cochain degree j+1, with the source and target dimensions dictated by its endpoints. Thus χ(Eₙ,Eₘ)=1+(h−1)m. In the three-substitution model the higher Ext groups cannot have the required all-degree orthogonality. The finite-window theorem gives a derived-fully-faithful finite proper dg algebra with precisely this higher Ext, together with a forward finite-kernel realization of the previously given length-increasing functor: its left adjoint sends each vertex representable to a sum of the two free vertex representables according to the formula W′=W, V′=W⊕V. This last assertion concerns the ring without extra inverses and does not supply adjunction against arbitrary ambient targets.

## The two-ended presentation

Fix n in a residue class modulo p−1, with r its residue. At vertices W,V put x,y:V→V. Mark a,b:W→V and c,d:V→W, with

    ca=db=1,    ya=xb=cx=dy=0,
    xy=1−ac,    yx=1−bd.

On the standard length-n jet a,b are the first and last coordinate inclusions, c,d their dual coordinate projections, and x,y the forward and backward shifts. For each F in {x+x²,x+x³,λx} add one operator T_F with T_F x=F(x)T_F and T_F a=a, T_F b=F'(0)^(r−1)b. Add separately U_F y=F(y)U_F, U_F b=b, U_F a=F'(0)^(r−1)a. The U operators substitute in the reverse basis b,yb,…,y^(n−1)b. The two sets of substitution operators have no specified cross relations. Invert 1+x,1+x²,1+y,1+y² if needed to transport modules along the formal identifications. No assertion here of a finite semifree resolution of this algebra.

For self-extensions, after fixing the frame generator at W, the previous invariant-polar-part argument at x forces xⁿa=0 in the extension. Thus straighten x,a,c, and b differs from x^(n−1)a by one scalar multiple of the lower socle vector. The T_F actions are determined by x,a. The relation xy=1−ac puts the difference of any two candidate y maps in the lower ker x = k b on the upper-to-lower off-diagonal block. Imposing yⁿb=0, forced by the same polar-part argument at y using the U_F, kills that difference: the n terms in the variation of yⁿb are scalar multiples of the independent lower vectors b,yb,…,y^(n−1)b. Once y,b are known, bd=1−yx and injectivity of b determine d. The U_F actions are then determined by y,b. This leaves one self-extension parameter for the relative change of the endpoint markings, as for the one-sided jet. Off-diagonal Hom is zero by the original framed argument. The final calculation gives a nonzero off-diagonal Ext¹.

The additional end shift makes successive coefficient extraction a uniform operation: c y recovers the linear coefficient and d x the next-to-last. For extending a substitution action by one coefficient at its far end use the identity P(F(y))=P(0)+F(y)((P−P(0))/y)(F(y)). Its new highest coefficient is the old highest coefficient of (F(y)/y) times the old substitution action after the backward shift, plus F'(0)^n times the new highest input coefficient. These formulas can act on matrices at two vertices with V′=W⊕V; on jets they implement n→n+1 at both ends. The ordinary exact functor is given below.

Write h_F(t)=F(t)/t and γ=F'(0)^r. The functor taking residue r to
r+1 uses W′=W, V′=W⊕V, a′=(1,0)ᵀ, b′=(0,b)ᵀ, c′=(1,0),
d′=(0,d). The nonzero blocks of x′ are x′₂₁=a, x′₂₂=x, and those of
y′ are y′₁₂=c, y′₂₂=y. Set T′_F=diag(1,h_F(x)T_F) and

    U′_F = [ γ   η ],    η = c h_F(y) U_F x.
           [ 0  U_F]

These formulas satisfy the defining relations. For the top-right block
of U′_F y′=F(y′)U′_F use γc+ηy=c h_F(y)U_F, which follows from
xy=1−ac, h_F(y)a=F'(0)a and the given U_F a. The equation ηb=0 follows
from xb=0. All remaining equations follow by substituting the blocks.
The newly required local inverses exist by triangularity. The functor
is exact and sends the standard Eₙ to Eₙ₊₁, as seen on its two ordered
bases. This verifies ordinary transport in both endpoint coordinates.

There is an obstruction to total Ext-orthogonality in this presentation
for any two distinct lengths m,n with the same tame character. In the
direct sum Eₘ⊕Eₙ keep x,y,a,c and all substitution operators. Change b
to bD and d to D⁻¹d, with D the identity on Wₘ⊕Wₙ plus a nonzero map
from the second summand to the first. The relations at b,d survive,
since the two scalar endpoint eigenvalues agree and bd is unchanged.
The result is an extension of Eₙ by Eₘ. An off-diagonal V-component of
a splitting would have to intertwine x and y. On length s these two
operators generate the full matrix algebra, since
xⁱ(1−xy)yʲ gives all the elementary matrices. Their modules of distinct
sizes are nonisomorphic simples, so the off-diagonal component is zero.
The condition on a then forces the off-diagonal W-component to vanish,
contradicting the imposed change at b. Hence Ext¹(Eₙ,Eₘ)≠0.
