# Exterior covers and unbounded compatible rigid syzygies

Date: 2026-09-09T18:19:02+09:00
Agent: /root/fresh_arc_route; independent audit by /root/fresh_gsc_route and /root
Status: proved/agent; a countertest of finite-rigidity reductions, not a Tachikawa counterexample

The question tested is whether self-orthogonality can first be reduced to compatible rigidity of many syzygies, and then to repetition by bounding the number of rigid summands or their automorphism orbits. The first reduction is valid for symmetric algebras. The proposed rigid bounds fail, even over a fixed symmetric algebra with three simple modules. All calculations below are symbolic over the stated fields; no module census is involved.

## 1. What a hypothetical self-orthogonal module would supply

Let C be a finite-dimensional symmetric algebra and X a nonprojective indecomposable finite module with Ext_C^{>0}(X,X)=0. Define Tate Ext by

    hatExt_C^t(U,V)=stableHom_C(U,Omega^(-t)V).

Symmetric Tate duality is D hatExt^t(X,X)=hatExt^(-t-1)(X,X). Therefore the only possible nonzero self-Tate degrees of X are 0 and -1. Both are nonzero, since stableEnd_C(X) contains the nonzero identity.

For q>=1 put ell=q+2. Syzygy invariance gives

    Ext_C^i(Omega^(ell a)X,Omega^(ell b)X)
      = hatExt_C^(i+ell(a-b))(X,X),  i>0.            (1)

When 1<=i<=q, the exponent in (1) is never 0 or -1. Hence every finite sum of these spaced syzygies is q-rigid, meaning that its self-Ext vanishes in degrees 1 through q. The syzygies are pairwise nonisomorphic: a repeat would make X periodic in the stable category and yield a nonzero positive self-Ext from its stable identity. Minimal syzygies have no projective summands and remain indecomposable.

Thus a hypothetical X supplies arbitrarily many compatible q-rigid indecomposables for every q, over the same C. The examples below show that fixing q alone does not turn this observation into a contradiction. They do not disprove a further condition in which the necessary cutoff q depends on the algebra.

## 2. A symmetric cover of an exterior algebra

Fix m>=3, with m odd unless char(k)=2. Let

    E=Lambda_k(x_1,...,x_m),
    x_i²=0, x_i x_j+x_j x_i=0,

with its ordinary degree grading, then reduce degrees modulo m. Define the finite-dimensional algebra B=B_m by matrix blocks

    e_j B e_i = E_(j-i mod m),     i,j in Z/mZ,     (2)

and matrix multiplication using multiplication in E. Here the degree-zero residue part is E_0 direct_sum E_m; all other residue parts are their corresponding ordinary degree pieces. In quiver language there are m vertices and m arrows x_(a,i):i -> i+1 at each vertex, with the exterior quadratic relations on every composable pair. All longer relations follow from these exterior relations.

B has dimension m 2^m, semisimple quotient k^m, and Loewy length m+1. It has a positive grading by ordinary path length, with degree-zero part k^m. Each projective Be_i has dimension 2^m.

Let omega=x_1 ... x_m. Define lambda:B->k to be the sum, over diagonal blocks, of the coefficient of omega. This is a symmetrizing trace. Indeed a nonzero trace pairing between homogeneous exterior monomials has total ordinary degree m. If their degrees are r and s, then

    xy=(-1)^(rs) yx,   r+s=m.

For odd m, rs=r(m-r) is even. In characteristic two there is no sign restriction. The matrix factors occupy reverse corners whenever a product contributes to the trace, so lambda(xy)=lambda(yx). A monomial supported on a subset I pairs nontrivially with the monomial on its complement in the reverse corner; these pairings are permutation matrices with entries +1 or -1. Hence lambda is nondegenerate. This verifies symmetry explicitly, without assuming symmetry passes automatically to a graded cover.

For m=3 the algebra has dimension 24, three simple modules, and nine arrows. It is symmetric over every field, including characteristics two and three.

## 3. An exact lifted resolution in every characteristic

Let S_0 be the simple at vertex zero. Its minimal projective resolution has

    P_n=(Be_(n mod m))^(c_n),
    c_n=binomial(n+m-1,m-1),     n>=0.              (3)

Here is an explicit exactness proof. First work over E. Index the free generators of C_n=E^(c_n) by alpha in N^m with |alpha|=n, and set

    d_n(a tensor z_alpha)
      = sum_(alpha_j>0) a x_j tensor z_(alpha-e_j).  (4)

There are no characteristic-dependent integer coefficients in this formula. The exterior relations imply d²=0. On the basis x_I tensor z_alpha, fix the multidegree

    u=alpha+1_I in N^m.

The differential preserves u. For u nonzero, write F={j:u_j>0}. The subcomplex at multidegree u has one basis element for every subset I of F, with alpha=u-1_I. Formula (4) adds one element to I, with the usual exterior sign. It is the exterior cube complex with differential given by wedging with the sum of its basis vectors. Choosing any index in F gives a contracting homotopy by the corresponding contraction. Thus every nonzero multidegree subcomplex is contractible. The multidegree-zero complex consists of the scalar in degree zero. The augmented complex consequently resolves the simple E-module k.

Assign degree n to each generator z_alpha of C_n. Formula (4) preserves total internal degree. Reducing this grading modulo m gives the asserted resolution (3) in the category of Z/m-graded E-modules, which is the category of left B-modules from (2). A free E-generator in residue n lifts to Be_n. Forgetting the residue grading is exact, so the lifted complex remains exact. Every differential has entries among the arrows, proving minimality.

