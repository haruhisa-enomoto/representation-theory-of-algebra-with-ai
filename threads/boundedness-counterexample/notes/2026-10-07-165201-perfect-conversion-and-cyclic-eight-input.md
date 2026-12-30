# Perfect triangular conversion and an eight-module cyclic input

Date: 2026-10-07T16:52:01+09:00
Agent: /root
Status: proved/agent for the conversion, input construction, and obstructions.
The finite GF(17) input checks are recorded in the linked computation manifest.
No finite-pd Boundedness counterexample is obtained.

## 1. Conversion for bounded complexes of projectives

Let B,C be finite-dimensional k-algebras and let F be an ordinary finite
B–C-bimodule. All modules here are right modules. Put

```text
Γ = [[B,F],[0,C]],
E(Y) = Y⊗_B eΓ = (Y,Y⊗_B F),
J(X) = X⊗_C fΓ = (0,X).
```

Let X_i be bounded complexes of finite projective C-modules and Y_i bounded
complexes of finite projective B-modules. Choose degree-zero chain maps
φ_i:X_i→Y_i⊗_B F, equivalently maps J(X_i)→E(Y_i), and define
Z_i=Cone(φ_i). The complexes E(Y_i), J(X_i), and Z_i are bounded complexes
of projective Γ-modules. This does not require projectivity of F on either
side: induction of a projective B-module is a projective Γ-module, and
the analogous assertion holds for C.

For each ordered pair define

```text
D_ij^a = Hom_K(B)(Y_i,Y_j[a]) ⊕ Hom_K(C)(X_i,X_j[a]),
K_ij^a = Hom_D(C)(X_i,(Y_j⊗_B F)[a]),
δ_ij^a(g,h) = (g⊗F)φ_i − φ_j[a]h.
```

The shift identifications use the usual cochain signs. There are short exact
sequences, for every integer a,

```text
0 → coker δ_ij^(a−1) → Hom_K(Γ)(Z_i,Z_j[a]) → ker δ_ij^a → 0.       (1)
```

Consequently the direct sum of the Z_i is presilting exactly when, for every
ordered pair, δ_ij^0 is surjective and δ_ij^a is an isomorphism for all a>0.
Indecomposability and distinctness are additional requirements when counting
summands.

Proof. The four termwise Hom complexes are

```text
Hom_Γ(E(Y_i),E(Y_j)) = Hom_B(Y_i,Y_j),
Hom_Γ(J(X_i),J(X_j)) = Hom_C(X_i,X_j),
Hom_Γ(E(Y_i),J(X_j)) = 0,
Hom_Γ(J(X_i),E(Y_j)) = Hom_C(X_i,Y_j⊗_B F).
```

All the complexes on the left have projective source, so they compute
derived Hom. Writing Z_i=E(Y_i)⊕J(X_i)[1] with its cone differential gives
a short exact sequence of Hom complexes with the off-diagonal complex
K_ij[−1] as subcomplex and the two diagonal Hom complexes as quotient.
The connecting map on cohomology is precisely δ_ij^a. Its long exact
sequence gives (1). Requiring the middle term to vanish for every a>0
gives the stated necessary and sufficient conditions.

This is the bounded-projective version of the comparison in the local
OpenAI ARC source, `build/02-conversion.tex`, especially its four-Hom
identities and cone endomorphism sequence. The source there uses complete
resolutions and stable Hom. Here ordinary bounded projective complexes
supply perfection directly, and the assertion treats every ordered pair.
The frozen source commit is
`adc7f1241b42e322a6451854ab7e4b4c146bf78a` in `../openai-math`.

If all X_i,Y_i resolve modules of projective dimension at most two and are
supported in [−2,0], each Z_i is supported in [−3,0]. Thus only positive
degrees 1,2,3 need calculation. With B=C a three-simple algebra, Γ has six
simples. Eight distinct indecomposable presilting Z_i would therefore
already give positive excess two. Over an algebraically closed field,
claim 1 converts them to a module of projective dimension at most three,
with the same excess; a width-three realization has 24 simples and 26
module summands. The comparison criterion alone does not construct them.

## 2. Why the input must retain cross-Hom

If T_1,…,T_m are mutually self-orthogonal modules of finite projective
dimension, their Hom-dimension matrix is their Euler matrix. It factors
through K_0(proj A), so its rational rank is at most n(A). A Hom-orthogonal
family has a nonzero diagonal matrix and hence m≤n(A). This is the
finite-pd case of the Euler constraint already used in claim 24.

