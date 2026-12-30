# Control for embeddings into the Kronecker category

Date: 2026-11-06T11:57:41+09:00
Agent: Codex

Status: proved/agent. These are constructing-agent arguments, not
independently audited or owner-checked. No computational evidence is used.
Problem 12 remains unresolved for general tame target algebras.

## The distinction needed for Problem 12

The exactness test in [claim 5](../CLAIMS.md) does not imply control, even
if the resulting faithful exact functor contains a whole homogeneous tube
and preserves its almost split sequences. Section 1 gives an explicit
example. Sections 2–5 classify the controlled embeddings with a Kronecker
target and a homogeneous tube in their image. This provides a concrete
model for the global control obstruction.

Use the notation of the [exactness note](2026-11-06-113226-problem-12-exactness-test.md):
K is the path algebra of 1 ⇉ 2, P_n has dimension (n,n+1), I_n has
dimension (n+1,n), and L omits the two simple direct summands P_0,I_0.
All modules are finite-dimensional left representations. Define

```text
H_0(X)=Hom_K(P_2,X),  H_1(X)=X_1,
H_2(X)=X_2,          H_3(X)=Ext¹_K(I_0,X).
```

These are the four exact vector-space functors of that note. Their
restrictions to the relative projective pair P_1,P_2 are the pencils
P_0,P_1,P_2,P_3, respectively.

## 1. A functor containing whole tubes that cannot be controlled

For this example take k=C. Let x,y be the polynomial coordinates in the
models P_n=(k[x,y]_{n−1},k[x,y]_n;x,y). A morphism P_2→X evaluates
on the sink vectors x² and y² to give two natural maps

```text
H_0(X) ⇉ H_2(X).
```

These define a K-module F(X), and define a functor F:L→mod K. The
functor is exact because both of its vertex functors are exact. It is
faithful because H_2 is faithful on L.

For a regular module with arrows (1,T), a morphism P_2→X is determined
by a vector v, and its values on x²,xy,y² are v,Tv,T²v. Therefore

```text
F(k^n,k^n;1,T) = (k^n,k^n;1,T²).
```

In particular, if J_{λ,n}=λ1+N_n is one Jordan block and λ≠0, then
J_{λ,n}² is again one Jordan block, now with eigenvalue λ². Indeed,

```text
J_{λ,n}²−λ²1 = N_n(2λ1+N_n),
```

and the second factor is invertible. Its nilpotence index is exactly n.
Thus F sends the entire tube at λ onto the entire tube at λ², preserving
quasi-length. On the tube at λ, the substitution
z↦2λz+z² is an automorphism of the completed local ring k[[z]]. Its
inverse modulo each z^n shows that the restriction of F is an exact
equivalence onto the target tube; in particular it preserves the almost
split sequences there.

Nevertheless F is not controlled. For example,
F(R_{1,1})≅F(R_{−1,1}), whereas the two source modules are not
isomorphic. A controlled embedding reflects isomorphisms. There is also
an obstruction visible without inspecting regular modules:

```text
F(P_1) = P_0 ⊕ P_0.
```

Ringel's control lemma requires the image of an indecomposable source
object to have exactly one indecomposable summand outside the control
class. The two identical summands above are either both in that class or
both outside it, so neither choice works.

This example does not refute Problem 12: the inclusion L→mod K answers
that problem positively for this target. It refutes the proposed shortcut
from exactness, faithfulness and correct tube behavior to control of the
whole functor.

## 2. Classification with Kronecker target

**Theorem.** Let k be algebraically closed. An additive controlled exact
embedding F:L→mod K whose essential image contains a homogeneous tube
is full. Up to a field automorphism, an invertible change of the target
arrow coordinates and natural isomorphism, it is one of the three functors
with vertex functors

```text
(H_0,H_1),   (H_1,H_2),   (H_2,H_3),
```

and the standard two natural maps between the indicated consecutive
functors. Conversely, these three functors are full exact embeddings and
contain every homogeneous tube.

This is a classification for this target algebra, not an assertion about
all tame algebras.

## 3. Reduction to two homogeneous polynomials

First suppose F is k-linear. The target tube has mouth dimension (1,1).
By claim 4 and the block test of claim 5, the pencil of F(P_1),F(P_2)
at each target vertex has dimension difference one and is a sum of
P_0,P_1,P_2,P_3. Each block has dimension difference one, so there is
exactly one block at each vertex. Denote these blocks by P_r and P_s,
where 0≤r,s≤3.

The target's two arrows give morphisms P_r→P_s of pencils. If r>s,
both are zero, which is incompatible with containing a homogeneous tube.
For r≤s, put e=s−r. A morphism P_r→P_s is multiplication by a
homogeneous binary form of degree e. Thus the target arrows are given by
two such forms q_0,q_1.

Equivalently, the vertex functors of F are H_r,H_s, and its arrows are
the corresponding natural transformations. The identification follows from
the uniqueness part of claim 5. On a regular module (1,T), identify each
H_j with the space on which T acts; the standard consecutive natural maps
then become 1,T. The transformation associated with q_i consequently
acts as q_i(1,T), in these local coordinates.

