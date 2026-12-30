# Killing all opposite first extensions by one enlargement of a label

Date: 2026-12-20T06:08:45+09:00

Agent: OpenAI Codex, matrix discovery subagent

Status: proved/agent, pending owner check

Provenance: December 19 Démonet campaign. The key move is to apply the coordinating agent's common kernel enlargement on the opposite side at a longest member of a finite set detected by mixed products. This resolves the boundedness question in the earlier shortest-label calculation, without vanishing of the whole mixed-product pairing.

Use the minimum model B⊂F of Claim 95 over an algebraically closed field with strict cut t,f, relative simple labels, finite tilted heart h and k-duality D. Use left modules and write |−| for dimension over k.

## Statement

For every sufficiently long negative label U there is a proper monomorphism a:U→Y to a negative label such that for **every sufficiently long positive label V** the map

    a_*: Ext¹(V,U) → Ext¹(V,Y)                                      (1)

is zero. Consequently, for K=Y/U∈t, pullback of the defining sequence gives

    Hom(V,K) ≅ Ext¹(V,U).

Equivalently Da lies in the ideal J of the [regular module test](2026-12-13-054512-testing-maps-by-the-regular-module-and-generating-all-late-modules-after-tilting.md) over the opposite algebra, i.e. the map Ext¹(DU,F)→Ext¹(DY,F) is zero over the opposite algebra. The dual assertions hold at every sufficiently long positive label, using surjections from longer positives and pullback.

In particular if Z_V is the universal extension of U by Ext¹(V,U)⊗V, meaning

    0 → U → Z_V → Ext¹(V,U)⊗V → 0

with class corresponding to the identity, then Z_V maps nontrivially to the same Y for all sufficiently long V. This is the obstruction test relevant to the shortest negative label receiving a map from Z_V.

## The finite list of possible obstructions

Use the prescribed composites P(U,T) between fixed negative and positive labels from [the simple target](2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md#compositions-between-fixed-ends). Put

    Σ = {positive labels T : P(U,T)=0}

up to isomorphism. This set is finite, since P(U,T) has dimension at least c_U|T| for all sufficiently long T. By the dual assertion, taking U sufficiently long makes every member of Σ sufficiently long to use the opposite [common kernel theorem](2026-12-20-055810-uniform-generation-of-the-quotient-by-a-label-trace.md). Here use finiteness of the bounded-length lists, and, for the opposite category, the same minimum-model tests on the dual cut as in Claims 95–96.

For V positive and long put

    H=Hom(U,V),    E=Ext¹(V,U),   H₀={b∈H : b_*E=0}.

The [mixed-products theorem](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md) gives codim_H H₀≤dim B and also Eb=0 for b∈H₀. Consider the condition on a positive label T

    Hom(V,T) H₀ = 0.                                               (2)

If a fixed T is outside Σ, (2) fails for every sufficiently long V. In fact choose a scalar functional detecting some map in P(U,T). The scalar composition pairing through V has rank bounded below by a positive constant times |V| by the prescribed composites result.

For every sufficiently long V some member of Σ satisfies (2). To see this, put W=V/(H⊗U) using joint evaluation. By [the bounded submodule result](2026-12-20-054625-bounded-positive-submodules-after-removing-a-negative-label.md), W has a positive sublabel T from a fixed finite visible list inside Σ, with a generator η of Ext¹(T,U) whose pullback action is injective on Hom(U,T). For every ρ:V→T and b∈H₀ the composite ηρb is zero by mixed vanishing on the radical. Hence ρb=0, as required.

## A proper enlargement and a nonzero map

For each T∈Σ fix a nonsplit ordinary sequence

    0 → J_T → C_T → T → 0,              J_T∈f,    C_T∈t,          (3)

with J_T≠0 for which all maps V→T lift to C_T once V is sufficiently long. Indeed use the common kernel theorem over the opposite algebra with the negative label DT. Take a sufficiently late lower torsion class there so that the finite common kernel I is nonzero. In ordinary right modules the theorem gives a proper inclusion DT→T′ in the negative class with quotient I, and all maps DT→DV extend to T′. Dualizing gives (3). It cannot split since J_T∈f and C_T∈t.

Choose a shortest nonzero t-submodule P_T of C_T. This is a positive label. Its map to T is epic since it is nonzero by the kernel condition and T is a positive label. It is not invertible by nonsplitting, so |P_T|>|T|.

Take V long enough for these fixed tests and the failure of (2) at all P_T outside Σ. Choose T of largest length in Σ satisfying (2). Then (2) fails at P_T, also in case P_T belongs to Σ. Thus there exist ρ:V→P_T and b∈H₀ with ρb≠0. Write π:Z_V→E⊗V for the projection. There exists a map y:Z_V→V restricting on U to b, by b_*E=0 and the extension sequence. Consider

    g: Z_V → V → P_T → C_T

using y and ρ. On restriction to U the composite of g with C_T→T is zero by (2), so this composite factors as a map E⊗V→T after π. Every such map lifts to a map q:E⊗V→C_T by (3). Thus

    g−qπ: Z_V → J_T

is nonzero, since on U it is still the nonzero map ρb followed by the inclusion. Taking a shortest nonzero f-quotient of its image gives a negative label Y of length at most max |J_T| receiving a nonzero map from Z_V. This upper bound is independent of V.

## A fixed map

Only finitely many Y are possible. Choose one occurring for unbounded |V|. Since Hom(V,Y)=0, restriction gives a nonzero map a_V:U→Y annihilating E by pushout. Apply the uniform dichotomy of the regular module test on the opposite side to D a_V:DY→DU, testing into DV[1]. The whole kernel of the action on these Hom spaces agrees with J(DY,DU) for every sufficiently long V, regardless of the chosen map. Thus fix any nonzero member Da of this kernel. The map a satisfies (1) for all sufficiently long V. It is monic by relative simplicity and not invertible since Ext¹(V,U) is nonzero by Claim 96. The asserted isomorphism follows from the connecting sequence and Hom(V,Y)=0.

## Iteration

Iterating gives an infinite chain of strictly increasing negative labels with (1) at each arrow. The direct limit G is simple over F. Indeed each fixed stage acts on the tail, and the maps on that tail are linear over it by the target test in f. Any nonzero F-submodule Q contains a nonzero element x in some finite label. For every later label Uᵢ the quotient Uᵢ/Bx belongs to t. Thus G/Q is a quotient of their directed union. Since G/Q is an F-module, no map from a finite member of t to it is nonzero, so it vanishes.