For the new input use a self-injective algebra whose projectives have a
singular Hom matrix. Let k contain a primitive eighth root q, and put

```text
R = k⟨a,b⟩/(a^8, b^8−1, ba−q ab).
```

The basis a^u b^v, 0≤u,v<8, gives dim R=64. Decomposing k[b] by its
eight eigenvalues identifies R with the path algebra of an oriented
eight-cycle modulo all paths of length eight. Thus R is split basic
Frobenius. Its eight indecomposable right projectives P_i have dimension
eight, pairwise Hom dimension one, and End_R(P_i)=k. Their tops have
distinct b-eigenvalues q^i. In a basis u_0,…,u_7 one may write

```text
u_j a = u_(j+1)  (j<7),       u_7 a=0,
u_j b = q^(i−j)u_j.
```

The arithmetic choice k=GF(17), q=2 makes the entire input exact over a
small finite field. The symbolic construction also applies over its
algebraic closure and over any field containing such a q.

## 3. A 53-dimensional directed encoding

Introduce c=a², d=a⁴, e=b², f=b⁴. A quadratic presentation of R has
generators a,b,c,d,e,f and relations

```text
c−a², d−c², d², e−b², f−e², f²−1, ba−q ab.
```

Let B have vertices 0,1,2 and arrows x_0:0→1 and x_1:1→2 for
x∈{s,a,b,c,d,e,f}. Products are in traversal order, matching QPA right
modules. Impose the six relations

```text
x_0 s_1 − s_0 x_1 = 0   (x=a,b,c,d,e,f),
```

and the seven relations

```text
s_0 c_1−a_0 a_1,    s_0 d_1−c_0 c_1,    d_0 d_1,
s_0 e_1−b_0 b_1,    s_0 f_1−e_0 e_1,    f_0 f_1−s_0 s_1,
b_0 a_1−q a_0 b_1.
```

These thirteen length-two relations are independent: the six compatibility
relations have their unique x_0 s_1 terms, and the remaining seven have
distinct square or mixed-variable pivot terms. There are no paths of
length three. Hence

```text
dim B = 3 + 14 + (49−13) = 53,      gldim B ≤ 2.
```

For a right R-module Y let M(Y) place Y at each vertex, use identity maps
for s_0,s_1, and use the corresponding R-operators for the other arrows.
The B-relations hold. The full subcategory where s_0,s_1 are invertible is
equivalent to mod-R: identify all three spaces by these arrows; the six
compatibilities identify the two copies of each generator, and the other
relations become exactly the displayed presentation of R. This subcategory
is extension closed, since a short exact sequence whose outer terms have
invertible s-maps also has invertible s-maps in its middle term.

Set V_i=M(P_i). Full faithfulness and extension closure give, for every
ordered pair,

```text
dim Hom_B(V_i,V_j)=1,       Ext_B^1(V_i,V_j)=0.
```

In particular the V_i are eight distinct indecomposables, each with
dimension vector (8,8,8). The Euler form of the three-vertex presentation
on this vector is

```text
3·64 − 14·64 + 13·64 = 128.
```

Since gldim B≤2, it follows that

```text
dim Ext_B^2(V_i,V_j)=127,       Ext_B^a(V_i,V_j)=0  (a>2).          (2)
```

Thus pd_B V_i=2 and gldim B=2. Both the Hom and Ext² dimension matrices
have rank one. This removes the full-rank semibrick matrix obstruction;
it does not cancel Ext².

## 4. The action on Ext² rules out a single representable probe

The dimensions in (2) are supplemented by a useful functor calculation.
For each j there is a right R-module W_j representing

```text
Ext_B²(M(P),V_j) = Hom_R(P,W_j)    (P a finite projective R-module).
```

In fact

```text
W_j ≅ P_j^15 ⊕ ⊕_(i≠j) P_i^16.                                (3)
```

To prove this, use the usual vertex-arrow-relation Hom complex for the
three-vertex algebra. Its terms on M(P),V_j are three, fourteen and
thirteen copies of Hom_k(P,P_j), respectively. The resolution is exact
because all relations have length two and there are no paths of length
three; equivalently one uses the length-two relative bar resolution over
the vertex algebra. As functors on proj-R, Hom_k(P,P_j) is represented by
Hom_k(R,P_j)≅(DR)^8. The computed zeroth and first cohomology therefore give
an exact sequence of right R-modules

```text
0 → P_j → (DR)^24 → (DR)^112 → (DR)^104 → W_j → 0.
```

