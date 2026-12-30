# Preinjective left columns require an intermediate reverse rank

Correction (2026-10-15T08:18:11+09:00): [DB handedness and replacement arguments](2026-10-15-081811-correct-dual-dimension-vectors-and-retain-column-exclusions.md) correct the dual dimension vectors used below. The historical argument is retained here.

Date: 2026-10-15T07:37:45+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: the higher left Kronecker preinjective factors below when the right
reverse-arrow action is zero or injective. The intermediate-rank case
remains open; no GSC counterexample is constructed.

## 1. Data and conclusion

Over any field k use traversal-order paths. Put

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1), B=S/(a_1b).

For ell>=2 let L be the LEFT preinjective of dimension (ell,ell+1):

    U=e_0L=span(w_0,...,w_(ell-1)),
    V=e_1L=span(v_0,...,v_ell),
    A_0v_i=w_i (i<ell), A_0v_ell=0,
    A_1v_0=0, A_1v_i=w_(i-1) (i>0), bU=0.

Let N be a finite right B-module and h:M->S any crossed map with
image k a_1b and actual kernel K=L tensor_k N. Form E=(M->S)
and A=[[S,S],[M,S]] with its actual h-pairings.

If b:Ne_1->Ne_0 is zero OR injective, A satisfies GSC. If Ne_1 is
nonzero, both regular injective dimensions are infinite. All compatible
primitive lifts are included. In particular a nonzero bx is permitted
when Nb=0: it can lie in ker(A_1) tensor soc(N)e_0.

The ordinary dimension is 22+(2ell+1)dim N. Write

    r=dim Ne_0, s=dim Ne_1, n=r+s, u=ell, v=ell+1.

When s=0 the primitive dg corner e_1Ee_1 is k, so claim93 gives
symmetric dual perfection. We assume s>0 below and use claim88 to
transfer both dg perfection tests to ordinary regular dimensions.
The first left preinjective (1,2) is already covered, for every right
action, by claim122.

We use finite minimal cell models and the two-row cell filtration
as in the
[preprojective-left argument](2026-10-15-072355-all-right-actions-on-preprojective-left-columns.md).
The rows are B and K, the first differential comes from radical
degree-zero coefficients, and the only possible later differential
goes from B to K two cell degrees later. On right models K-row
cohomology is a sum of N; on left models it is a sum of L.

## 2. The bottom right model and its ordinary cokernel

Suppose DE is right-perfect. Its highest cell degree is one, with
only e_0E cells, since soc(_B K) is supported at 0. At a lowest
degree g<0, all cells must be e_1E, say p copies. Let q count
the e_0E cells in degree g+1.

The bottom K-map, after removing the factor N, is

    F=A_0 tensor X + A_1 tensor Y:
      V tensor k^p -> U tensor k^q.

Vanishing in the two lowest total degrees makes F an isomorphism:
the target U is left socle and receives no earlier second differential.
Thus vp=uq and

    p=ell kappa, q=(ell+1)kappa, kappa>0.                (1)

Applying F to v_0 and v_ell shows that X,Y:k^p->k^q are injective.
Surjectivity of F shows im X+im Y=k^q.

The B-row map (e_1B)^p->(e_0B)^q is injective: at vertex 0 it is X,
on the b-paths, and at vertex 1 it is the pair X,Y. Denote its cokernel
by C. It has dimension vector

    (2q-p,2q-p)=((ell+2)kappa,(ell+2)kappa).

The map Cb has rank q-p=kappa. Its entire vertex-1 space belongs to
rad C, and its right socle at 1 has dimension (ell+1)kappa.

Every map from C to a projective right B-module kills rad C.
Indeed a map from its cover (e_0B)^q to e_0B consists of a scalar
top part and an a_0b part. Descending to C requires the scalar part
to kill im X and im Y, hence to vanish. Its image is therefore
semisimple at 0. A map to e_1B has image in kb, also semisimple at 0.
These statements apply to arbitrary projective multiplicities.

