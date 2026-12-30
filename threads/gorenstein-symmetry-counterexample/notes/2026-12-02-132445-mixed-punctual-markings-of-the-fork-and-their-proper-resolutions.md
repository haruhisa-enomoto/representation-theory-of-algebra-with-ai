# Four mixed phase-zero markings with finite regular injective dimensions

Date: 2026-12-02T13:24:45+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Use the period-four A₃ × P¹ host of [the folded fork product](2026-12-02-132445-five-syzygies-double-the-parameter-of-a-point-on-the-fork-product.md), with P the central simple, L (resp. R) the left (resp. right) leaf projective, a (resp. b) the left (resp. right) leaf simple and E the full representation. Write X_j=X⊠O(j) and Xk=X⊠k_t, t≠0. Take all four uniform labels P₀,P₁,E₀,E₁ and add Lk,Ek,ak with or without Pk. Both regular injective dimensions are finite in either case, and also for the two leaf-swapped markings. The fold is the ordinary algebra from [the folded fork product](2026-12-02-132445-five-syzygies-double-the-parameter-of-a-point-on-the-fork-product.md). The point t can be any point with the same return history, since bundle tests are invariant and we use only the one punctual support in each phase.

The AR translates on stalks on the finite factor are τP=E[−1], τE=P, τL=a[−1], τR=b[−1], τa=R and τb=L. On the product τ acts by τ₀⊠(−⊗O(−2))[1]. A proper stable right approximation replaces a target by its fibre, and a left approximation replaces a source by its cone. Finite lengths at τ of every marking on the right and τ⁻¹ of every marking on the left, together with the old disk bounds, are sufficient by the ordinary marked-algebra primitive criterion. At each approximation below the deck shift by 4 contributes nothing outside the displayed sheet. The objects in the nonzero tests are sheaves, extensions of sheaves or the single amplitude-one cone noted below. Products of two hereditary categories have Ext only in degrees 0, 1 and 2. A zero step at the boundary is explicitly tracked.

## Punctual marks without Pk

On the right τ(Lk)=ak is marked. The targets τ(Ek)=Pk[1] and τ(ak)=Rk[1] each have right approximation from ak via the extension classes of
```
0 → Pk → Lk → ak → 0,
0 → Rk → Ek → ak → 0.
```
Their fibres are Lk and Ek. In the first case Ek→Pk[1] factors through Ek→ak because pulling the first sequence back to Ek gives the AR sequence with middle (L⊕R)k. The E_i maps factor by coefficient evaluation through Ek. The Lk and P_i test groups vanish. In the second case the Lk,Ek and all uniform tests vanish: Hom(L,R)=Hom(E,R)=Ext¹(L,R)=Ext¹(E,R)=0, and Ext¹(O(i),k_t)=0.

On the left τ⁻¹(ak)=Lk is marked. The target Pk=τ⁻¹(Ek) embeds in Lk with cokernel ak; its map to Ek factors through Lk, and all tests to uniform bundles vanish. The map bk[−1]=τ⁻¹(Lk)→Lk is the extension class of 0→Lk→Ek→bk→0, with cone Ek. For this last approximation the other punctual tests vanish, and all bundle tests vanish since Hom(b,P)=Hom(b,E)=0 and Hom(k_t,O(i))=0.

## Punctual marks with Pk

On the right τ(Pk)=Ek and τ(Lk)=ak are marked. In the two targets Pk[1],Rk[1] above the extra source Pk contributes one further map, from Hom(P,P) or Hom(P,R) tensored with Ext¹(k_t,k_t). Add Pk to the former cover ak. The new fibre V has central sheaf O/(x²), where x is a local parameter at t. For target Pk[1] its left leaf is k_t and the right leaf zero. For target Rk[1] both leaves are k_t. All nonzero arrows to the center include the socle. Indeed the new extension thickens the central P subobject by one power of x, while restriction to ak recovers the preceding extension Lk or Ek. Write Tk for the subrepresentation built from the leaf spaces and the central socle. Thus T=L or E respectively. There is a right approximation
```
P₁ ⊕ Tk → V
```
by any generator of the length-two quotient of O(1) at t and the inclusion. Every map from a punctual source lands in Tk. From E_i, compatibility with the leaf arrows forces the central image into the socle. From P_i the maps into the centre are all two-jets, and the generator plus the socle account for both coordinates, using global generation of O(1−i). The kernel vanishes at the leaves. Its central sheaf identifies via projection with O(1)(−t)=O, since the central socle coordinate of the source exactly cancels the residue of the remaining first jet. The fibre P₀ is marked.

