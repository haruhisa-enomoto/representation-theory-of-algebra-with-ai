# A uniform 24-simple bound for unbounded common-vector multiplicities

Date: 2026-12-05T08:44:42+09:00
Agent: Codex (relative_small)
Status: proved/agent, without independent audit or owner check

Over every field a split algebra on **24 simples** of dimension at most **114,584** has an infinite self-orthogonal family of scalar bricks in which arbitrarily many members have one dimension vector as the vector varies. In characteristic zero and every characteristic at least seven the same presentation works, with global dimension at most five. The smaller small-characteristic constructions and the common graph realization are in the [24-simple construction](2026-12-05-081427-infinite-absolutely-scalar-bricks-on-24-simples-over-every-field.md).

## One three-level presentation with unbounded fixed-vector multiplicities in characteristic zero and all characteristics at least seven

Fix an orbit of the doubling automorphism on a pair of roots of unity of odd order. Over an algebraic closure the orbit module has one eigenvector for each point, with space coordinates given by the two coordinates of the point and time acting by cyclic permutation in the convention t x t⁻¹=x², t y t⁻¹=y². The following single finite split integral quiver presentation works over every field of characteristic zero or characteristic p≥7. Over each field one infinite family of absolutely scalar bricks has unbounded multiplicities at individual dimension vectors. The same bounds of 24 simple types and global dimension at most five hold as above. The ordinary algebra dimension for this presentation is 114,584.

Choose ℓ=3 or 5, and for every a≥1 put m=ℓᵃ, n=φ(m). Multiplication by two acts transitively on the primitive m-th roots: it has order two modulo three and four modulo five, and v₃(2²−1)=v₅(2⁴−1)=1, so the order multiplies by ℓ at each lift. For each b in Z/m the points (ζ,ζᵇ) for primitive ζ form one orbit of length n, defined over the prime field. Its prime-field form is the module on k[s]/Φ_m(s) with x,y multiplication by s,sᵇ and t induced by s↦s². All m labels are distinct. In characteristic zero choose ℓ=3. In characteristic p≥7 at least one of ℓ=3,5 has 4ⁿ≠1 for every a: if the order of 4 divided one length from both series, it would divide gcd(2·3ʲ,4·5ʰ)=2, implying p divides 15. All n in either one series are units and form a divisibility chain. In particular, on Hom between any two members of this family the permutation T coming from conjugation by time satisfies T−4 invertible, since its order divides the larger length.

Begin with the three group relations r=xyx⁻¹y⁻¹, b=txt⁻¹x⁻², c=tyt⁻¹y⁻², all equal to one. In this argument b as a relator is independent of the earlier integer labeling an orbit. On Hom of two chosen modules write X,Y,T for conjugations. Thus X,Y commute, TX=X²T and TY=Y²T. On each geometric weight space X and Y have odd-order eigenvalues, so 1+X and 1+Y are invertible. In a triangular first-order extension let h_x,h_y,h_t be the left logarithmic derivatives. The derivatives A,B,D of the three words r,b,c are

    A=(1−Y)h_x+(X−1)h_y,
    B=(1−X²)h_t+(T−1−X)h_x,
    D=(1−Y²)h_t+(T−1−Y)h_y.

They satisfy (T−(1+X)(1+Y))A=(1−Y²)B+(X²−1)D by direct substitution. Instead impose just the two genuine group relations b(yby⁻¹)r⁻²=1 and c(xcx⁻¹)r(yry⁻¹)=1. Their derivatives at all marks are (1+Y)B−2A and (1+X)D+(1+Y)A. If these vanish, substitute B=2(1+Y)⁻¹A and D=−(1+X)⁻¹(1+Y)A into the identity. It gives (T−4)A=0. Thus A=B=D=0. Both presentations have precisely the same Hom and first extensions on the marked pairs.

Here these groups can also be read directly. Split Hom over the algebraic closure into the simultaneous unit-eigenvalue subspace W of X,Y and its weight complement. The complement is invariant under T, and its weights have at least one nonunit eigenvalue. On any such weight A=0 lets a unique change of splitting kill h_x and h_y there. B=D=0 then kill h_t, since the square of a nonunit eigenvalue of odd order is still nonunit. On W the equations on h_x and h_y are (T−2)h_x=(T−2)h_y=0 and imply both vanish since 4ⁿ≠1. Thus the distinct-orbit Hom and Ext¹ groups are zero; for an identical orbit W is its permutation diagonal, with degree-zero and degree-one groups respectively ker(T−1) and coker(T−1), each a line. This computation base changes exactly from the indicated prime-field forms.

Here is the explicit three-level algebra. The seven non-anchor symbols x,y,t,r,b,c,w may be constrained by six relations

    r y x = x y,        b x² t = t x,      c y² t = t y,
    b y b = r² y,       y w = c,            r y r w x c = x.

