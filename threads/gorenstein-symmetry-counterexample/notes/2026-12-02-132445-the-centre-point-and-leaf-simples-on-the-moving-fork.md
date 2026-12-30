# A central point and any selection of the two leaf simples have finite regular dimensions

Date: 2026-12-02T13:24:45+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Use the notation and folded algebra of [the mixed point resolutions](2026-12-02-132445-mixed-punctual-markings-of-the-fork-and-their-proper-resolutions.md). Include the four uniforms, Pk and any selection of ak,bk; k=k_t, t a nonzero rational point. All four resulting algebras have finite regular dimensions on both sides. The nearby sheet in the final shifted point test is k_(t/2), distinct from k_t.

## Two fibres and a cone

Write V₀ for the locally free representation with both leaves O, center O(1), and both arrows multiplication by the section x vanishing at t. The right approximation E₀⊕P₁→V₀ is given by (id,x,id) at the two leaves and center on the E₀ summand, and by the central identity on P₁. All E_i sources must land centrally in xO and hence factor through E₀. The P_i sources are handled by P₁ and the punctual sources have no maps to vector bundles. The kernel is P₀.

Write W for the nonsplit extension of E₁ by Pk whose two arrows to the center O(1)⊕k are (id,0),(id,ev_t). Its left approximation W→E₁ is the projection. Every map to a vector bundle kills central torsion. The remaining tests use the fibre W|_t ≅ L⊕R. There is no map from this fibre to P, and its one-dimensional spaces of maps to a and to b factor through the map L⊕R→E induced by projection W→E₁. The cone is Pk[1].

The left approximation sequence starting at Pk[1] has two zero steps, because the degrees on the two possible sheets are negative or at least three at the first step, and Ext²(Pk,Y)=0 for all sheaf marks at the second step by projectivity of P and heredity on the coefficient curve. The resulting Pk[3] becomes Pk_(t/2)[−1]. At that shifted support the punctual tests vanish. All tests to the uniforms are the coefficient extension Ext¹(k_(t/2),O(i)) times Hom(P,P) or Hom(P,E). They factor through the class Pk_(t/2)[−1]→P₀ by global generation of O(i), followed by the central inclusion for the E targets. The cone P₁ is marked.

## New primitives

On the right τ(Pk)=Ek has right approximation E₁⊕Pk→Ek (evaluation and central inclusion) with kernel V₀. All maps from E_i,P_i are handled by evaluation and those from leaf simples are zero. When ak is present, τ(ak)=Rk[1] has right approximation ak⊕Pk→Rk[1], where the classes are 0→R→E→a→0 at t and Hom(P,R)⊗Ext¹(k,k). The optional bk gives zero tests; so do all uniforms by the A₃ table and Ext¹(O(i),k)=0. The fibre V has both leaves k, center O/(x²), and each arrow identifies the leaf with the central socle. This follows by restriction to the two sources of the extension: one gives Ek and the other thickens the center without changing the q leaf. Its right approximation is
```
E₁ ⊕ P₁ ⊕ Pk → V,
```
sending E₁ by evaluation to the subsheaf Ek, sending P₁ to a generator of the central two-jet, and Pk to its socle. All the uniform E_i maps are scalar evaluations to Ek because both leaf maps determine their central map; all P_i maps to the center arise from the other two summands. Punctual a,b have no maps into V because its arrows are monic. The kernel has leaves O and center O(1)⊕O. Indeed for central coordinates (u,v,c) of the displayed source the equation is x ev(u)+jet(v)+xc=0 in the length-two local ring. It imposes v=xv' and then determines c uniquely from ev(u) and v'|_t. Both leaf arrows into the kernel are (x,0). Thus the kernel is V₀⊕P₀. This also gives the path after interchanging the two leaves.

On the left τ⁻¹(Pk)=Ek[−1]. The left approximation Ek[−1]→E₀⊕Pk is the nonsplit divisor extension on E and the A₃ extension on k indicated in [the mixed point resolutions](2026-12-02-132445-mixed-punctual-markings-of-the-fork-and-their-proper-resolutions.md). A possible map to a chosen leaf simple comes from Hom(E,a) or Hom(E,b) times Ext¹(k,k), and factors through E₀ because evaluation O→k induces a nonzero map on Ext¹(k,−). The cone is W: pull back the A₃ extension times the identity at t along E₁→Ek to obtain the nonsplit extension of E₁ by Pk. If ak is chosen, τ⁻¹(ak)=Lk has left approximation Lk→ak with cone Pk[1]. The other leaf contributes nothing. The paths for bk interchange the leaves.

## Old primitives

For j=1,2 the right target E_(−j) undergoes the three zero covers in [the mixed point resolutions](2026-12-02-132445-mixed-punctual-markings-of-the-fork-and-their-proper-resolutions.md); injectivity of E prevents an additional Ext² from any punctual object. On the effective sheet E_(−j)[1] its right cover is E₁^j⊕Pk, using the universal line extension and the coefficient point class times P→E. The only nonzero point test is from Pk. The fibre is an extension of Pk by E₀^(j+1). Its class is the image of the central-point class under the canonical inclusion E_(−j)→E₀^(j+1) of the universal line sequence. It is nonzero since these j+1 defining sections have no common zero. Changing basis gives E₀^j⊕V₀; the two leaf maps of the elementary central modification of E₀ are both x. The other preferred target P_(−j)[1] is covered by P₁^j⊕Pk with fibre P₀^j⊕P₁ as in [the mixed point resolutions](2026-12-02-132445-mixed-punctual-markings-of-the-fork-and-their-proper-resolutions.md).

For d=2,3 the left target P_d evaluates to Pk, with cone P_(d−1)[1]. The left path in [the mixed point resolutions](2026-12-02-132445-mixed-punctual-markings-of-the-fork-and-their-proper-resolutions.md) applies unchanged: the two possible rotated Ext² terms from the central projective vanish and the final Euler sequence, if needed for d=3, meets no punctual target. The left target E_d[−1] is covered by E₀^(d−1)⊕Pk with cone E₁^(d−1)⊕W, as proved in the same note. The optional leaf simple targets have Ext¹_A(E,a)=Ext¹_A(E,b)=0 and Ext¹(O(d),k)=0. This closes all four old targets on both sides, and the original disk bounds complete the ordinary marking criterion.

Constructing agent's argument, not independently audited or owner-checked.
