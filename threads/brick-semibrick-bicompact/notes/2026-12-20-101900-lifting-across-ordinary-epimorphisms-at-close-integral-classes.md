# Exact lifting across ordinary epimorphisms at arbitrarily close integral classes

Date: 2026-12-20T10:19:00+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign,
testing the proposed route by ordinary epimorphisms from modules
orthogonal to one positive object. Uses Claims 95, 103, the label
bounds of 2026-12-12-213539, and the source formula of 2026-12-15-224401.
No independent audit.

Use B⊂F and the strictly separated cut (t,f) in the minimum model.
Use left modules and write |X| for ordinary dimension.

## A uniform comparison

For every fixed finite V∈f there exist c_V>0 and m_V such that

    hom(K,Q) ≥ c_V hom(K,V)|Q|                                    (1)

for every finite B-module K and every negative label Q of length
at least m_V. There is a dual assertion at positive labels.

Indeed filter V by V₀=V, and for V_i≠0 take V_{i+1} to be the
common kernel of all maps V_i→F. This is a strict decrease:
V_i∈f admits a negative label quotient by relative-simple
filtration, and such a label embeds into F. Finitely many maps
at each step suffice. Fix a stage S containing the images
of all chosen maps. The dimensions hom(K,V_i)−hom(K,V_{i+1})
are bounded above by a fixed multiple of hom(K,S), so it
suffices to use S on the right of (1).

For all sufficiently long labels Q every nonzero x∈S acts on
Q with rank at least c|Q| for a constant c>0. To recall the
uniformity, the closed sets of points [x] of projective S for
which A x A≠A decrease to the empty set over stages A⊇S by
simplicity of F. Choose A giving the empty set. Then 1 is a
sum of at most |A|² products a x b with a,b∈A, and all long
labels admit A.

Take maps K→S as follows. Choose a map nonzero on a vector
v₁ and continue in the subspace of maps killing v₁. Choose
the next nonzero map there and repeat. At most |S| dimensions
are lost each time. This gives at least hom(K,S)/|S| maps
with evaluations on the chosen vectors triangular and nonzero
on the diagonal. For each map u compose with S→Q given by
multiplication on any chosen vector of Q. Evaluation on the
selected vectors of K gives a block triangular map from
the corresponding copies of Q, with diagonal ranks ≥c|Q|.
Its rank is at least the sum of the diagonal ranks. This
proves (1).

## Ordinary epimorphisms

Take covered integral g with g/s=θ+ε/s sufficiently close in
direction, for s>0 and coordinatewise ε<0. Let M_g be the
cokernel of the corresponding presilting presentation. It belongs
to t and has projective dimension at most one. For any ordinary
exact sequence

    0 → K → Y → M_g → 0,         Y∈t,

and every fixed V∈f one has

    hom(K,V) ≤ c_V⁻¹ ‖ε‖_∞.                                      (2)

Indeed Hom(Y,Q)=0 for all negative labels Q, so

    hom(K,Q) ≤ ext¹(M_g,Q) = −g[Q].

Divide by |Q| and use (1) along arbitrarily long negative labels;
θ[Q]/|Q| tends to zero. This proves (2). No torsion assumption on
the ordinary kernel K was made.

Let P∈t be fixed and V=fτP. For the ideal 𝒫 of the finite
tilted heart h=f[1]*t we get

    codim im(𝒫(P,Y)→𝒫(P,M_g)) ≤ c_V⁻¹ ‖ε‖_∞.                      (3)

In fact the dual of the map is the restriction of the pullback
Ext¹(M_g,V)→Ext¹(Y,V) to the source-formula subspace from
2026-12-15-224401, and its kernel therefore has dimension at
most hom(K,V).

If the smallest rational real subspace containing θ contains a
strictly positive vector, there are sequences as above with s→∞
and ε→0 in absolute size. Indeed approximate small positive
multiples of such a vector modulo the lattice by positive real
multiples sθ, to a tolerance smaller than their least coordinate.
The density assertion is Kronecker approximation on the subtorus
cut out by the integral relations on θ. The estimates (1)–(3)
do not need this additional hypothesis.

Along any such sequence with ε→0, for each fixed P, all maps
in 𝒫(P,M_g) lift through every ordinary epimorphism from t,
eventually, by integrality in (3). Even with merely ε=o(s)
and V≠0, there is no epimorphism from a Y∈t with Hom(P,Y)=0
onto M_g for all sufficiently late g. Indeed the projective
dimension bound and the source formula give

    dim 𝒫(P,M_g)=ext¹(M_g,V)=−g[V]∼s p(V)>0,

where p(V)=−θ[V]. Thus in this case Fac(t∩P^⊥) does not contain t.
