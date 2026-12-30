# Good cyclic terminal ideals have square-zero traces

Date: 2026-09-16T21:37:25+09:00
Agent: /root
Status: proved/agent

## Setup and statement

Use the right-module conventions of
[the incidence note](2026-09-16-210820-terminal-ideals-as-projective-incidence.md).
The algebra A is split basic, has two vertices a,d, no loops, and global
dimension four, with the terminal support of a hypothetical negative-Cartan
example. In particular pd T_a=4, pd T_d=3, every right projective socle is
supported at d, and every left projective socle is supported at a.
Write P_i=e_iA, J=rad A, and S_i=D T_i for the left simples.

Let H=zA be a nonzero cyclic right ideal in rad P_d with
z in e_d A e_a, zJ^2=0, top H=T_a and rad H=T_d^r.
Call H good if pd H<=2. Assume goodness in the following assertions.

1. Every nonzero map from H to a projective right module is injective.
2. Set L=Hom_A(H,A), regarded as a left A-module. Evaluation is an
   injective bimodule map

       L tensor_k H -> A,       f tensor h |-> f(h).

   Its image I=Tr_H(A), the sum of all images of maps H->A, is a nonzero
   two-sided ideal. Thus I ~= L tensor_k H.
3. The ideal I lies in J, satisfies I^2=0, and has projective dimension
   at most two on both sides.
4. There is a generator z' in e_d A e_a with
   J^2 z'=0=z'J^2 and z'A ~= H.

The quotient A/I has projective dimension at most three as an A-module
on either side. No assertion about its global dimension as an algebra is
made. Existence of a good H remains open.

## The injectivity mechanism

Every submodule of a projective module has projective dimension at most
three. For a nonzero map f:H->P, the generator z has nonzero image.
Since H e_a=kz, the kernel has zero a-component. It is consequently
semisimple of the form T_d^c.

If c>0, applying Ext(-,T_d) to
0->T_d^c->H->im f->0 gives an injection

    Ext^3(T_d^c,T_d) -> Ext^4(im f,T_d),

because pd H<=2. The source is nonzero by the terminal Ext diamond,
whereas the target is zero since im f is a submodule of a projective.
This proves assertion 1.

For evaluation, restrict to the right a-component. The map

    L tensor_k H e_a -> A e_a

identifies with f |-> f(z), which is injective because z generates H.
Its full kernel is therefore T_d^c for some c. Its source, considered
as a right module, is a direct sum of copies of H; its image is a right
ideal of A. The same argument forces c=0. Evaluation is A-bilinear,
so its image is the asserted two-sided trace ideal.

## Projective dimension on both sides

Choose a projective presentation P_1->P_0->H->0. Dualizing into A
gives an exact sequence of left modules

    0 -> L -> P_0^* -> P_1^* -> C -> 0,

where (-)^*=Hom_A(-,A), and C denotes the cokernel. Both middle
modules are projective. Thus L is a second syzygy and pd L<=2,
since the left global dimension is four.

The evaluation isomorphism now proves the two bounds on I:
as a right module it is a direct sum of copies of H, and as a left
module a direct sum of copies of L. Applying the long exact Ext
sequence to 0->I->A->A/I->0 gives the stated bounds for A/I.

## Radical image and square-zero multiplication

The module H has simple top T_a and Loewy length two, whereas P_a
has strictly greater Loewy length. The latter is part of the terminal
longer-projective setup. In particular H is not projective.

A map H->P_d cannot hit its top T_d. A map H->P_a hitting the top
would be surjective by Nakayama, and would split. A module with simple
top is indecomposable, so this would make H isomorphic to P_a, a
contradiction. Therefore every map H->A has image in J, proving I<=J.

An endomorphism of H is determined by its value on z, which belongs
to H e_a=kz. Hence End_A(H)=k. For h in H and f in L the formula

    u |-> h f(u)

defines an endomorphism of H with image in HJ, since f(H)<=J.
It cannot be a nonzero scalar endomorphism and is therefore zero.
It follows that HI=0. Finally

    f(H) I = f(HI)=0

for every f in L, so I^2=0.

## A generator controlled from both sides

Let R=e_d J e_d. Choose a product b of elements of R of maximal
length such that bz!=0, allowing b=e_d initially. Nilpotence of R
makes this possible, and Rbz=0. Left multiplication by b is a
nonzero right-module map H->P_d. Assertion 1 makes it injective.
Put z'=bz. Then z'A is isomorphic to H and z'J^2=0.

The loopless two-vertex quiver gives

    J^2 e_d = A(e_d J^2 e_d).

Indeed, every path of length at least two ending at d has its last two
arrows forming a return to d. Since e_d J^2 e_d<=R and Rz'=0,
this identity gives J^2z'=0.

Even without goodness there is a nonzero element annihilated by J^2
on both sides in e_d A e_a. To see this, let B=e_d A e_a and
R'=e_a J e_a. Choose i,j with i+j maximal and R^i B(R')^j!=0.
Every nonzero element of this space is killed by R on the left and
R' on the right. Alternating paths give J^2z=0=zJ^2. What goodness
adds is preservation of the isomorphism class of a specified H.

## The elementary tensor defect at a common generator

For any such common generator z, good or bad, put
K=Az, H=zA, r=dim zJ, s=dim Jz and t=dim JzJ. Socle support
makes r and s positive. The surjective bimodule map

    K tensor_k H -> AzA,       (uz) tensor (zv) |-> uzv

is well-defined. This is an external tensor map, not ordinary
multiplication of the displayed factors. All its vertex components
except the (a,d)-component are isomorphisms. Consequently its kernel is

    (S_a tensor_k T_d)^(sr-t).

If H is good, its source has right projective dimension at most two,
whereas its image is a right ideal of A. The injectivity mechanism
above makes sr-t=0. The same conclusion holds if K has left
projective dimension at most two, by the opposite argument using
pd S_a=3. Thus either good side forces the external tensor map to
be an isomorphism. This does not prove that the other side is good.

## Boundary of the reduction

A square-zero ideal of finite projective dimension on both sides does
not by this proof yield a finite-global-dimension quotient. In particular,
a theorem requiring an algebra section of A->A/I cannot be applied
without constructing that section. Nor does the theorem prove that H
is exceptional, or that its trace admits a complement as an algebra.

The structural consequence is useful on the good-ideal branch:
the one-sided cyclic module canonically determines a two-sided
square-zero ideal with controlled projective dimensions. The branch
with no good Loewy-two ideal remains present, including the possible
failure of the terminal Betti equality in the preceding note.

## Canonical implications

- Add the conditional trace theorem as Claim 60, independently useful
  from the incidence characterization of Claim 59.
- The search for a good cyclic ideal may be restricted to generators
  killed by J^2 on both sides without loss.
- Neither the conjecture nor good-ideal existence is resolved.
