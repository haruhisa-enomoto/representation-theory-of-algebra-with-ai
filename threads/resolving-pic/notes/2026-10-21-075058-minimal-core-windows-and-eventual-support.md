# Minimal core windows and eventual support

Date: 2026-10-21T07:50:58+09:00
Agent: `/root/ar_boundary`.
Status: `proved/agent`; not independently audited or owner-checked.
Scope: finite complete hereditary cotorsion pairs over arbitrary Artin
algebras. The eventual-periodicity statement additionally assumes that
the resolving class has finitely many indecomposable objects.

Provenance: the minimal-envelope decomposition, projective-resolution
interpretation and Boolean transition argument were constructed by
`/root/ar_boundary`. `/root` suggested recording the reduction to the
smallest projective-dimension bound for each support. The [bounded-dimension core-summand theorem](2026-10-21-073830-core-summand-periodic-lifts-with-bounded-projective-dimension.md)
is an established input. No independent audit, computational search, QPA
operation or data output is involved.

This note reduces the choices in claim 41 to an exact support-window
condition. It does not prove that a successful support always exists.
The [four-cycle witness](2026-10-21-075058-four-cycle-canonical-failure-and-finite-support-gluing.md)
constructed by `/root/tensor_goodness` is separate evidence; it is not
independently checked or reproduced here.

## 1. Minimal envelopes and their dual projective covers

Let (C,V) be a complete hereditary cotorsion pair in mod A, with
core add T. Take T basic and write its indecomposable summands as
T_1,...,T_t. Let M in C be the finite simple-envelope module used
in claim 41, and put

    B=End_A(T)^op,       N=Hom_A(M,T).

The arguments about envelopes below apply to any finite M in C.
Fix a minimal core coresolution

    0 -> M_j --i_j--> I_j -> M_(j+1) -> 0,
    M_0=M, I_j in add T, M_j in C.                       (1)

Here minimal means that i_j is a left minimal add T-approximation.
Such sequences exist. Indeed any core embedding with cokernel in C
is a left add T-approximation, by Ext_A^1(C,T)=0. Minimalizing it
does not lose the embedding or the condition on its cokernel.
Here are details that will also be useful below.

Let f:X->I be a left add T-approximation with I in add T. If an
endomorphism u of I satisfies uf=f and is not invertible, Fitting
decomposition gives I=I_inv direct-sum I_nil, with u invertible on
the first summand and nilpotent on the second. The component of f
in I_nil is zero, since it equals all its successive images under
the nilpotent part of u. Remove that unused summand. Iterating
terminates because the target has finite length. The result is a
minimal left approximation f_min, and, up to an isomorphism of
targets,

    f=(f_min,0):X -> I_min direct-sum J.                 (2)

If f is monic, so is f_min. If coker f belongs to C, then
coker f_min belongs to C because

    coker f ~= coker f_min direct-sum J

and C is summand-closed. Minimal left approximations are unique up
to isomorphism: factorizations between any two give endomorphisms
fixing the respective approximations, hence invertible ones.

Applying Hom_A(-,T) to (1) gives

    0 -> Hom_A(M_(j+1),T) -> Hom_A(I_j,T)
                                  -> Hom_A(M_j,T) -> 0.              (3)

The last map is a projective cover of right B-modules. It is onto
by the approximation property. Minimality follows by duality on
add T: an endomorphism of the projective Hom_A(I_j,T) fixing this
epimorphism corresponds to an endomorphism of I_j fixing i_j.
The latter is invertible. Thus (3) splices into the minimal right
B-projective resolution of N. In particular,

    Hom_A(M_j,T) ~= Omega_(B^op)^j N,
    P_j=Hom_A(I_j,T).                                   (4)

The core type T_a occurs in I_j exactly when the corresponding
indecomposable projective Hom_A(T_a,T) occurs in P_j.

Direct sums of minimal core envelopes are minimal. One way to see
this without making choices of matrices is to apply Hom_A(-,T):
direct sums of projective covers are projective covers, and the
duality on add T reflects the required minimality. Consequently
the minimal cosyzygy operation M_j->M_(j+1) is additive on objects,
up to isomorphism.

## 2. Arbitrary choices add only core summands

Consider any successive core-envelope sequences

    0 -> X_j -> E_j -> X_(j+1) -> 0,
    X_0=M, E_j in add T, X_j in C.                      (5)

They need not be minimal. There are objects J_j in add T, with
J_0=0, such that

    X_j ~= M_j direct-sum J_j,
    E_j ~= I_j direct-sum J_j direct-sum J_(j+1).        (6)

To prove this, assume the first formula at stage j. The minimal
core envelope of M_j direct-sum J_j is i_j direct-sum id_(J_j).
Its target is I_j direct-sum J_j, and its cokernel is M_(j+1).
Apply the decomposition (2) to the envelope in (5). Its unused
target summand, called J_(j+1), is added unchanged to the cokernel.
This proves both formulas in (6) inductively.

Formula (6) is an object-level statement; no functorial choice of
minimal envelopes is required. It says in particular that every
I_j is a summand of every possible j-th middle term E_j, even
after earlier nonminimal choices.

For a summand T_e of T define

    supp(I_j)={a:T_a is a summand of I_j},
    supp(e)={a:T_a is a summand of T_e}.

**Window criterion.** For fixed r>=0 and L>=1, there exists a
sequence (5) whose middle terms E_r,...,E_(r+L-1) all belong to
add T_e if and only if

    union_(j=r)^(r+L-1) supp(I_j) contained in supp(e).   (7)

