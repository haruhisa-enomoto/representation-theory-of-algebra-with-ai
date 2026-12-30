# Semisimple full-support deletions do not repair the reverse bridge

Date: 2026-10-13T13:33:34+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: all compatible pairings for a class of reverse sub-bimodules of
W. No faithfulness hypothesis on the reverse action is used. No new
finite regular side or GSC counterexample is constructed.

## 1. Setup and the tested construction

Use right-module conventions over a field k. Let S be finite-dimensional
symmetric and let N be a nonzero finite-dimensional self-orthogonal right
S-module with no projective summands. Put

    G=S direct_sum N,
    Gamma=End_S(G),
    W=Hom_S(G,S).

Thus W is an S--Gamma bimodule, and DW=G as right S-modules, where
D=Hom_k(-,k). This uses the symmetric identification DS=S. Let

    V subset W

be an S--Gamma sub-bimodule. Consider a compatible Morita context

    A=[[Gamma,G],[V,S]].                              (1)

The inclusion V->W supplies one compatible choice of pairings by
composition/evaluation. The conclusion below holds for EVERY compatible
choice, whether or not it comes from that inclusion.

The concrete attempt was to remove the top of the known
projective-injective W, rather than use a faithful reverse module:

    V=rad(W_Gamma)=W rad(Gamma).                      (2)

A second natural choice is V=rad(S)W. Neither is covered merely by
assuming the reverse action faithful. Both are excluded below.

## 2. The necessary restriction condition

Let e,f be the upper and lower identities in (1). If id(_A A) is finite,
then the right injective I_e=D(Ae) has finite projective dimension.
Restriction M->Mf is exact, and

    (eA)f=G,       (fA)f=S,       I_e f=DV.

A finite projective resolution of I_e therefore restricts to a bounded
complex with terms in add(G) and cohomology DV in degree zero. Hence

    DV belongs to thick(G) inside D^b(mod S).         (3)

This is the previously recorded necessary condition from claim80; its
short derivation is included to make the new obstruction self-contained.
It uses neither faithfulness of V nor properties of the pairings.

## 3. Full-support semisimple quotient obstruction

**Theorem.** Suppose W/V is semisimple as a LEFT S-module and contains
every simple left S-module as a direct summand. Then (1) has

    id(_A A)=id(A_A)=infinity

for every compatible pairing.

**Proof of the left-side obstruction.** The dual of
0->V->W->W/V->0 is the exact sequence of right S-modules

    0 -> D(W/V) -> G -> DV -> 0.                     (4)

If the left regular dimension of A were finite, (3) and (4) would put
D(W/V) in thick(G). By the semisimple full-support hypothesis, every
simple right S-module would then belong to thick(G).

Self-orthogonality of N and symmetry of S imply

    Hom_(D^b(S))(G,G[n])=0 for every n!=0.             (5)

For n>0, the only potentially nonzero summand is Ext^n_S(N,N): S is
projective and injective. For n<0, use that G is a module. Taking finite
cones, shifts and summands on both arguments in (5) shows that for any
X,Y in thick(G), Hom(X,Y[n]) vanishes for all sufficiently large n.

Let L be the sum of one representative of each simple right S-module.
Then L belongs to thick(G), so Ext^n_S(L,L)=0 for all sufficiently large
n. Minimal projective resolutions of the finitely many simple modules
now terminate: applying Hom_S(-,L) to such a minimal resolution kills
its differentials and detects every nonzero projective term. It follows
that S has finite global dimension.

A finite-dimensional self-injective algebra of finite global dimension
is semisimple. Indeed every module of finite projective dimension over
a self-injective algebra is projective, by splitting backwards from the
last projective syzygy. This contradicts the prescribed nonprojective
module N. Therefore id(_A A)=infinity.

For the right side, use the inherited actual coinduction calculation in
[the coupled-context note](2026-10-10-140934-wakamatsu-cycle-obstructions-and-coupled-corner-reductions.md):
for every compatible context (1), id(eA_A)=id(G_S)=infinity. This existing
constructing-agent result is inherited without an independent audit.
Consequently id(A_A)=infinity as well. QED.

## 4. The two radical choices satisfy the hypothesis

First take V=W rad(Gamma). The map

    W -> S/rad(S),    w |-> w|_S modulo rad(S)         (6)

is an epimorphism of left S-modules. Its kernel is

    rad(S) direct_sum Hom_S(N,S).

That kernel is exactly W rad(Gamma). To see this, decompose G into
indecomposable summands. Maps between a projective summand of S and a
summand of N are radical, since N has no projective summands. The radical
in the endomorphisms of S is rad(S). Thus the row of rad(Gamma) selecting
S has precisely the displayed entries. Equivalently, the radical of the
projective right Gamma-module W is that row. Repetitions among the
summands do not change this description; one may also first pass to
basic source representatives.

It follows that W/V=S/rad(S) as a left S-module. This is semisimple with
full support, so the theorem excludes (2), for all compatible pairings.

For V=rad(S)W, the quotient W/V is the left S-top of W and is semisimple.
As a left S-module, W=S direct_sum Hom_S(N,S), so its top contains
S/rad(S) as a direct summand. This gives full support and again applies
the theorem. More generally the same proof applies to any sub-bimodule
whose quotient has the stated semisimple full support.

The argument does NOT exclude all nonfaithful V. In particular it does
not infer that a nonsemisimple quotient generates its individual simple
composition factors as a thick subcategory. Deeper radical deletions or
partially supported quotients need a separate argument.

## Canonical implications

Strengthen claim80 by the semisimple full-support quotient exclusion,
including V=W rad(Gamma) and V=rad(S)W. Nonfaithful reverse actions remain
an open construction direction, but deleting the complete top in these
natural ways does not evade the finite-side obstruction. No ordinary
GSC counterexample or finite dual-regular resolution is established.