R is Frobenius, so DR is isomorphic to R as a right module, and every
projective is injective. Starting with P_j, split successive inclusions.
All the resulting kernels and cokernels are projective. In K_0(proj R),
[W_j]=(24−112+104)[R]−[P_j]=16[R]−[P_j], proving (3).

In particular W_j is an injective cogenerator. Every nonisomorphism between
two projectives induces a nonisomorphism after applying Hom_R(−,W_j).
Consequently no fixed index r and maps v_i:V_r→V_i can make all maps

```text
Ext_B²(V_i,V_j) → Ext_B²(V_r,V_j),      g ↦ g v_i,
```

isomorphisms when i≠r. This excludes the proposed coefficient functor
RHom_B(V_r,−) with a one-dimensional auxiliary object, already at the
comparison-map stage. Matching the common dimension 127 is insufficient.

## 5. Seven fixed self-Ext² directions obstruct the scaling twist

Give a,c,d internal degrees 1,2,4 and b,e,f,s degree zero. Grade each P_i
by deg u_j=j. The presentation and all module structures are graded.
Write

```text
W(t) = (1+t+…+t^7)(1+t^(−1)+…+t^(−7)).
```

The arrow-degree polynomial for one layer is 4+t+t²+t⁴, while the
relation-degree polynomial is 6+2t+2t²+2t⁴+t⁸. A Hom cochain on an arrow
or relation of degree w shifts its character by t^(−w). Thus the graded
Euler character of the self-Hom complex of V_i is

```text
[3−2(4+t^(−1)+t^(−2)+t^(−4))
   +(6+2t^(−1)+2t^(−2)+2t^(−4)+t^(−8))]W(t)
 = (1+t^(−8))W(t).
```

Zeroth cohomology is the identity in internal degree zero and first
cohomology vanishes. Hence the internal-degree-zero part of Ext² has
dimension 8−1=7. Scaling degree w by λ^w fixes this seven-dimensional
subspace for every λ∈k^×. The graded module supplies an isomorphism of
each V_i with its twist.

In particular, take the ordinary coefficient functor Id⊕β_λ and the map
φ_i=(id,θ_i), where θ_i identifies V_i with its twist. On a self-Hom
group the comparison map of section 1 becomes, under these identifications,

```text
(g,h) ↦ (g−h, β_λ(g)−h).
```

Its degree-zero cokernel has dimension one. Its degree-two kernel contains
the seven fixed directions. Formula (1) therefore gives positive self-Hom
in degrees one and two, and also in degree three by the degree-two
cokernel. Over GF(17), λ=3 has order sixteen; the displayed character has
weights only from −15 through 7, so the fixed Ext² subspace has exactly
dimension seven. The resulting cone's self-Hom dimensions in degrees
0,1,2,3 are respectively (1,1,7,7). This ordinary two-twist construction
does not produce a presilting object.

## 6. Finite check and next construction requirement

The [QPA manifest](../../../results/boundedness-counterexample/cyclic-eight-quadratic-encoding.md)
records all 64 ordered pairs over GF(17), q=2, and terminating resolutions
for all eight modules. Its program calls the source-faithful QPA engine for
algebra, module, Hom, Ext and resolution operations. The graded obstruction
and the functor statement (3) are symbolic proofs, not claims about output
from that finite calculation.

The surviving construction problem is explicit: find an ordinary B–B-
bimodule F and maps between the bounded projective resolutions of the V_i
and V_i⊗ᴸ_B F satisfying all comparison maps in section 1, with at least
seven distinct indecomposable resulting cones. A noninvertible selection
or a nonsplit coefficient construction may change the fixed Ext directions
and the degree-zero cokernel simultaneously. The single representable
probe and the direct sum of the identity with a scaling twist cannot do so.
No such coefficient bimodule has yet been constructed. The source realization
theorem's module-by-module tensor formula alone does not give these Hom
comparison isomorphisms.

The finite-pd Boundedness campaign remains unresolved and active. The
forward-citation check of Enomoto arXiv:2301.13498v2 on this date retrieved
eight distinct citing works from Semantic Scholar and OpenAlex with complete
provider pagination. No new exact settlement was identified. The new
Zhang–Zhou abstract, arXiv:2610.00105v1, concerns self-orthogonal tau-tilting
and finitistic dimension; it was a discovery screen only. Chang–Tang's
existing module conversion remains the recorded claim-1 input.

## Canonical implications

Claims 75–76 record the reusable perfect-conversion criterion and the cyclic
eight-module input with its action and scaling obstructions. The ledger's
current campaign direction now refers to this concrete comparison problem.
Neither those claims nor the finite computation resolve Boundedness.
