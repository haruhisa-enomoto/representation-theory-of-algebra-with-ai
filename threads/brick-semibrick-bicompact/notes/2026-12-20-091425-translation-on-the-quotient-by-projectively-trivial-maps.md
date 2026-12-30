# Translation on the quotient by projectively trivial maps

Date: 2026-12-20T09:14:25+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses the source formula of 2026-12-15-224401, Auslander–Reiten
duality as in that note, and “The second Tor of interval modules
as a coend over the finite torsion class”. No independent audit.

## Translation

Take the minimum model with B∈f, DB∈t, finite left modules and
𝒫 the ideal of projectively trivial maps in h=f[1]*t. Write
underline Hom for the quotient by maps through finite projectives,
overline Hom for the quotient by maps through finite injectives.
On t put

    G T=tτT,         V(T)=fτT,        X_T=D(G T).

Then

    Hom_B(T,T')/𝒫(T,T') ≅ overline Hom_B(G T,G T')                 (1)
                        ≅ underline Hom_{Bᵒᵖ}(X_{T'},X_T).

Thus G is a fully faithful functor from t/𝒫 into t modulo
injectives. This does not assert essential surjectivity. Formula
(1) includes the endomorphism quotient at a lower tilting generator
of 2026-12-13-031517.

Indeed Hom_B(T,B)=0, so under Auslander–Reiten duality and
translation,

    Hom_B(T,T') ≅ overline Hom_B(τT,τT') ≅ D Ext¹_B(T',τT).

Every map G T→G T' extends to τT→τT' since Ext¹_B(V(T),τT')=0
by Hom_B(T',V(T))=0. Restriction respects the quotient by injectives
because every finite injective belongs to t. Its kernel on the
quotient is the annihilator of the image of Ext¹_B(T',G T) by
naturality. Indeed every map from G T to τT' lands in G T', again
including the maps from injectives. By the source formula this
annihilator is exactly 𝒫(T,T'). Here the pairing of that formula
is the same as the displayed one, as both come from the two-term
minimal presentation and the Nakayama pairing. This proves (1).

In particular if Hom_B(T',τT)=0 then

    Ext¹_B(G T,G T')=0.

Indeed its dual is overline Hom_B(G T',G²T) by Auslander–Reiten
duality, hence a quotient of Hom_B(T',G T) by (1). In particular
torsion radicals of translates of τ-rigid objects in t are rigid.

## The two factors

Assume escape. For any interval modules Y on the right and Z on the
left there are natural isomorphisms

    Tor₁^B(Y,T) ≅ underline Hom_{Bᵒᵖ}(X_T,Y),
    Tor₁^B(DV(T),Z) ≅ Tor₂^B(X_T,Z).                               (2)

The first uses the transpose DτT, presented by the duals of the
zeroth and first projectives for T. A map DτT→Y is a cycle
computing Tor₁^B(Y,T), and boundaries are sums of maps through
the free right module B. Indeed the cycles for Y=B are the
images of the second projective. Every map DτT→Y factors
through X_T since Hom_{Bᵒᵖ}(DV(T),Y)=0. The same holds for B
in place of Y. This gives the first isomorphism. For the second,
DτT has projective dimension at most one by Hom_B(T,B)=0, and

    Tor₁^B(DτT,Z) = Hom_B(T,Z) = 0.

Use the exact sequence 0→DV(T)→DτT→X_T→0. Both identifications
are functorial on the indicated quotient. A change of lift of
a translated map by a map through an injective induces a change
through a projective on X_T and zero on V(T).

For example the class of objects X_T in the stable category of
finite right B-modules may be used instead of t/𝒫, with the
arrows reversed, in the coend for Tor₂^B(R,R). The two factors
are then stable maps to R and the restriction of Tor₂^B(−,R)
to this class.
