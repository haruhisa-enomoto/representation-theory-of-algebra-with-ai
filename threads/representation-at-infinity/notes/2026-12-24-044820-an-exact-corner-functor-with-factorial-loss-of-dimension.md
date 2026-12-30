# An exact corner functor with factorial loss of dimension

Date: 2026-12-24T04:48:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be any field of characteristic zero. The following construction
uses an ordinary finitely presented associative unital k-algebra B,
infinite-dimensional, and a k-linear multiplicative endomorphism
σ:B→B not required to preserve the identity. Write e=σ(1). On left
modules put

    T(V)=eV,             b acts by σ(b).

This functor is exact since e is idempotent. We construct B,σ such
that every finite module is killed by some iterate of T, and

    sup_{0<|V|<∞} |Tⁿ V|/|V| ≤ 2/(n+2)!                                (1)

for |−| the k-dimension. Nevertheless there are modules V(m) of
dimension Σ_{i=0}^m (i+2)!/2 with T V(m)≅V(m−1) for m≥1 and
T V(0)=0.

Two features are important here. The multiplicities are forced by
a trace identity on every finite module. The substitution is defined
on the presented algebra itself, including on infinite modules.

## 1. The relations

Use letters s,t,h,x,y,b,c,d with

    sts=s,        tst=t,           [h,s]=s,       [h,t]=−t,

where [a,b]=ab−ba. Put e=ts, u=st, both idempotents, and set

    (z₁,…,z₆)=(x,y,b,c,d,u),            w=c²b².

Choose any six distinct pairs (α_i,β_i) from {0,1,2}², for example
the first six in lexicographic order. Put

    p_i = w c^{α_i} d b^{β_i} w.

Impose the remaining relations

    [h,z_i]=0,          s z_i=p_i s,         z_i t=t p_i    (1≤i≤6),
    [x,y]=h(1−(h+2)u).                                                 (2)

In particular e z_i=t p_i s=z_i e and e commutes with h. The inclusion
of u in this list will ensure that the compressed s,t are still
partial inverses.

## 2. Compression

Send each generator a to eae and 1 to e. In eBe write s'=e s e=e s,
t'=e t e=t e. Then s't'=e u e and

    s't's'=e u e s e=e u s e=s',     t's't'=e t e u e=e t u e=t'.

Thus the compressed expression for u agrees with its compression.
All polynomials in h and the z_i compress multiplicatively since
these letters commute with e. This gives the commutator in (2).
The two h-relations with s,t follow by compression because h commutes
with e. Finally

    s' (e z_i e)=e s z_i e=e p_i s e=(e p_i e) s',
    (e z_i e)t'=e z_i t e=e t p_i e=t' (e p_i e).

This proves the existence of σ and σ(1)=e.

## 3. The size identity

Extend the field to an algebraic closure to count dimensions on a
finite module V. Write V_λ for the generalized h-eigenspace, with
dimension v_λ. The operators s,t shift λ by +1,−1 respectively.
The six z_i preserve V_λ. Taking the trace of (2) gives

    λ v_λ = λ(λ+2) dim uV_λ.

Indeed u is an idempotent commuting with h, so the trace of h(h+2)u
can be calculated on its image. For a nonzero eigenvalue λ we must
have uV_λ≠0. Since u=st, this forces λ−1 to be an eigenvalue as well.
In characteristic zero repetition must reach zero in a finite
spectrum. Thus all weights are nonnegative integers.

The map s identifies eV_j with uV_{j+1} with inverse t. On eV the
new h is still h. Writing v_j(V) for the multiplicities just found,
we therefore have

    v_j(T V) = v_{j+1}(V)/(j+3)                (j≥0).                 (3)

This proves nilpotence on each finite module and (1).

## 4. Arbitrarily many nonzero steps

Build V(m) on W₀⊕⋯⊕W_m, with W₀=k and W_j a sum of j+2 copies
of W_{j−1} for j≥1. Let h=j on W_j. Let s embed W_{j−1} as the
first copy in W_j, zero on the last space W_m, and let t be the
projection back, zero on W₀. Thus u is projection onto the first
copy in positive degrees, zero in degree zero. On W₀ take all
x,y,b,c,d zero.

At step j≥1 use block indices 1,…,j+2. Let x shift one block
forward and y shift back from block i≥2 with coefficient
j(j+3−i), zero at the ends. Then [x,y] is −j(j+1) on the first
block and j on every other block, as required. Let b,c be the
forward and backward unit shifts on the first three blocks,
zero elsewhere. Thus w is projection onto the first block. Put
the already constructed operator z_i on W_{j−1} into block

    (1+α_i, 1+β_i)

of d on W_j, setting other entries zero. Then p_i acts on the
first block by that operator and is zero elsewhere. Both transport
relations in (2) follow, including those for u. They also hold at
the two ends because s and t vanish in the missing directions.
This proves all the asserted representations exist. Finally e=ts
keeps all but the last level. Compressing hence gives exactly the
preceding representation. This proves the claims.
