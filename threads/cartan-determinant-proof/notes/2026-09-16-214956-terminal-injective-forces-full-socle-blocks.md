# What a terminal injective of smaller projective dimension would force

Date: 2026-09-16T21:49:56+09:00
Agent: /root
Status: proved/agent

## Setup and conclusions

Use the right-module conventions and terminal hypotheses of
[the incidence note](2026-09-16-210820-terminal-ideals-as-projective-incidence.md).
In addition assume det C(A)=-1. Order the vertices (a,d), with
pd T_a=4, pd T_d=3, and write

    C(A)=[[A,B],[C,D]],       p=dim Ext^1(T_a,T_d),
    q=dim Ext^1(T_d,T_a),    I_d=D(Ae_d).

Here the entry C and the matrix C(A) are distinguished by their arguments.
The entries are dim e_i A e_j; thus right projective dimension vectors
are its rows. In particular the right Euler matrix is C(A)^(-1).
As before m=dim Ext^4(T_a,T_d), y=dim Ext^3(T_d,T_d),
x=dim Ext^3(T_a,T_a), and kappa=dim Ext^2(T_d,T_a).

Suppose pd I_d<=3. Then:

1. The detector U from the incidence note is T_a^m, and a right module
   X has pd X<=3 exactly when its socle contains no T_a.
2. Put M=rad P_d, W={z in M e_a:zJ^2=0}, and H_W=WA.
   Then H_W is good, meaning pd H_W<=2. More precisely, for some r>0,

       H_W ~= K^r,       K=soc^2 I_d,

   where K has top T_a^p, socle T_d, and pd K<=2.
3. One has

       y=pm,       kappa=px,       p<q.

4. If p=1, every cyclic terminal ideal in M is good. If p>1,
   no cyclic terminal ideal in M is good.
5. The trace of K has the same two-sided conclusion as in the cyclic
   trace theorem: evaluation Hom_A(K,A) tensor_k K -> A is injective,
   and its nonzero image is a square-zero radical ideal of projective
   dimension at most two on both sides.

These are conditional statements inside the hypothetical negative branch.
They do not assert that any algebra satisfying that branch exists.

## The injective condition identifies the detector

The incidence note proves, for all X,

    D Ext^4(X,T_d) ~= Hom_A(U,X),

and pd X<=3 is equivalent to the vanishing of this group. Since

    Hom_A(U,I_d) ~= D(U e_d),

the condition pd I_d<=3 is equivalent to U e_d=0. The presentation of
U is radical and has target P_a^m, so top U=T_a^m. A module supported
only at a is semisimple because there are no loops. Hence U=T_a^m,
which proves assertion 1.

Recall its projective presentation

    P_a^h direct_sum P_d^y -> P_a^m -> U -> 0.

If U=T_a^m, the image of the first map is rad(P_a^m).
Modulo rad^2(P_a^m), its P_a^h part is zero: the diagonal entries
lie in e_a J^2 e_a. The P_d^y part must therefore cover the
T_d^(pm) first radical layer. It follows that

    y>=pm.                                                (1)

No minimal-cover property of the source of this presentation is assumed.

## The largest terminal ideal is good

The space W is nonzero by the incidence note. We claim that M/H_W has
no T_a in its socle. Represent such a putative socle element by u in
M e_a. For every arrow alpha from a to d, the element u alpha lies in
(H_W)e_d=WJ, which is annihilated by J. Since the radical is generated
by arrows, uJ^2=0. Thus u belongs to W and represents zero.

Assertion 1 gives pd(M/H_W)<=3. The sequence
0->H_W->M->M/H_W->0 and pd M=2 now give pd H_W<=2.

Write w=dim W and r=dim WJ. Multiplication gives an injection

    W -> Hom_k(V,WJ),       V=e_a J e_d/e_a J^2 e_d,

since projective socles contain no T_a. Consequently w<=pr.
The good-ideal equality from the incidence note gives ry=wm. Therefore

    pm<=y=wm/r<=pm.

All inequalities are equalities: y=pm and w=pr. The ordinary-module
terminal equality kappa m=xy gives kappa=px.

Moreover W -> Hom_k(V,WJ) is now an isomorphism. The full arrow
action on H_W is therefore the evaluation representation with top
Hom_k(V,k^r) and socle k^r. This is the direct sum of r copies of
the representation with top V^* and socle k. That representation
is K=soc^2 I_d: the second socle layer of the injective hull of T_d
has exactly one top coordinate for each arrow from a to d.
All paths of length two act by zero on both descriptions.
Thus H_W~=K^r and pd K<=2.