If q_0,q_1 are linearly dependent, every
image is a representation with proportional arrows. Any indecomposable
regular summand of such a representation has quasi-length one: after an
arrow change one arrow is zero, and decomposition of the remaining linear
map gives only the two simples and copies of R_{0,1}. Such a functor
cannot contain a whole tube. Hence q_0,q_1 are linearly independent,
so e≥1.

We now exclude e≥2 using control. For r=0, the module F(P_1) has
dimension (0,s), hence is P_0^s. For s≥2 this contradicts the control
lemma exactly as in Section 1. The only remaining pair with e≥2 is
(r,s)=(1,3), for which e=2.

## 4. The quadratic case fails control

Suppose r=1,s=3, with q_0,q_1 linearly independent quadratic forms.
At P_1, the two arrows have domain k and images the independent vectors
q_0,q_1 in k[x,y]_2. Thus

```text
F(P_1) ≅ P_1 ⊕ P_0.
```

At P_2 the arrows are multiplication by q_0,q_1 from k[x,y]_1 to
k[x,y]_3. Every nonzero combination is injective, since it is
multiplication by a nonzero polynomial. Its Kronecker decomposition
therefore consists of preprojectives, with two blocks and total source
dimension two.

If q_0,q_1 are coprime, their images on k[x,y]_1 have zero intersection:
q_0a=q_1b with linear a,b forces a=b=0. Their images consequently
span k[x,y]_3, excluding a P_0 block. The only possibility is

```text
F(P_2) ≅ P_1 ⊕ P_1,
```

again impossible under control.

Otherwise their greatest common divisor is a linear form h. Write
q_0=h l_0 and q_1=h l_1, where l_0,l_1 are independent linear forms.
Let λ be the point where h vanishes. At a regular simple with parameter
λ, both target arrows vanish, so

```text
F(R_{λ,1}) ≅ I_0 ⊕ P_0.
```

At quasi-length two, choose a local parameter z vanishing at λ.
Evaluation of h on its Jordan block is a nonzero scalar multiple of
N_2. Since N_2²=0, the two target arrows are scalar multiples of N_2,
not both zero. Decomposing the rank-one map gives

```text
F(R_{λ,2}) ≅ R_{μ,1} ⊕ I_0 ⊕ P_0
```

for a parameter μ determined by l_0(λ),l_1(λ). In any control class,
exactly one of I_0,P_0 must be outside that class, by the first displayed
decomposition. The same noncontrol summand then occurs in the image of
R_{λ,2}. Either that image has more than one noncontrol summand, or its
unique one repeats the summand belonging to R_{λ,1}. Both alternatives
contradict Ringel's control lemma. This excludes the quadratic case.

It follows that e=1 and that (r,s) is one of (0,1),(1,2),(2,3).
An invertible target arrow change turns q_0,q_1 into the two coordinate
forms. The middle functor is the inclusion. The other two are the usual
Kronecker reflection functors, with the vertex names interchanged.
The first uses the kernel of X_1²→X_2, and the second uses the
cokernel of X_1→X_2². The absence of simple direct summands makes
these maps surjective and injective, respectively. Taking the inverse
cokernel or kernel reconstructs X and its morphisms, proving full
faithfulness. Their vertex functors are exact on L, as already established
in claim 5. On regular modules the reflection is an invertible change of
tube parameter, so each functor contains every homogeneous tube.

## 5. Additive embeddings are semilinear in this case

Now let F be only additive. The argument in section 7 of the exactness
note still gives the four-block decomposition and dimension difference
one at each target vertex. Thus its two pencils are again P_r,P_s.
For each a∈k, the images of the scalar endomorphisms a1 of P_1,P_2
define an endomorphism of each pencil. Since End_K(P_j)=k, they act
there by scalars σ_1(a),σ_2(a), where σ_i:k→k is a unital field
embedding.

At least one target arrow is a nonzero map between the two pencils;
otherwise no regular indecomposable could occur in the image. Naturality
with this arrow implies σ_1=σ_2=σ. Projective presentations now show
that F is σ-semilinear on every Hom space in L.

By claim 4, some regular simple has image a target regular simple M.
Its endomorphism ring is k. The control ideal in End(M) must be zero:
the only other ideal is the whole field, which would intersect the image
of the identity. The control decomposition on this endomorphism ring
therefore says σ(k)=k. Hence σ is an automorphism. Precomposing with
the inverse field twist makes F k-linear, preserving exactness and control,
and Sections 3–4 apply. Fullness is unchanged by the field twist.

## Evidence and canonical implications

The inputs are claims 4–5 and Ringel's control lemma on manuscript p. 11,
already checked in the earlier notes. The Kronecker classification and
polynomial Hom descriptions are the same Auslander–Reiten–Smalø inputs
identified there. The deductions and the counterexample in this note are
agent proofs, without a claim of historical novelty.

The prescribed-tube tests alone cannot establish the control required in
Problem 12. The new example satisfies even the whole-tube condition.
In the classified target, the decisive obstructions are repeated
indecomposable summands in images of the relative projectives or of the
first two objects of an exceptional source tube. For other tame targets,
these are concrete checks to perform before attempting a control ideal.
The general existence question remains unresolved.
