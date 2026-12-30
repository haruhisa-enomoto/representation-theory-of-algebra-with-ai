# Sheared disks repair projective defect pairs

Date: 2026-10-24T06:26:55+09:00
Agent: /root/geometric_orientation (construction); /root (promotion)
Status: proved/agent; not independently audited or owner-checked.
The field is arbitrary. No universal stabilization bound is asserted.

## 1. A local constructive repair lemma

Let A carry a finite descending multiplicative filtration F, with
`F^0 A=A`, `F^1 A=rad A`, and B=gr_F A. Start with an actual exact
sequence of A-modules

    0 -> Q --d--> P --pi--> M -> 0,                (1)

where P,Q are finite projective modules carrying specified sums of
shifted canonical F-filtrations. Give M a finite compatible filtration.
Assume d is filtered and pi is strictly surjective. Define the two
possibly nonzero defects of its associated graded complex by

    H_1=ker(gr d),
    H_0=ker(gr pi)/im(gr d).

Suppose there are a finite canonically filtered projective A-module T,
two shifts u<v, and an actual A-map h:T->Q with these properties:

1. `h:T<u>->Q` is filtered, and gr h identifies `(gr T)<u>` with H_1;
2. the same composite `f=d h:T<v>->P` is filtered, and its associated
   graded map followed by the quotient identifies `(gr T)<v>` with H_0.

Then the stabilized complex

    0 -> T<u> --(h,-1)--> Q direct_sum T<v>
      --(d,f)--> P --pi--> M -> 0                 (2)

is filtered and strictly exact. It is isomorphic as an ordinary
augmented A-complex to (1) plus the contractible disk `T --(-1)--> T`.

Thus an actual delayed boundary, whose two adjacent defects are supplied
by the same projective with a positive weight gap, admits a finite repair
by one disk and one specified coordinate shear. The hypotheses are local
map conditions; they do not assume that all target resolutions terminate.

### Proof and neighboring chain equations

The identity from T<u> to T<v> is filtered because v>u. The chain
identities are exact before taking associated graded:

    (d,f)(h,-1)=d h-f=0,    pi(d,f)=0.

The A-linear automorphism

    V:Q direct_sum T -> Q direct_sum T,
    V(q,r)=(q+h r,r)

transforms the middle map to `(d,0)` and the preceding map to `(0,-1)`.
This proves the ordinary disk decomposition and exactness of (2).
The shear V need not be filtered; this is the relevant extra freedom.

The identity component of (h,-1) has strictly positive filtration gap
and vanishes on associated graded. Thus the first graded map is
`(gr h,0)`, which is injective by hypothesis 1. Hypothesis 2 says that
the image of `(gr d,gr f)` is exactly ker(gr pi). If

    (gr d)(q)+(gr f)(r)=0,

passing to H_0 forces r=0, since the induced gr f is an isomorphism.
Then q is in H_1=im(gr h). This proves exactness at the enlarged middle
term. The augmentation remains strictly surjective. Hence the entire
associated graded augmented complex is exact, proving strict exactness
of (2).

### Full rank witnesses

Write q=dim_k Q and s=dim_k T. Since d is injective,
`rank d=q`. Hypothesis 1 gives `rank(gr d)=q-s`. Hypothesis 2 adds s
independent columns modulo im(gr d), so

    rank(gr(d,f))=q=rank(d,f).

The first new graded map has rank s by hypothesis 1, equal to the full
source rank of (h,-1). Thus both neighboring differentials retain their
source ranks. More explicitly, choose a nonzero s-by-s minor of gr h,
choose q-s independent columns of gr d, and add columns of gr f whose
classes form a basis of H_0. Some q-by-q minor of this combined matrix
is nonzero. These are the full-rank source-minor witnesses used by the
finite weight criterion; the argument does not rely only on an Euler
dimension equality.

The same construction allows a finite direct sum of correction
projectives, each with its own positive gap v_j-u_j, provided their
initial h_j maps jointly identify the kernel and their initial d h_j
maps jointly identify the cokernel defect.

## 2. A projective Rees torsion block supplies the lemma constructively

Here is one sufficient way to obtain its actual maps. Form the Rees
complex of (1), with d injective and pi surjective, and let

    H=ker(pi_R)/im(d_R).

Suppose an explicit graded R-module isomorphism is supplied

    H ~= T_R<v>/t^a T_R<v>,    a=v-u>0,

where T_R is the Rees module of the projective T. Lift its projective
generator map to `f_R:T_R<v>->ker(pi_R)`. Multiplication by t^a makes
its image belong to im d_R, so injectivity of d_R uniquely defines

    h_R:T_R<u>->Q_R,    d_R h_R=t^a f_R.

Then the enlarged Rees complex has maps `(h_R,-t^a)` and `(d_R,f_R)`.
It is exact: f_R generates H, and a relation d_R q+f_R r=0 forces
r=t^a s, then q=-h_R s. The kernel is therefore exactly the image of
the first map. All terms and the augmented target are k[t]-free, so
reduction modulo t stays exact. At t=1 these are precisely the actual
maps in (2). This proves the required defect identifications and rank
witnesses rather than assuming them.

The condition is an R-module decomposition into truncated projectives,
not merely a k[t]-module Smith form or a bound on torsion length. The
latter forget the A-action and do not suffice for this construction.