Consequently rad C survives to the kernel of the next B-row map.
If Nb=0, the further differential into a sum of N kills its nonzero
b-image: d_2(cb)=d_2(c)b=0. If b is injective on N, it instead kills
the nonzero L_1-socle of C, since Hom_B(L_1,N)=0. Neither class can
be an incoming B-row boundary. If g<=-2, it would survive in the
negative cohomology degree g+1. Thus, in either case, g>=-1.

## 3. The right dimension identity

The possible model has the form

    degree -1: (e_1E)^p;
    degree  0: (e_0E)^q direct_sum (e_1E)^h;
    degree  1: (e_0E)^z,

with (1), allowing p=q=0. The highest top multiplicity is z=un.
The middle K-map from V^h to U^z is injective. Its cokernel is N^d,
where d=uz-vh>=0. Since the bottom B-row map is injective, there
is no second differential entering this terminal K-row. Hence

    N^d embeds in DB.                                   (2)

The final B-row cokernel is DK, of dimension vector (un,vn).
Its preceding map therefore has ranks z and (ell-1)n at the two
vertices. The middle B-row cohomology has vector

    (2q-p+h-z, 2q-p+h-(ell-1)n).

Since DB has vector (3,3), its filtration with submodule (2) gives

    3=rd+2q-p+h-ell n,
    3=sd+2q-p+h-(ell-1)n.

In particular

    (r-s)d=n.                                           (3)

If Nb=0, the L_1-socle of N has multiplicity s, so (2) implies sd<=1.
Equation (3) makes d>0; thus s=d=1, when it says r-1=r+1.
This is impossible.

If b is injective, put t=r-s>=0 and sigma=dim soc(N)e_0.
The relation a_1b=0 makes a_1 act by zero, and a_0 induces
a map Ne_0/Nb->Ne_1. Thus

    sigma=s+dim ker(a_0:Ne_0/Nb->Ne_1) >= t.

The embedding (2) implies sigma d<=1. Equation (3) then forces
n=td<=sigma d<=1, impossible because s>0 and b is injective.
The right dual is therefore nonperfect in both cases.

## 4. The left dual when Nb=0

If soc(N) meets vertex 0 as well as vertex 1, the opposite version
of claim89 would make a perfect left DE isomorphic to E[-1].
It would identify DB with K as left modules. This is impossible:
soc(DB) contains L_1, whereas soc(K) is supported only at 0.

Suppose soc(N) is supported only at 1. A lowest negative-degree
left cell must be Ee_0. Its B-row kernel contains

    R^p, R=rad(B e_0)=span(b,a_0b).

Every vertex-1 vector in that kernel is annihilated by a_1.
Its image under a further differential to L^d therefore lies in
ker(A_1) tensor k^d, which has dimension d, whereas (L^d)e_1
has dimension (ell+1)d. If the lowest cell degree were <=-2,
this differential would have to exhaust its target to remove
negative cohomology. That forces d=0 and leaves the bottom kernel.
Thus the lowest degree is at least -1.

The only possible three-degree shape is

    degree -1: (Ee_0)^p;
    degree  0: (Ee_0)^h direct_sum (Ee_1)^q;
    degree  1: (Ee_1)^z,       z=(2ell+1)s.              (4)

The bottom K-map is an isomorphism from (Ne_0)^p to (Ne_1)^q;
the remaining K-map (Ne_0)^h->(Ne_1)^z is injective.
The terminal K-row cohomology is L^d with

    d=sz-rh.                                            (5)

First take r=0. Then d=sz=(2ell+1)s^2. The image entering L^d
can remove at most d dimensions at vertex 1, by the kernel-of-A_1
observation above. Its quotient embeds in the left DB, whose
vertex-1 dimension is two. This would require ell d<=2, contrary
to ell>=2 and s>0.

Now take r>0. Injectivity on K makes the scalar arrow matrices
of each relevant B-map jointly injective. The bottom B-row kernel
is exactly R^p, and the final B-map has rank h at vertex 0 and
zero at vertex 1. Its cokernel is DK, with left vector
((2ell+1)r,(2ell+1)s). Hence

    h=(2ell+1)(2s-r),
    d=(2ell+1)(r-s)^2.                                  (6)