Apply Hom_B(-,S_0) to this resolution. The differentials become zero, and Hom_B(Be_i,S_0) is k for i=0 and zero otherwise. Therefore

    dim Ext_B^n(S_0,S_0) = c_n  if n>0 and m divides n,
                         = 0    otherwise.          (5)

In degree zero, stableEnd_B(S_0)=k because S_0 is a nonprojective simple. Symmetric Tate duality now determines the entire self-Tate support:

    dim hatExt_B^t(S_0,S_0)
      = c_t       if t>=0 and t=0 mod m,
      = c_(-t-1)  if t<=-1 and t=-1 mod m,
      = 0         otherwise.                       (6)

The asymmetry between the two residue classes in (6) is essential. Replacing negative Tate degrees by periodic positive Ext residues would give an incorrect rigidity range.

## 4. Arbitrarily many compatible syzygies on the same symmetric host

For r>=1 set

    N_r = direct_sum_(0<=j<r) Omega^(mj) S_0.        (7)

For any two summands and any 1<=i<=m-2, the corresponding Tate degree is i+m(a-b), congruent to i modulo m. It belongs to neither of the possible support residues in (6). Consequently

    Ext_B^i(N_r,N_r)=0,   1<=i<=m-2.                (8)

Every minimal syzygy is indecomposable. Indeed the stable syzygy equivalence preserves the stable endomorphism ring k; a nontrivial decomposition into nonprojective summands would give a nontrivial idempotent there. A minimal syzygy over a self-injective algebra has no projective summand: such a summand would be injective, hence split inside its containing projective cover, contradicting minimality of that cover.

The syzygies in (7) are pairwise nonisomorphic. A repeat would make S_0 periodic stably and, after removal of projective summands, make its minimal Betti numbers bounded. This contradicts the unbounded sequence c_n in (3). Hence N_r is basic and has exactly r indecomposable summands.

One can add B itself to (7). Since B is projective-injective, B direct_sum N_r is still (m-2)-rigid and is a generator-cogenerator. The phenomenon is therefore not removed by asking that rigid modules generate and cogenerate the ambient module category.

For r>=2 the first omitted degree really is nonzero:

    Ext_B^(m-1)(S_0,Omega^m S_0)
      = hatExt_B^(-1)(S_0,S_0)=k.                  (9)

Thus N_r is exactly (m-2)-rigid when r>=2. Each individual syzygy is (m-1)-rigid, and its first nonzero positive self-Ext is in degree m with dimension c_m=binomial(2m-1,m-1). None of these modules is self-orthogonal.

For the smallest all-field case m=3, write d_n=dim Omega^n S_0. Formula (3) gives

    d_0=1,
    d_(n+1)+d_n=8 binomial(n+2,2),
    d_n=2n²+4n+1.                                  (10)

The last formula follows immediately by substitution into the recurrence. Hence the summands Omega^(3j)S_0 have strictly increasing dimensions 18j²+12j+1. They cannot be identified by algebra automorphism twists, which preserve dimension. Nevertheless every N_r is rigid, while Ext_B²(S_0,Omega³S_0)=k and Ext_B³(S_0,S_0)=k^10. In particular all syzygies individually are rigid, their dimensions grow quadratically, and arbitrarily many of the spaced syzygies are compatible with each other in degree one.

For every prescribed finite q>=1, choose an odd m>=q+2. The fixed algebra B_m then admits q-rigid basic generator-cogenerators with arbitrarily many summands. In characteristic two, oddness is unnecessary. This statement lets the host depend on q; it does not supply a single host satisfying these unbounded-summand assertions for every q simultaneously.

## 5. Consequence for the classical attack and source boundary

The positive twisted-periodic theorem in periodicity claim 8 is left intact. These hosts have a nonperiodic rigid simple syzygy sequence, so they cannot be twisted periodic over an algebraically closed field. The argument here did not reprove or reuse the twisted-periodic implication as a shortcut to its calculations.

The failed general step is precise. Finite isomorphism classes of rigid modules in each fixed dimension do not force recurrence of syzygies whose dimensions grow. Even a bound on the number of compatible rigid syzygies is false on the 24-dimensional host. More generally, no fixed finite Ext-vanishing range can give the proposed bound uniformly for symmetric algebras. Full self-orthogonality still excludes all the positive degrees detected in (5), so this countertest does not settle Tachikawa II or ARC. A successful return argument must use that full range beyond the finite-rigidity consequence in section 1, or establish an additional algebra-dependent bound that these examples do not provide.

The catalog was checked before discovery. The only load-bearing external input is classical symmetric Tate duality, matched to Markus Linckelmann, *Tate duality and transfer in Hochschild cohomology*, arXiv:1211.5999v1, `references/items/arxiv/1211.5999v1/source/arxiv-source.tex`, lines 285–342. The source uses finite left modules over an arbitrary field, defines the same Tate convention at lines 331–332, and states the required degree reflection at lines 333–342. The versioned source was fetched with `uv run python tools/fetch_arxiv.py 1211.5999v1 --source-only`; the helper registered it in the reference catalog.

There is an existing general warning in Schröer's FD Atlas, section 13.6, referring to Herschend–Iyama–Oppermann for unbounded summand counts of rigid modules. The present calculation proves its own symmetric examples, trace and all-degree resolution; no novelty is asserted. It does not allocate a new exterior-algebra or higher-preprojective problem. No algebra-engine runs or data outputs were used.

## Canonical implications

HI claim 89 records the fixed symmetric examples with arbitrarily many
compatible rigid syzygies. The independent audit checked the trace,
characteristic-independent resolution, negative Tate degrees and exact
first failure of rigidity. This excludes a bound derived only from a
fixed finite Ext range uniformly over symmetric algebras. It leaves
Tachikawa II open and does not exclude an algebra-dependent cutoff.
