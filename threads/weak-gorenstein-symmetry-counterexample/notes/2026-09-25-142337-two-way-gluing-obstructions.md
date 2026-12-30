# Two-way gluing and two obstructions to weak Gorenstein asymmetry

Date: 2026-09-25T14:23:37+09:00
Agent: /root
Status: proved/agent
Scope: The two theorems below are construction obstructions. Neither settles
weak Gorenstein symmetry for arbitrary Artin algebras. Novelty is not certified.

## 1. Zero pairings and a semisimple connecting bimodule

Let C be a finite-dimensional split local algebra over a field k, with
nonzero Jacobson radical J and C/J=k. Let U=k^r, r>=1, be a left C-module
through C/J, and let V be a nonzero finite-dimensional right C-module.
Form the associative algebra

    A = [[C,U],[V,k]]

with the given module actions and with both off-diagonal products zero.
Thus U V=0 and V U=0; these are statements about the multiplication maps,
not assertions that the corresponding tensor products vanish.

**Theorem.** Every finitely generated semi-Gorenstein-projective A-module
on either side is projective. In particular A is weakly Gorenstein on both
sides.

Write e and f for the two diagonal idempotents. On either side,
semi-Gorenstein-projective means that all positive Ext groups into A vanish.

### 1.1. Right modules

As right A-modules,

    eA=(C,U),       fA=(V,k).
    rad(eA)=(J,U),  rad(fA)=(V,0).

All connecting-arrow maps on these radicals are zero: J U=0 by hypothesis,
and both connecting products vanish. Consequently every submodule of a
finite sum of these radicals splits as

    (X,0) direct-sum S_f^t,

where X is a right C-module and S_f=(0,k). In particular every first
syzygy has this form.

We first show that Ext_A^1(S_f,A) is nonzero. The projective-cover sequence is

    0 -> (V,0) -> fA -> S_f -> 0.

A map (V,0)->eA is a C-map V->C with image annihilating U on the left.
Since U is nonzero and C/J acts faithfully on it, that image lies in J.
A map (V,0)->fA is an arbitrary C-endomorphism of V. Also,

    dim Hom_A(fA,A)=dim Af=r+1,
    dim Hom_A(S_f,A)=r.

Here V!=0 excludes the scalar f component from the right socle. Therefore

    dim Ext_A^1(S_f,A)
      = dim Hom_C(V,J) + dim End_C(V) - 1 > 0.

Indeed V has a nonzero simple quotient, J has a nonzero simple submodule,
and C is split local, so Hom_C(V,J)!=0. The identity of V gives
dim End_C(V)>=1.

Suppose Y is right semi-Gorenstein-projective. Its syzygies and their
direct summands are semi-Gorenstein-projective, so the preceding calculation
excludes S_f from every positive syzygy. Hence Omega Y=(X,0).
The projective cover of (X,0) has kernel

    (Omega_C X,0) direct-sum S_f^(r dim_k top_C X).

If X!=0 this again has S_f as a summand, a contradiction. Thus Omega Y=0,
and Y is projective.

### 1.2. Left modules

Let X be left semi-Gorenstein-projective, with minimal projective resolution
having terms

    P_i=(Ae)^(a_i) direct-sum (Af)^(b_i).

Write the differential d_i:P_i->P_(i-1) in blocks. Its Ae-to-Ae block
D_i has entries in J; its Af-to-Af block is zero. Write F_i for its
Ae-to-Af block, whose entries lie in U. The other block has entries in V.

Apply Hom_A(-,Af). Its term in degree i is U^(a_i) direct-sum k^(b_i).
The differential has only one possibly nonzero block,

    k^(b_(i-1)) -> U^(a_i),

induced by F_i. The other blocks vanish because J U=0 and V U=0.
Exactness in positive degrees makes this block surjective for i>=1 and
injective for i>=2. In particular,

    b_(i-1)=r a_i,                    i>=2.                 (1)

Now take the e component of the original resolution:

    eP_i=C^(a_i) direct-sum U^(b_i).

