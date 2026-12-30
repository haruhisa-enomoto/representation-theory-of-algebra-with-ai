# Certificate generators detect the canonical truncation towers

Date: 2026-10-21T03:51:59+09:00
Agent: /root/nakayama_extension (construction); /root (canonical integration)
Status: proved/agent; no independent audit or owner check.

This bounded step tests whether the finite complete-pair certificate can
turn one-sided truncation or core-correction towers into ghosts. It yields
an obstruction to that construction, not a bound on the tails and not a
counting theorem.

## A truncation transition cannot be a ghost for its original object

A G-ghost is a morphism f with Hom(G[j],f)=0 for every integer j;
a G-coghost satisfies Hom(f,G[j])=0 for every j. Nonvanishing at
j=0 suffices to disprove either condition.

Let S be any triangulated category with a t-structure. For an object X,
write

    q_n : X -> R_n,       R_n = tau^{>=n} X.

For m <= n, let f_{m,n}:R_m -> R_n be the canonical transition, so

    f_{m,n} q_m = q_n.

**Proposition.** If R_n is nonzero, then f_{m,n} is not an X-ghost.
More explicitly,

    Hom_S(X,f_{m,n}) is nonzero.

**Proof.** The truncation tau^{>=n} is left adjoint to the inclusion
of S^{>=n}. Its adjunction identifies the identity of R_n with q_n:

    Hom_S(R_n,R_n) -> Hom_S(X,R_n),       1 -> q_n.

Consequently q_n is zero if and only if R_n is zero. The map
Hom_S(X,f_{m,n}) sends q_m to q_n, which is nonzero. QED.

This applies to every finite composite of consecutive transition maps,
not merely to one step. Grouping many consecutive truncations cannot
make such a composite an X-ghost while its target tail is nonzero.

The dual statement concerns

    p_n : L_n -> X,       L_n = tau^{<=n} X.

For m <= n, let g_{m,n}:L_m -> L_n satisfy p_n g_{m,n} = p_m.
If L_m is nonzero, adjunction makes p_m nonzero, and

    Hom_S(g_{m,n},X)

sends p_n to p_m. Thus g_{m,n} is not an X-coghost. Again this holds
for arbitrary finite blocks of lower-tail transitions.

More generally, any proposed modification of the upper transition
which retains the identity f q_m = q_n remains detected by X.
The obstruction is the unit identity itself, not a poor choice of
representative for the transition map.

## Application to the self-injective finite heart

Let A be finite-dimensional self-injective over a field, and let a
finite complete hereditary pair have nonzero stable core J and finite
heart H. Let G_0 be the direct sum of the ambient simple modules.

The [established sincerity theorem](2026-10-21-013939-heart-growth-and-loewy-generation.md) says that H^n(G_0) contains every
heart simple as a composition factor, for every integer n. In
particular both tau^{>=n}G_0 and tau^{<=n}G_0 are nonzero for every n.
The proposition proves:

- Every canonical upper-tail transition for G_0, including every
  finite block, fails the G_0-ghost condition.
- Every canonical lower-tail transition for G_0, including every
  finite block, fails the G_0-coghost condition.

Thus the canonical transitions are definitively unavailable for the
ambient ghost-nilpotence argument. This sharpens the earlier statement
that the needed ghost comparison had not been established.

The finite certificate supplies its own generators G_C and G_V with

    C = add Filt(add G_C),
    V = add Filt(add G_V).

There is a corresponding one-sided sincerity statement using only
these finite generators. Since J[-n] belongs to C for every n >= 0,

    H^n(J[-n]) = H^0(J)

is an injective cogenerator of the heart. Long exact cohomology
sequences show that, in each fixed degree, the cohomology of an
object filtered by add G_C lies in the Serre subcategory generated
by H^n(G_C). Summands cause no difficulty. Therefore H^n(G_C) is
sincere for every n >= 0.

Dually, V is coresolving and contains J, so J[n] belongs to V for
n >= 0. Hence H^{-n}(G_V) is sincere for every n >= 0.