If p>1, a cyclic good ideal would require its radical multiplicity
to equal m/y=1/p, which is impossible. If p=1, every nonzero vector
in W generates a copy of K in K^r, which is good. This proves
assertions 2 and 4 as well.

## The strict arrow inequality in the negative branch

The Euler entries give

    kappa=C+q,       x=D+1+dim Ext^2(T_a,T_a).

Every path from d to a ends in one of the q arrows from d to a.
Factoring off that last arrow gives C<=qD. Thus kappa=px implies

    p(D+1)<=px=C+q<=q(D+1).

Hence p<=q. If p=q, both bounds are equalities and C=qD. The
determinant equation then reads

    -1=AD-BC=D(A-qB),

forcing D=1.

This is impossible here. If D=1, rad P_d has zero d-component and
therefore is a nonzero semisimple sum of T_a, of projective dimension
four. But pd(rad P_d)=2 because pd T_d=3. Hence p<q.

The opposite-algebra version says that the corresponding left injective
I_a^left=D(e_a A) can have projective dimension at most three only
when q<p. In particular the two additional injective hypotheses
cannot both hold. When p=q, both these injectives have projective
dimension four. This conclusion concerns the potentially smaller-pd
injectives, not merely the general fact that some injective attains
global dimension.

Passing to the opposite algebra interchanges p and q after relabeling
the terminal vertices. Thus one may arrange p>=q, in which orientation
pd I_d=4 and U has a nonzero d-component. The smaller-pd injective
shortcut cannot be a universal proof mechanism in that orientation.

## Extending the trace construction beyond cyclic top

First observe that every submodule N of K^n with pd N<=2 is a
direct sum of copies of K. Indeed, split off any semisimple T_d
summands complementary to rad N. Such a summand has projective
dimension three, so none is allowed. If top N=T_a^t and
rad N=T_d^s, the same terminal long exact sequence gives sy=tm.
Together with y=pm this says t=ps. Its injective arrow-action map
N e_a -> Hom_k(V,N e_d) is therefore an isomorphism, proving
N~=K^s. The case N=0 is included.

Set L=Hom_A(K,A). Evaluation L tensor_k K -> A has source of
right projective dimension at most two and image a submodule of A,
of projective dimension at most three. Its kernel consequently has
projective dimension at most two, so is a sum of copies of K by
the preceding paragraph.

But End_A(K)=k, directly from the full evaluation representation.
With respect to a basis of L, an embedding of one such copy of K
in L tensor_k K is given by a tuple of scalars. If it lay in the
evaluation kernel, that tuple would give a nontrivial linear relation
among the chosen basis maps K->A. This is impossible. Evaluation
is injective.

The dual of a projective presentation of K makes L a second
syzygy, so pd L<=2 on the left. Evaluation now gives both
projective-dimension bounds for its trace ideal.

Choose an embedding of K in H_W<=A, supplied by the direct-sum
description, so that elements of K can be multiplied inside A.
Finally K is indecomposable and nonprojective: it has Loewy length
two, whereas P_a is longer, and its top has no T_d. Any map K->A
hitting a projective top would split onto that indecomposable
projective, contradicting these facts. Thus all images lie in J.
For h in K and f in L, the endomorphism u |-> h f(u) of K has
image in KJ and hence is zero, since End_A(K)=k. This proves that
the trace squares to zero, just as in
[the cyclic trace proof](2026-09-16-213725-good-terminal-ideals-have-square-zero-traces.md).

## Consequence for the campaign

The injective shortcut gives a genuine sufficient condition for a good
ideal with several generators. For p>1 it simultaneously rules out
every good cyclic terminal ideal. It therefore cannot be used to
justify the earlier simple-top cut without a new argument. The
square-zero trace construction does survive, using K instead.

The remaining branches are precise: if pd I_d<=3, work with this
specific K and its trace; if pd I_d=4, the detector U has a nonzero
d-component and the general multiplication-incidence obstruction
remains. Neither branch presently proves the Cartan determinant
conjecture.

## Canonical implications

- Record the injective-branch existence theorem and its cyclic/noncyclic
  distinction as Claim 61.
- Retain the square-zero trace as the common structural object on the
  cyclic branch and on this new several-generator branch.
- Do not attempt to force smaller projective dimension for the two
  terminal injectives simultaneously: the arrow inequalities exclude it.