The forward implication follows from (6). For the reverse
implication take the minimal sequence (1) throughout. Thus neither
nonminimal choices before a block nor choices within it can avoid
a vertex forced by its consecutive minimal terms.

The zero-support convention in claim 41 is consistent with (7).
If I_r=0, the embedding M_r->I_r forces M_r=0, and every later
minimal term vanishes. Conversely a zero tail clearly admits zero
support. Arbitrary nonminimal core summands cannot make a nonzero
minimal tail vanish.

## 3. The smallest bound for a fixed support suffices

Fix a finite extension-and-summand generator G_V of V. For each
nonzero support e set

    R_e=End_A(T_e)^op,
    d_e=pd_(R_e) Hom_A(T_e,G_V),                         (8)

allowing infinity. Exactness of Hom_A(T_e,-) on V and preservation
of projective-dimension bounds under extensions and summands show
that d_e is the least uniform bound on the projective dimensions
of Hom_A(T_e,V), for V in V.

If d_e is infinite, this support cannot meet claim 41. If it is
finite, claim 41 can be applied using this support and some d,r
if and only if there is an r>=0 with

    union_(j=r)^(r+d_e+1) supp(I_j) contained in supp(e). (9)

Indeed any allowed d satisfies d>=d_e. Its required block has
length d+2; retaining the first d_e+2 terms gives (9). Conversely
(9) supplies the block for d=d_e. It is therefore never helpful
to increase the projective-dimension bound while keeping the same
support. If only an upper bound D>=d_e has been certified, a block
of length D+2 is sufficient, but failure to find that longer block
does not rule out a shorter one for the exact value d_e.

Thus the full support-and-block problem is exactly the conjunction
of finite projective dimension in (8) and the consecutive support
test (9), with the zero-tail case treated separately.

## 4. Minimal eventual support

Define

    E_infinity={a:T_a occurs in I_j for infinitely many j}.

There is an r_0 such that supp(I_j) is contained in E_infinity for
every j>=r_0. This uses only the finiteness of the core types:
take r_0 beyond the last occurrence of each type occurring finitely
often. Moreover any support containing the entire tail after some
stage must contain E_infinity. Thus E_infinity is the unique smallest
support for a whole infinite tail, and it can equally be read from
the minimal projective resolution (4).

If E_infinity is empty, the minimal resolution terminates and
M_r=0 for some r, so zero support applies. If it is nonempty and

    pd_(End_A(T_Einfinity)^op)
        Hom_A(T_Einfinity,G_V) < infinity,              (10)

then claim 41 applies: take a sufficiently late window, all of
whose terms are supported there, of whatever finite length the
bound in (10) requires.

There is no converse asserted here. Claim 41 asks only for one
finite window, and a type recurring infinitely often may be absent
through that window. Nor is projective dimension under restriction
to different corners assumed monotone; enlarging a support changes
both the algebra and the modules in (8). Failure of (10) alone does
not refute the existence of another successful support and window.

## 5. Finite type makes the support test eventually periodic

Assume now that C has finitely many indecomposable objects
X_1,...,X_m. For each a choose its minimal core envelope

    0 -> X_a -> I(X_a) -> Z(X_a) -> 0.

Record two finite sets:

    sigma(a)={b:X_b is a summand of Z(X_a)},
    rho(a)={c:T_c is a summand of I(X_a)}.

If S_j is the set of indecomposable types occurring in M_j, then
additivity of minimal envelopes and cosyzygies gives exactly

    S_(j+1)=union_(a in S_j) sigma(a),
    supp(I_j)=union_(a in S_j) rho(a).                  (11)

Multiplicities may grow; they do not affect these equalities.
The first operation is a deterministic map on the finite set of
subsets of {1,...,m}. Consequently there are integers a>=0 and
p>=1, with a+p<=2^m, such that

    S_(j+p)=S_j,        supp(I_(j+p))=supp(I_j)
    for every j>=a.                                    (12)

For any fixed finite window length L, it is enough to test starts

    0<=r<a+p.

Every later start has the same window as a congruent start in the
periodic portion. The entries needed to perform these tests extend
only through degree a+p+L-2. In particular, after certifying the
exact finite d_e, condition (9) becomes a finite test. Every window
of length at least p beginning in the periodic portion contains
all of E_infinity, although shorter windows can contain less.

This describes exactly what a finite-state search would certify.
Given the minimal-envelope data for all X_a, the actual initial
support of M, and certificates deciding each relevant d_e as a
finite value or infinity, the finitely many support windows decide
availability of claim 41 for this fixed pair. A certified successful
window is sufficient even without resolving other supports.

No general decision procedure for the projective-dimension problem
in (8) is supplied here. A finite truncation of a projective
resolution that has not terminated is not a certificate of infinite
projective dimension. Likewise, an unsuccessful search using a
nonminimal upper bound does not exclude a smaller successful bound.
The Boolean transition argument resolves the envelope-choice and
late-start issues, not those separate homological certification issues.


## Canonical implications

Claim 41's sufficient criterion can be tested using the minimal core
coresolution and the least projective-dimension bound for each support.
Nonminimal envelopes cannot bypass a forced core type. In finite type,
the support sequence is eventually periodic, so the window search is
finite once the relevant dimension values have been certified. This is
not a general decision procedure for projective dimension.