It follows that every upper tail of G_C and every lower tail of G_V
in the respective direction is nonzero. Their canonical transitions
therefore fail the G_C-ghost and G_V-coghost tests, respectively.
Replacing the ambient generator by the finite certificate generators
does not repair the truncation construction.

## Core-correction connecting maps are detected unless the sequence splits

The following part only requires a self-injective Artin algebra and a
finite complete hereditary pair with the displayed finite filtration
generators. Let T be its injective-projective core in the pair, so

    C intersection V = add T,
    V = {Y : Ext_A^1(G_C,Y)=0},
    C = {X : Ext_A^1(X,G_V)=0}.

The two equalities on the right follow by extending Ext^1 vanishing
along finite filtrations and direct summands.

Take a core inflation

    0 -> X -> T_X -> X' -> 0,
    X,X' in C,       T_X in add T,

and let delta:X' -> X[1] be its stable connecting map. Applying
Hom_S(G_C,-) gives a surjection

    Hom_S(G_C,X') -> Ext_A^1(G_C,X),

induced by delta: the next group is Ext_A^1(G_C,T_X)=0. Therefore
the following are equivalent:

1. delta is a G_C-ghost;
2. Ext_A^1(G_C,X)=0;
3. X belongs to add T;
4. the displayed sequence splits;
5. delta=0 in S.

Thus a nonzero canonical core-inflation connecting map never enters
the finite-generator ghost ideal.

Dually, take a core precover

    0 -> Y' -> T_Y -> Y -> 0,
    Y,Y' in V,       T_Y in add T.

For its connecting map epsilon:Y -> Y'[1], apply
Hom_S(-,G_V) to epsilon[-1]:Y[-1] -> Y'. The resulting map is
surjective onto Ext_A^1(Y,G_V), because Ext_A^1(T_Y,G_V)=0.
It follows that epsilon[-1] is a G_V-coghost if and only if the
sequence already splits.

## Every finite composite in the generator's core tower is detected

The [Ext-detection mechanism](2026-10-11-161559-resolving-closure-ext-detection.md) of resolving-pic:14 applies here. Its
extension-closure proof also gives the following single-degree form:
if C=add Filt(add G) is resolving and M belongs to C, then

    Ext_A^n(M,G)=0  iff  pd_A M < n,       n >= 1.

Indeed the vanishing extends to Ext_A^n(M,C)=0. Test it on
Omega^n M in C and dimension shift to split

    0 -> Omega^n M -> P -> Omega^{n-1}M -> 0.

This is the existing detection mechanism, not a separate counting
argument.

Over a self-injective algebra, if C contains a nonprojective object,
its finite extension generator G_C is nonprojective. Hence

    Ext_A^n(G_C,G_C) is nonzero for every n >= 1.

Take any core coresolution starting from X_0=G_C:

    0 -> X_i -> T_i -> X_{i+1} -> 0.

Its n-fold connecting map

    Delta_n : X_n -> G_C[n]

induces a surjection

    Hom_S(G_C,X_n) -> Ext_A^n(G_C,G_C).

For the last sequence this is the degree-one surjection above; the
remaining identifications are dimension shifts using
Ext_A^{>0}(G_C,T_i)=0. Thus Delta_n is nonzero and is not a
G_C-ghost for every n. The dual statement holds for the core
resolution starting from G_V.

The certificate gives finite generators, but it does not make these
canonical maps invisible to those generators. It does precisely the
opposite: the generators detect every stage.

## Limit of this step

Neither conclusion implies that all possible ghost towers are short
for an additional reason. The established ghost-nilpotence bounds
remain valid. What fails is the attempt to insert the canonical
truncation or core-correction transitions into those nilpotent ideals.

No termination or upper cohomology bound is obtained. A successful
replacement would require different maps which are ghosts and still
retain enough information about the tails to force a contradiction.
Maps retaining the canonical truncation-unit identities cannot do
this. No such replacement was constructed in this bounded step.

## Canonical implications

The previously proposed use of canonical truncation transitions as
ambient ghosts is ruled out, including after grouping finitely many
steps. Certificate generators do not repair that construction. Claim 14
records the single-degree Ext-detection sharpening, and claim 17 records
the truncation obstruction. No bound on the tails or counting theorem
is obtained.