The differential kills the entire second summand because U V=0.
Its component from C^(a_i) to U^(b_(i-1)) factors through the top
k^(a_i). Exactness forces its image to contain all of U^(b_(i-1)),
since that summand is killed by the next differential. Thus

    r b_(i-1)<=a_i,                   i>=2.                 (2)

If r>=2, (1)--(2) force a_i=0 for i>=2 and b_i=0 for i>=1.
The projective dimension of X is at most one.

Suppose r=1. The scalar matrix describing F_i on the top is square and
invertible for every i>=2: it is the transpose of the invertible block
in Hom_A(-,Af), after identifying U with k. For the image of d_i to contain
the pure summand U^(b_(i-1)), the kernel of D_i must surject onto
C^(a_i)/J C^(a_i). Nakayama's lemma gives ker D_i=C^(a_i), so D_i=0.

At every degree i>=2, the kernel on the e component therefore contains
J^(a_i) direct-sum U^(b_i), whereas the following image has zero
C component because D_(i+1)=0. Exactness gives J^(a_i)=0.
Since J!=0, again a_i=0 for i>=2 and b_i=0 for i>=1.

In either case pd_A X<=1. Its projective-cover sequence splits because
its kernel is projective and Ext_A^1(X,A)=0. Thus X is projective,
proving the theorem.

### 1.3. Scope of the obstruction

The theorem allows arbitrary Loewy length for C and arbitrary dimension,
projective dimension, and syzygy growth for V. It applies after passing to
the opposite algebra if the other connecting bimodule is semisimple.

The condition J!=0 matters: C=k and U=V=k give the self-injective
two-cycle algebra with radical square zero, whose simples are
nonprojective Gorenstein-projective modules. The conclusion of
semi-Gorenstein-projective freeness would be false there.

This theorem is outside the projective-bridge, zero-tensor hypotheses
of Gao--Zhang--Zhu, arXiv:2512.16072v1, Theorem 5.1
(source/2025GZZ.tex, introductory statement at lines 390--395).
Its proof above is independent of that theorem.

## 2. Factoring a Ringel--Zhang generator does not separate the sides

Let k be a field and q in k have infinite multiplicative order. Define
A(q) by vertices e,f, loops x,y at e, arrows a:e->f and b:f->e, and relations

    x^2=y^2=0,     xy+q yx=0,
    ya=0,         by=bx,
    xab=abx,      ba=0.

Path products are written in traversal order. Put

    z=ab,    u=yx,    w=zx,    c=xa,    d=bx=by.

**Theorem.** A(q) has dimension eleven and is neither left nor right
weakly Gorenstein.

This is a two-way construction with nonzero connecting products. It does
not satisfy the zero-pairing hypothesis of Section 1.

### 2.1. The algebra and its projectives

The e corner is the Ringel--Zhang algebra

    C=k<x,y,z>/(x^2,y^2,z^2,yz,xy+q yx,xz-zx,zy-zx),

with basis e,x,y,z,u,w. The remaining corners have bases

    eAf: a,c;       fAe: b,d;       fAf: f.

Besides the C products and the unit actions, the nonzero radical actions
and connecting products are

    xa=c,       bx=by=d,
    ab=z,       cb=ad=w.

All other products involving these bridges and radical basis elements
are zero. This table is associative: C acts on the two bridge spaces as
stated, their product into C has image span(z,w), that image annihilates
both bridges, and the reverse connecting product is zero. It defines an
eleven-dimensional algebra satisfying the presentation. Conversely the
presentation reduces every path to the listed eleven elements. This proves
the dimension and the corner descriptions.

The left projective Ae and right projective eA both have dimension eight.
For scalars alpha,gamma put

    h(alpha,gamma)=x-alpha y-gamma z.

Left multiplication by h on eA has rank four for every alpha,gamma.
On C its image has the independent generators h,u,w, and on eAf it has
image kc. Right multiplication by h on Ae has rank four whenever alpha!=1.
On C its image has dimension three in that case, and on fAe its image is kd.

