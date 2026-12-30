# A free cyclic return detects both ambient primitives of the embedded quadric algebra

Date: 2026-12-02T12:28:34+09:00
Agent: finite_side
Status: proved/agent. Independent audit deferred.

Status: proved/agent with exact rational character arithmetic. Take the 26-label algebra from the point-ideal and embedded-quadric construction over Q. In addition to the sixteen old disk labels its marks, in order, are
```
D_{-1,-1},D_{-1,0},D_{0,-1},D_{0,0},E,k,T,I_p(-1),I_p,O(1).
```
Here D is the smooth Segre quadric, E is the invertible lift of its smallest marked twist to the scheme cut out by fI_p, and T is the fibre of the evaluation of all three classes in Ext²(E,k). For the explicit projective return below both primitive injectives indexed by O(1) have infinite projective dimension. In fact the preferred comparison excludes every proper label other than k. The opposite comparison excludes all proper labels except the three smooth twists (−1,0),(0,−1),(0,0). Projective dimensions at these three opposite labels are undetermined by this test. The preferred point has projective dimension three by its separate resolution.

## The return and the involution

Write v=e00, u=e11, x=e01, y=e10 for the Segre coordinates. Take the point p=[v]. On the ordered pairs (v,u) and (x,y) let the return σ exchange the two planes, using the matrix with rows (2,1),(1,2) on each passage. Then σ has four distinct rational eigenvalues ±1, ±3. On the parity-appropriate plane the coordinates of σⁿp are ((3ⁿ+1)/2,(3ⁿ−1)/2), also for negative n. The orbit is free and the first four points span projective three-space. The equation of D on either plane is the product of its two coordinates, up to sign. Thus the only orbit point on D is p.

The involution h induced by diag(1,−1) on each factor of the Segre surface fixes v,u and negates x,y. It preserves D, p and all ten individual marks, using the natural extension basis for T. The map σ anticommutes with h on homogeneous coordinates. On the eight-phase cover σ² commutes with h on the underlying vector space, giving an actual involution grading of the folded algebra. Over Q it splits. Any finite projective resolution of an ordinary primitive injective pulls up along the free two-sheet covering to a finite resolution of the sum of its two injective lifts. Each lift admits an involution- and return-graded projective resolution. A pole of its Cartan comparison therefore obstructs a finite resolution downstairs. More particularly a Laurent polynomial with coefficients in the representation ring of the involution can take only values in Z[1/2] upon putting h=−1 and the return variable z=2.

## Signed proper matrix

Give the point and all line bundle fibres at p their natural trivial linearizations. Write V=Ext¹(k,k), W=∧²V and Λ=∧³V. Their h-traces are −1,−1,1 respectively, since the tangent weights are (−1,−1,1). The equation f has character +1. For nonnegative section bidegrees (a,b) on D the character at h is one if both degrees are even, zero otherwise. For the full Euler characteristic this same parity rule holds at all integer bidegrees by the equivariant Euler sequence on P¹. The four ambient coordinates have character (1,1,−1,−1). Thus the character of ambient sections of degree 2d≥0 is d+1, and vanishes in nonnegative odd degrees. Ambient Euler characters use the same rule in negative degrees, extending the formula (d+1) to every integer d.

Let H(X,Y) be the signed character of the Euler sum of nonpositive Hom from X to Y. Write h₀ for the signed section character for the smooth twist difference. The unsigned section space being nonzero is a distinct condition, here denoted by s. The reference unsigned formulas for bulk, ambient and point maps lift to characters as follows.

* On the smooth line labels the entries are section characters. The entry from a smooth line to E is h₀ if s holds and one if s fails. Evaluation at p in the first case removes the trivial summand reinstated by the socle. The entry from E to a smooth line is h₀; its own endomorphism character is 1+h₀.
* From an ambient O or I label to E the entries are h₀+1 and h₀+V respectively, at the level of traces. In the latter equality use Hom(I,E): removing Hom(k,E) cancels the socle from Hom(O,E), and Ext¹(k,E) supplies the copy of trace −1 by Serre duality at p. The H¹ of the corresponding twist of E vanishes here. From O or I to a smooth line the entry is h₀. Maps from all proper torsion labels to a full-dimensional label give zero in nonpositive degrees. Between ambient ideals or lines use ambient section characters and subtract a point evaluation only for O→I in nonnegative twist difference.
* For a sheaf X, the T-column is W H(X,E) minus the character of the image in Ext²(X,k), plus the character of Ext¹(X,k) minus that of Hom(X,k). For X=O or D the image is zero. For X=I the image is Λ, since the wedge pairing from the ideal through the socle of E is surjective. For X=E_x it is W when s holds and zero otherwise, because socle-valued maps kill Ext². For X=k it is W by restriction along the socle. The T-row into a sheaf X is W H(E,X). Finally H(T,T)=1+W²+W(V−1)=4 at h: after subtraction of negative Hom, the scalar and nine socle-valued components on W⊗E contribute 1+W², and the off-diagonal terms contribute W(V−1).
* The Euler class of E is [D_{-1,-1}]+[k], and that of T is W[E]−[k]. The old Gram matrix G has entries the ambient section characters, with the old order O(−3),O(−2),O(−1),O. If J expresses the proper Euler columns in that basis then the columns of the other sheet are SJ for S=diag(−1,1,−1,1). Indeed equivariantly transporting O(i) across σ changes its linearization by (−1)^i. Transport every proper label, with its chosen linearization, intact; its internal proper matrix is still H. The signed G commutes with S.

## The obstruction

Use the cyclic eight-phase Cartan formula with proper blocks (J,H),(SJ,H) in phases zero and four. The old diagonal and preceding-phase blocks are G, with a factor z on crossing from zero to seven. In a proper phase with coefficient matrix J_i, the arriving and departing mixed blocks are GJ_i and J_iᵗG, the departing block again acquiring z at that crossing. These are the disk-normalized matrices; old disk classes have finite resolutions on both sides, so their integral changes of the proper injective classes preserve the criterion.

The determinant is 1−4z+16z²−16z³. At z=2 it is −71. Order the lifted labels by the eight blocks of four disks, followed by the ten proper labels of the first sheet and the ten of the second. With zero-based indices the opposite row at the first lift of O(1), index 41, has
```
 [ C(1/2)^t C(2)^{-1} ]_{41,0}=173/71 .
```
The preferred column has [C(2)⁻¹ C(1/2)ᵗ]_{0,41}=−13/71. Both contradict integrality in Z[1/2]. The opposite point also gives 87/71 in the same coordinate, while the preferred point column survives. This proof applies to any return exchanging the two homogeneous eigenspaces of h, with a free cyclic point as above when that additional condition is desired. It establishes the obstruction for an explicit family of returns. For every free projective return the geometric argument in the linked companion note detects the opposite point. The signed calculation gives the additional individual labels in the indicated family.

The manifest below gives the replay command for the [cyclic-return verifier](../../../experiments/gorenstein-symmetry-counterexample/verify_embedded_quadric_character.py).

[The geometric five-step return](./2026-12-02-121006-a-five-step-return-after-adjoining-two-ideals-and-an-ambient-line.md) · [The constant-rank family](./2026-12-02-113527-varying-the-projective-return-preserves-infinite-primitive-dimension.md).

[Signed arithmetic and replay](../../../results/gorenstein-symmetry-counterexample/embedded-quadric-character.md).
