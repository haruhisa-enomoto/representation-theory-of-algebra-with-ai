# Bicompact boundaries cannot split the Sklyanin point curve

Date: 2026-09-08T14:42:35+09:00
Agent: codex
Status: proved/agent

## The remaining model-wide test

Use A and B from [Claim 108](2026-09-08-141219-a-one-simple-open-wide-category-without-approximations.md).
Suppose a bicompact torsion pair (T,F) has B as a canonical lower
label. Then:

1. Every thin brick of dimension (1,1,0) belongs to T.
2. Every thin brick of dimension (0,1,1) belongs to F.
3. The thin (1,1,1) modules with e_1=e_2=0 and nonzero maps at
   both stages either all belong to T or all belong to F.

The family in the third assertion is the smooth Sklyanin point curve.
Its members are pairwise Hom-orthogonal and are Hom-orthogonal to B
in both directions. These conclusions concern every possible bicompact
pair with label B, not only the surjectivity class excluded in the
[previous note](2026-09-08-142551-sklyanin-surjectivity-has-an-infinite-lower-boundary.md).
They leave two cases and do not rule out either case.

## A connected-family observation

For a bicompact pair choose finite modules M,N with

    T=T(M)=^perp N,       F=M^perp=F(N).

Membership in T and F is open in every fixed-dimension representation
variety, by upper semicontinuity of Hom(-,N) and Hom(M,-).

Suppose a connected algebraic family of nonzero modules has the
additional property that every member lies in T or in F. The two
membership loci are disjoint open subsets that cover the parameter
space. Connectedness forces all members to lie on one side. This
also applies to families of representations on line bundles, by
trivializing those bundles on open charts: membership is invariant
under change of bases.

The additional property cannot be omitted. A general module can
have both a nonzero torsion submodule and a nonzero torsion-free
quotient. We check the property separately for each family below.

## The two boundary projective spaces

Since B belongs to T, its simple quotient S_1 belongs to T. No
nonzero proper submodule of B belongs to T. Indeed, a T-subobject
I of B also belongs to alpha(T): the kernel condition for maps into
I follows by composing with I -> B. Simplicity of B in alpha(T)
then forces I=0 or B.

The only nonzero proper submodules of B are S_3 and the module
B_23 of dimension (0,1,1) with e_2=1 and x_2=y_2=z_2=0.
They both belong to F. For S_3 this follows because it is simple
and not in T; for B_23 its torsion submodule can only be 0, S_3
or B_23, leaving only 0.

For [v]=[v_e:v_x:v_y:v_z] in P^3, let X_[v] have dimension
(1,1,0) and first-stage arrow vector v. Let Y_[v] have dimension
(0,1,1) and second-stage arrow vector v. All relations hold because
each module is supported on two consecutive vertices. These
families exhaust the thin bricks of their respective dimensions.

The middle simple S_2 belongs to either T or F. If S_2 is in T,
then every X_[v] is in T by extension closure, because its factors
are S_2 and S_1. If S_2 is in F, the only nonzero proper submodule
of X_[v] is S_2, so its torsion submodule is either 0 or the whole
module. Each X_[v] therefore belongs to T or F. The connected-family
observation applies on P^3. The member X_[1:0:0:0]=B/S_3 belongs
to T, forcing every X_[v] into T.

The only nonzero proper submodule of every Y_[v] is S_3, which is
in F. Each Y_[v] therefore belongs to T or F. Connectedness of
P^3 and the member Y_[1:0:0:0]=B_23 in F force every Y_[v] into F.

This proof does not require classifying Kronecker torsion classes,
or transporting functorial finiteness through a quotient. It uses
both finite controllers directly.

## The point curve and its modules

For p=[p_x:p_y:p_z] define

    R(p)=[c p_x, a p_z, b p_y;
          b p_z, c p_y, a p_x;
          a p_y, b p_x, c p_z].

Its determinant is

    (a^3+b^3+c^3) p_x p_y p_z
       -abc(p_x^3+p_y^3+p_z^3).

Thus E={det R=0} is the smooth elliptic curve in the Sklyanin
hypotheses. At every point p of E, the matrix R(p) has rank two:
rank at most one would make every cofactor vanish and hence make
the gradient of det R vanish, contradicting smoothness. Its kernel
therefore defines a projective point q(p) varying algebraically in p.
This definition avoids an ambiguity between sigma and its inverse
when changing left/right point-module conventions.

Let Z_p have dimension (1,1,1), with e_1=e_2=0, first-stage
(x_1,y_1,z_1)=p and second-stage (x_2,y_2,z_2)=q(p). The three
commutation relations are automatic, and the remaining relations
are exactly R(p)q(p)=0. Local choices of homogeneous coordinates
give algebraic families on open charts of E, agreeing up to base
change on overlaps.

The only nonzero proper submodules of Z_p are S_3 and
Y_[0:q_x:q_y:q_z]. Both are in F by the preceding argument. Thus
the torsion submodule of Z_p is either zero or all of Z_p, and
every Z_p belongs to T or F. The smooth elliptic curve E is
connected, so its whole family belongs to the same side.

For completeness, an endomorphism of Z_p has scalar vertex maps;
the two nonzero arrow vectors force all three scalars to agree.
If p!=r, the first-stage equations for a map Z_p -> Z_r force
the first two scalars to vanish, and the second-stage equations
then force the third to vanish. Hence the family is a semibrick.
The e-arrow equations between B and Z_p force two of the vertex
scalars to vanish; a nonzero point-coordinate vector forces the
remaining scalar to vanish. Thus Hom(B,Z_p)=Hom(Z_p,B)=0.

## Consequences and unresolved step

The infinite-order Sklyanin theorem is not needed for the connectedness
argument, only for the non-finite homogeneous category in Claim 108.
Here the smoothness hypotheses and the displayed relations suffice.

A bicompact completion retaining B cannot remove just finitely many
members of either boundary P^3, nor divide the point curve between
the two classes. It must satisfy all three global conditions above.
Neither possible placement of the point curve has been excluded.
The point modules have not been shown to be canonical labels of
the hypothetical pair, so their infinitude alone is not a contradiction
to bicompactness. All four campaign targets remain open. No computation
or data files were used.