The identities

    h(q alpha, gamma/(alpha-1)) h(alpha,gamma)=0     (alpha!=1),

    h(alpha,gamma) h(alpha/q, gamma*(alpha/q-1))=0

follow directly from the multiplication table.

### 2.2. A left module with all positive regular Ext zero

Let

    L=Ae / Ae h(q,0).

Its minimal projective resolution uses Ae in every degree; its consecutive
differentials are right multiplication by

    h(q,0), h(q^2,0), h(q^3,0), ...

The displayed product identity makes this a complex. Each differential
has rank four, and each projective has dimension eight, so it is exact.
Applying Hom_A(-,A) gives the corresponding complex of eA with left
multiplication by the same elements. Those maps also have rank four,
so Ext_A^i(L,A)=0 for every i>0.

Every map L->A is determined by an element r of eA satisfying h(q,0)r=0.
The multiplication table gives

    {r in eA : h(q,0)r=0}=span(x-y,u,w,c).

Both z and b annihilate every element of this space on the left.
Their classes in L are nonzero. In particular L is not torsionless and
therefore is not Gorenstein-projective. This proves failure on the left.

### 2.3. A right module with all positive regular Ext zero

Set alpha_0=q^(-1), gamma_0=1, and define

    alpha_(i+1)=alpha_i/q,
    gamma_(i+1)=gamma_i*(alpha_i/q-1).

Let

    R=eA / h(alpha_0,gamma_0)eA.

Its minimal projective resolution uses eA in every degree, with left
multiplication by h(alpha_i,gamma_i). All these maps have rank four and
successive products vanish. The dual maps on Ae have rank four because
alpha_i!=1 for every i>=0. Hence

    Ext_(A^op)^i(R,A)=0                  for every i>0.       (3)

We compute the bidual to show that R is not Gorenstein-projective.
Put eta=(1-q^(-1))^(-1). The regular dual R*=Hom_(A^op)(R,A) is the
left annihilator of h(q^(-1),1) in Ae, with basis

    l=x-y+eta z,       u,       w,       d.

Its nonzero radical actions are

    yl=u,       xl=q u+eta w,       ad=w.

In particular bl=zl=0, and the other radical actions on u,w,d vanish.

A left A-map R*->A is determined by the images r of l and s of d.
The displayed actions force, and are satisfied by, exactly the choices

    s=t d,
    r=p(x-y)+eta t z+v u+v' w+j c,

where p,t,v,v',j are arbitrary scalars in k. For example cd=0 first
forces s into kd; bl=0 then removes the constant term of r and makes
its x and y coefficients opposite; xl-qyl=eta ad fixes its z
coefficient and removes its a coefficient. The remaining radical
relations impose no further restrictions.

Thus dim R**=5, whereas dim R=4. The module R is not reflexive.
Together with (3), this proves failure on the right and completes
the theorem.

## 3. What remains

The first theorem excludes zero-product two-way gluing with a semisimple
bridge over any nonsemisimple split local corner. The second theorem shows
that a particular nonzero pairing preserves defects on both sides:
factoring the Ringel--Zhang generator z through a new vertex does not
repair one side.

The remaining construction problem is to certify weak Gorensteinness on
one side while retaining a non-Gorenstein semi-Gorenstein-projective module
on the other. Both nonsemisimple bridges, more general nonzero pairings,
and other local corners remain available.

Exploratory QPA calculations motivated the second proof but are not its
evidence for infinitely many degrees. The all-degree statements follow
from the explicit recurrence and constant ranks above. Other parameter
probes and an interrupted injective-syzygy decomposition probe of
fifteen-dimensional endomorphism algebras remain disposable scratch;
they establish neither a finite certificate nor a family-wide exclusion.

## Canonical implications

- Add the zero-pairing semisimple-bridge exclusion to the claim catalog.
- Add the eleven-dimensional all-field, infinite-order family as a
  two-way construction that fails weak Gorensteinness on both sides.
- Weak Gorenstein symmetry itself remains open. The campaign goal remains
  active.

