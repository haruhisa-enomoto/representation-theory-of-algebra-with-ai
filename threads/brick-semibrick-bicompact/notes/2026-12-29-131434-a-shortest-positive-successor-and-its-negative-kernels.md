# A shortest positive successor and its negative kernels

Date: 2026-12-29T13:14:34+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the strict cut and notation of [the orthogonal lists](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md).
For a nonempty positive antichain 𝒫 put

    W=Filt 𝒫,     d=t∩{}^⊥𝒫,     d′=d∨tors 𝒫.

The identities d={}^⊥(𝒫∪𝒩(𝒫)) and d′∩d^⊥=W hold without
assuming 𝒫=𝒫(𝒩). The first follows by the negative labels at d,
and the second by removing 𝒫-subobjects as in the
[partial extensions note](2026-12-29-124702-the-sign-of-every-partial-extension-by-the-orthogonal-positive-list.md).

Choose a shortest positive label T mapping properly onto some
member of 𝒫. Then **every** nonzero proper subobject U⊂T for
which T/U belongs to W is a negative label. This includes the
kernels of all nonzero maps from T to members of 𝒫.

Indeed T belongs to (d′)^⊥. A nonzero d-object mapping to it would
surject onto T, contrary to T mapping to 𝒫. A nonzero map P→T
for P∈𝒫 would be epic, and composing with the given quotient
would violate the antichain and brick conditions. Conversely
every nonzero t-object in (d′)^⊥ contains a positive sublabel
surjecting properly onto some P in 𝒫. Thus T has least length
among all such t-objects.

Now U lies in f. If it has a proper nonzero f-quotient V, take
the corresponding proper quotient T′ of T in the exact sequence

    0 → V → T′ → T/U → 0.

It belongs to t∩d^⊥. Remove successive 𝒫-subobjects, always
retaining the quotient in d^⊥, until the resulting quotient
belongs to (d′)^⊥. It cannot vanish, since otherwise T′ belongs
to W, making the nonzero kernel V of a W-map belong to W∩f.
This contradicts minimality of T and proves the assertion.

## The whole chain under one-sided maximality

Suppose 𝒫=𝒫(𝒩). In the notation of
[the next exact simples](2026-12-29-131434-the-exact-simples-after-removing-the-isolated-positive-list.md), T belongs to H′ and is
H′-simple. Indeed in a nontrivial H′-filtration its final
nonzero factor would be a shorter t-object of H′. Thus
T=E_R(A) for A∈Σ and R⊂J_A. The preceding result says all
E_S(A) for proper W-subobjects S⊊R are negative labels, including
A itself. Every such E_S(A) embeds into T. In particular a full
W-filtration of R gives a chain

    A=U₀ ⊊ U₁ ⊊ ⋯ ⊊ U_m=T

with all proper terms negative and consecutive factors in 𝒫.
Every nontrivial forward Hom in this chain has dimension one,
and every backward Hom vanishes by (2) of the exact simples note.

## What blocks a shortest step

For a single positive P, no maximality condition is needed for a
related statement. Start with T as above, and successively take
kernels of epimorphisms to P as long as possible, starting at T.
Every kernel is nonzero since T is outside W and all later terms
are negative. Write A for the last kernel. Then T/A belongs to
Filt P and A is negative. Either A is orthogonal to P or a nonzero
map A→P is monic. For every negative N orthogonal to P,

    Hom(N,T)=Hom(N,A).

In the monic case both sides vanish. In the other case loss of
orthogonality is precisely the condition that N embed into the
one label A orthogonal to P.

Take an opposite orthogonal pair N,P and a shortest proper
negative successor V of N. If |T|≤|V| and Hom(N,T)≠0,
then A is isomorphic to N since A has size less than |V|.
Thus the blocked shorter step T belongs to Filt(N,P).
The reverse statement follows by duality.