The further differential injects R^p into L^d to remove degree -1.
Every map R->L has image in span(v_0,w_0), so p<=d.
The quotient retains at least ell d-p copies of L_0 in its socle.
Since it embeds in the left DB,

    (ell-1)d <= ell d-p <= 1.                            (7)

If r!=s, (6) contradicts (7). If r=s, then d=0, p=q=0,
and H^0 would identify DB with the B-map kernel R^h, whose socle
has no L_1. This is again impossible. Left nonperfection follows.

## 5. The left dual when b is injective

The right socle of N is supported only at 0. Write W=Ne_1,
V_0=Nb, T=Ne_0/V_0 and t=r-s. If t=0, right multiplication by b
identifies e_1Ee_1 with e_1Ee_0 as left dg modules. Claim93 gives
symmetric dual perfection, and Section 3 excludes both.

Let t>0. The same bottom-socle argument as in Section 4 of the
preceding preprojective note gives a hypothetical left model

    (Ee_1)^a in degree -1,
    (Ee_0)^a direct_sum (Ee_1)^h in degree 0,
    (Ee_0)^z in degree 1,       z>0.

For a>0, the socle cancellation also forces soc(N)=V_0, so
a_0:T->W is injective and t<=s. On K-row cohomology the remaining
map is an injection T^a direct_sum W^h->V_0^z. Factoring its scalar
W^h part gives a<=z-h. Its terminal multiplicity and socle bound are

    d=rz-ta-sh,       ell d-a<=1.

If a=0, then h<=z and d>=tz, a contradiction.
If a>0, then d>=tz+(s-t)a>=tz and

    ell d-a >= (ell t-1)z.

Here z is the top multiplicity of DK and is at least (2ell+1)s>=5.
Thus the last expression exceeds one. This completes the opposite
nonperfection proof and the theorem.

## 6. What remains and exploratory scope

A higher preinjective factor can only supply an asymmetric finite side
if b:Ne_1->Ne_0 is both nonzero and noninjective. In particular,
a nonzero primitive bx with Nb=0 is insufficient. Changing Nb to an
injective map is insufficient as well. Any remaining N has socle at
both vertices, so claim89 already supplies the LEFT-dual obstruction;
the unresolved requirement is RIGHT dual perfection.

There is a concrete coefficient in this remaining range. For ell=2,
let C be the cokernel of the injective B-map

    (e_1B)^2 -> (e_0B)^3,

whose columns are (a_0,a_1,0) and (0,a_0,a_1). Thus C has
projective dimension one, vector (4,4), and b-rank one. Taking
N=C direct_sum L_0 gives vector (5,4), b-rank one, and right socle
at both vertices. The dg Euler matrix is

    [ -8  -6 ]
    [ -14 -11 ],

with determinant four and equal integral row and column lattices.
Indeed its inverse times its transpose is

    [  13   22 ]
    [ -16  -27 ].

This numerical condition supplies no finite dual. It only prevents
an immediate integral-lattice exclusion of the 67-dimensional context.
An active bx along the added L_0 is compatible with the crossed
identity because ker A_1 is nonzero.

The six dimension-37 zero-b inputs with right preprojective coefficient
in higher_injective_left.py completed both injective prefixes through
degree four over GF(5), with no complete finite side. The active
semisimple-right variant in injective_semisimple_reverse.py completed
only its first right injective through degree six; it was stopped in
the second injective calculation after the uniform proof closed the
family. Both scripts and outputs are disposable scratch under
2026-10-15-projective-preinjective. Engine qpa-rust 0.2.1, preflight
passed. The stopped handle returned exit 143. These prefixes are
not proofs of the infinite conclusions. No data/ files were produced.

## Canonical implications

Record the all-field zero-or-injective reverse-action exclusion for
higher preinjective left coefficients. Retain claim122, which covers
the first preinjective with every right action, and claim126, which
covers preprojective left factors. Update the remaining frontier to
intermediate reverse rank or different coupled left coefficients,
pairings, bases and amplitudes. The counterexample goal remains open.