## 3. One disk repairs the whole weight cone for a path algebra

Let A be the path algebra of

    0 --a--> 1 --b--> 2,

with compositions as products, and c=ba. Its basis consists of the
three idempotents and a,b,c. The algebra is hereditary. Its left
projectives have bases

    P_0=(e_0,a,c),    P_1=(e_1,b),    P_2=(e_2).

Use the fixed Peirce basis and assign positive integer weights

    w(a)=x,    w(b)=y,    w(c)=z.

All multiplicative filtration conditions reduce to

    z>=x+y.                                       (3)

The minimal source resolution of S_0 is

    0 -> P_1 --a--> P_0 -> S_0 -> 0,

where e_1 maps to a and b maps to c. Its two scalar nonzero columns
retain rank only when the source generator shift equals x and
`z=x+y`. Thus this minimal source complex has feasible strict weights
only on the boundary of (3).

Now take the following fixed stabilization and actual maps:

    0 -> P_2<x+y> --(b,-1)-->
      P_1<x> direct_sum P_2<z> --(a,c)-->
      P_0 -> S_0 -> 0.                            (4)

Here b denotes the map P_2->P_1 sending e_2 to b, and c denotes
P_2->P_0 sending e_2 to c. The equality a composed with this b-map
equals the c-map, so the neighboring chain equation in (4) holds.

Every map in (4) is filtered for every point of (3). At the first
differential, the b-component has weight x+y on both sides, while the
identity component has gap z-x-y. At the second differential, the
generator columns mapping to a and c have zero gaps; the b-vector of
P_1 has gap z-x-y.

For z>x+y, the associated graded maps have the following behavior:

- the first map sends e_2 to (b,0), so is injective of rank one;
- the second sends the two generators to a,c and sends b in P_1 to
  zero, so has rank two;
- these images give the entire radical of P_0.

The rank-two minor with rows a,c and columns the generators of
P_1<x>,P_2<z> is the identity matrix. The rank-one minor in the first
map uses row b of P_1<x> and the generator of P_2<x+y>; its entry is
one. The augmentation's top entry is one. These fixed minors survive
at every point of (3).

This is exactly the lemma with T=P_2, h=b, u=x+y and v=z. The two old
defects are copies of the projective simple P_2 in degrees x+y and z.
Over the old Rees algebra the middle homology is explicitly

    P_(2),R<z> / t^(z-x-y) P_(2),R<z>,

generated by the class of c. This is a truncated projective block in
the sense of Section 2.

If z=x+y, the identity component in the first map also survives.
The graded complex is still exact, but its disk is now contractible
and can be cancelled. Thus (4) is a successful fixed-coordinate
stabilized certificate over the entire multiplication cone (3), not
just at one chosen weight.

For the other simples, retain

    0 -> P_2<y> --b--> P_1 -> S_1 -> 0

and the projective simple S_2. They are strict throughout the cone.
Hence all its fibres have finite global dimension: one on the equality
wall and two in the strict interior. In the interior the stabilized
complex (4) is minimal, so the increase is genuine.

## 4. Why unmixed disks cannot do this

Suppose instead that disks are merely appended as block-diagonal direct
summands and that the term filtrations respect that original direct-sum
decomposition. Associated grading also respects the direct sum. Its
homology contains the old complex's graded homology as a direct
summand, so no old defect can be cancelled by such a disk.

Moreover, a filtered identity Q<u>->Q<v> is possible only for v>=u.
For v=u its associated graded is an isomorphism and the disk contributes
no homology. For v>u its associated graded is zero and contributes two
additional homology summands. Therefore unmixed disks never enlarge the
feasible weight set of the original complex.

The shear in Section 1 changes that conclusion because it introduces
the actual composite f=d h into the adjacent map. Its generic identity
component disappears at the special fibre, while its h-component and
the new f-column supply the missing adjacent ranks. Coordinate mixing,
not the number of formally appended disks, is the active operation.

## 5. Scope of the projective-defect condition

The five-dimensional cyclic source from Claim 83/85 illustrates why the
same argument is not automatic from ordinary finite global dimension.
With a,b of weight one and c=ba of weight three, its corresponding
defects are copies of S_0. That simple is not projective in the old
special fibre; its syzygies belong to the recorded infinite system.
Thus the projective correction T in the lemma is unavailable. Ordinary
finite pd_A S_0 does not make the required R-module torsion block a
truncation of a projective R-module.

Replacing a defect by a longer finite resolution would require actual
filtered maps whose associated graded complexes are exact. Finite
ordinary projective dimension of the defect is not that certificate;
the cyclic example forbids treating it as one. A separate weight change
repairs that example, but it is not a consequence of merely adjoining
more block-diagonal disks at its fixed singular filtration.

The lemma therefore provides a source-map operation that can enlarge a
feasible weight region, with a concrete entire-cone success. It does not
show that arbitrary rank walls admit projective defect pairings, or that
successive shears terminate for every finite-global-dimension algebra.

No computation or data output is used.

## Canonical implications

Claim 91 supplies an actual coordinate operation for the stabilization
criterion of Claim 87. Truncated projective Rees defects admit the
construction; their underlying k[t]-torsion decomposition alone does
not suffice. The path-algebra example certifies the whole multiplication
weight cone, while arbitrary availability and termination remain open.