Where x,y,t are invertible, the first three and the fifth determine r,b,c,w, and the remaining two are the preceding group relations (cyclically rotate the last one). Orbit modules have r=b=c=1, w=y⁻¹. All extensions of two such modules still have x,y,t invertible. Introduce intermediate symbols and break the six relations into seventeen binary products as follows; let u,v,U,V be four different symbols:

    a=y x,     r a=x y,
    u=x t,     v=x u,    b v=t x,
    U=y t,     V=y U,    c V=t y,
    i=y b,     j=r y,    b i=r j,       y w=c,
    k=x c,     l=w k,    m=r l,         n=y m,     r n=x.

Create 18 arrows from 0 to 1, one anchor z and one for each right factor a,b,c,i,j,k,l,m,n,t,u,v,U,V,w,x,y. Create eight arrows from 1 to 2, one anchor Z and one for each left factor b,c,r,t,w,x,y. Products use left upper and right lower arrows, singleton s is Zs, and the six symbols b,c,t,w,x,y available at both levels have the additional relations sz=Zs. When z,Z are invertible these equations identify with the six displayed relations. In particular the three-level modules on our marks have exactly the Hom and Ext¹ computed above. The 23 binomial equations identify 23 independent pairs of two-paths: from the displayed list no cycle of identifications occurs (every subtree obtained by adjoining sz=Zs joins a previously unused path ending in z). The Cartan matrix therefore has rows (1,0,0),(18,1,0),(121,8,1) and dim E=150. The global dimension is at most two, and the Euler on two constant-vector modules is zero by 3−26+23=0. It follows that their Ext² groups vanish. In particular we recover mutually orthogonal modules with the diagonal (0,1)-spherical Hom.

Take the lower-time co-mark (z,t) and upper-time mark (Z,t) as in the preceding section; use the upper letter t acting from 1 to 2 for the latter. The two tests through old vertex 1 again have traces 1,n, and n is invertible. Hom_C(DC,C)=0 follows from the preceding pin argument with the upper arrows r,w: each acts injectively from level 1 to level 2 of every old or marking projective. In the path space of P₀ all relations using upper r identify ra with xy, ry with Zj, rj with bi, rl with Zm and rn with Zx (and xz). They identify no two upper-r words. Likewise wk=Zl and wz=Zw give no collision among upper-w words. On P₁/P₂ at the marking only t−Z is killed and the r,w images survive. The old lower anchor is injective on remaining old source coordinates. Now all steps of the one-sided triangular construction above apply. There are 24 simple types; the global dimension is at most five. The dimension vectors at all m labels for any fixed a are identical: they have the same old dimension n everywhere and the same mark/co-mark dimension one, and the projective triangle computing each coordinate in the tilting heart is independent of the label. Thus the m distinct scalar bricks occur in one common dimension vector and m increases without bound in this one algebra.

For the ordinary dimension, C in order (mark,0,1,2) has Cartan rows (1,0,0,0), (0,1,0,0), (1,18,1,0), (7,121,8,1); dim C=159. B appends the old rows at 0,1 in its time columns as in the preceding section, and dim B=174. In the last term of the dual bimodule resolution of C after passage to the right top there are 23 copies of C e₀ and one copy of C e_mark, all at terminal vertex 2. The domain of the derivative has eight copies of C e₁. On the old equation at upper/lower products αj=βh, it acts by R_α j−R_β h. At level 1 its kernel is zero: the six equalities R_s z=R_Z s force R_Z and the six overlap variables to vanish, and R_r a=R_x y then forces R_r=0. At level 2 the eight unknowns are linear combinations of all upper arrows. The right-b and right-z maps of the upper arrow span are injective, and their images meet exactly in the line Zb=bz: inspection of the displayed presentation gives the only other identification involving an upper-arrow-times-b as yb=Zi, and Zi is not an upper-arrow-times-z. Hence R_b z=R_Z b implies R_Z=λZ. All six overlap variables are then λs by right-z injectivity. Right multiplication by a is injective as well: only ra=xy leaves that column and no other product returns to it. Thus R_r a=R_x y implies R_r=λr. Conversely the scalar solution annihilates all equations including the mark (t−Z)m_mark. The terminal cover has multiplicity

    23·140+9−(8·9−1)=3,158.

The induction column b from the earlier calculation is (9,159,10,1). One obtains 1ᵗ C C⁻ᵗ C=(19595,336898,22744,3158), and the total Euler crossing vector χ=(−19505,−335327,−22645,−3148). With terminal row/column sums 137 and 1, the total ordinary dimension is

    159(174+1) − 380625 + 3158(137+1−3148) + 3158² = 114,584.

Together with the d=p presentations at the three small primes this gives an absolute 24-simple, dimension-114,584, global-dimension-five upper bound on one algebra per arbitrary field with unbounded common-vector multiplicities, attained by one split presentation outside characteristics 2,3,5. The smaller dimensions at the three omitted primes are given above.