On the left the τ⁻¹ targets of Ek and ak are marked. The map bk[−1]→Pk now accounts also for bk[−1]→Lk, since pushing the extension 0→P→R→b→0 along P→L gives 0→L→E→b→0. Its cone Rk embeds into Ek with cokernel ak. The remaining new target is τ⁻¹(Pk)=Ek[−1]. It maps to E₀⊕Pk by the class of the divisor extension 0→O→O(1)→k_t→0 on E, and the class of 0→P→L⊕R→E→0 on k_t. The E_i and the punctual Ek and ak tests from the coefficient Ext¹ classes factor through E₀: evaluation O→k_t is nonzero on Ext¹(k_t,−), since in the local parameter resolution the latter map reduces the coefficient modulo x. The Pk test is by the AR class. The Lk and P_i tests vanish. Its cone W fits into
```
0 → Pk → W → E₁ → 0.
```
The class is the nonzero pullback of the AR class under E₁→Ek. The sequence splits at every vertex, and after a change of splitting the two arrows O(1)→O(1)⊕k_t are (id,0) and (id,ev_t). There is a left approximation
```
W → E₁ ⊕ Lk
```
using projection and the projection onto Lk of the fibre W|_t ≅ L⊕R. This map is monic because the second component is nonzero on the central torsion Pk, and its cokernel is ak by the dimensions at the three vertices. Every map to a bundle kills Pk. For point targets, maps are determined by W|_t. The maps to Ek are spanned by the diagonal projection W→E₁→Ek and the map W→Lk→Ek. The ak maps factor via Lk and there are no maps to Pk. These facts prove the approximation.

## Uniform labels

For j=1,2 the right targets of P_i are E_(−j). The first three right covers are zero. At shift zero no map from a punctual mark reaches a bundle, and all Hom from O(0), O(1) to O(−j) vanish. At shift −1 both sheets vanish. At shift −2 the only possibility is Ext² from a test into E_(−j), zero by injectivity of E on A₃. Shift −3 gives the effective sheet E_(−j)[1], since E and the bundles are invariant under transport. At this point the positions and leaf names of deck translates cause no differences: use the displayed same-phase mark at t. A simultaneous right approximation is
```
E₁^j ⊕ Ek → E_(−j)[1].
```
The classes are a basis of H¹(O(−j−1)) and the nonsplit point extension on the curve. The bulk P_i tests factor through their natural map to E_i; the E₀ tests follow by multiplying the line classes by sections of O(1). For the point tests use injectivity of E, then every class from Xk is a map X→E times the coefficient class, hence factors through Ek. The fibre is E⊠(O^j ⊕ O(1)). Indeed pulling off the point extension replaces O(−j) by O(−j+1). The map H¹(O(−j−1))→H¹(O(−j)) is surjective with a one-dimensional kernel (for j=1 its codomain is zero). The resulting extension splits as a spare O(1) and the universal rank-j extension, with middle O^j, from the standard consecutive-line presentation on P¹.

The right targets of E_i are P_(−j)[1]. Without Pk the right approximation uses P₁^j alone and has fibre P₀^(j+1) by the same universal extension. All punctual tests vanish because Hom(L,P)=Hom(E,P)=Hom(a,P)=0 and Hom(k_t,O(−j))=0. The possible Ext¹_A(E,P) term in the bulk vanishes by the negative section degree. With Pk present use P₁^j⊕Pk instead, with fibre P⊠(O^j⊕O(1)) as in the preceding calculation.

For d=2,3 the left targets of E_i are P_d. Without Pk the left approximation P_d→Lk is the evaluation to the central socle. Its cone C fits in a triangle P_(d−1)[1]→C→ak→P_(d−1)[2]. Every map from C to a mark factors through ak since P_(d−1)[1] has no maps to any mark (the other sheet is in Ext³). The next cone is P_(d−1)[2]. With Pk present use first P_d→Pk and get P_(d−1)[1], followed by its zero left approximation. In both cases the left approximation from P_(d−1)[2] is zero (a potential Ext² on the transported sheet vanishes since P is projective). Its shift by three, on the sheet P_(d−1)[−1], ends by a zero approximation followed by the marked P₁ when d−1=1. When d−1=2, use P₂[−1]→P₀ with cone P₁² by the Euler sequence. Every map to an E_i factors through the corresponding P_i by the central embedding. Potential Ext¹(P_(d−1),Xk) vanishes for all punctual X since P is projective and the target coefficient is a point.

The left targets of P_i are E_d[−1] for d=2,3. Without Pk use E_d[−1]→E₀^(d−1) with cone E₁^d. The classes are a basis of H¹(O(−d)) and the higher coefficient section tests follow by multiplication. There are no tests to Lk,Ek,ak because Ext¹_A(E,L)=Ext¹_A(E,E)=Ext¹_A(E,a)=0 and Ext¹(O(d),k_t)=0. The uniform P_i tests vanish by the high source degree. With Pk adjoin the additional Ext¹_A(E,P) test evaluated at t. The cone now fits into 0→Pk→V→E₁^d→0. The extension class is the pullback of the nonzero AR class times evaluation along the canonical surjection E₁^d→E_d, nonzero on the fibre at t. A basis change on the d copies of E₁ gives V≅E₁^(d−1)⊕W, and the preceding two-step path for W closes this final target.

This is a constructing-agent proof; no independent audit or owner check.
