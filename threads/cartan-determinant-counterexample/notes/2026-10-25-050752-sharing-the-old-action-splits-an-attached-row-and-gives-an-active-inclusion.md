# Sharing the old action splits an attached row and gives an active inclusion

Date: 2026-10-25T05:07:52+09:00
Agent: /root
Status: proved/agent over Q; not independently audited or owner-checked.
The parent constructed the shared action, the retraction below and the
active inclusion. The field agent supplied the equivalent complement
coordinates while developing this same source. No finite-global-dimension
or basic Cartan determinant assertion is made here.

## 1. The changed first quotient

Use B_b, V and their literal coordinates from
[the independent c attachment](2026-10-25-050651-a-second-first-quotient-gives-a-complete-seven-object-negative-unit.md).
Thus V has coefficient row J=(T,T,T), vertex-one head b, terminal
vectors aa', ac, ad, ba', and two independent simple vectors t,s, with

```text
b J(u)=J(xu),       bc=J2(1)+t,       bd=J2(y)+s.
```

The terminal coefficient multipliers are respectively 1,f,h,x. Instead
of killing t as in the independent construction, put

```text
q_s:V->T_c=V/ks.
```

This quotient is not categorically radical. In particular, the former
split-local proof for T_b cannot be transferred by interchanging c,d.

## 2. An explicit split attached row

Let A=J_f+kc+kd, with terminal multipliers f,h. Define p_c:T_c->A by

```text
J(u) |-> fu at all three vertices,
b |-> f_1,       ba' |-> f_2,
aa' |-> c,       ac |-> c,       ad |-> d,
t |-> -f_2.
```

This is an R-map. The b coefficient relation requires fx=0. The c
relation maps to f-f=0, which is f_1 c=fx. The d relation maps to
fy=z, which is f_1 d. The aa',ac,ad multipliers map to f,ff,fh,
matching f,f,h in A; the ba' multiplier maps to fx=0. The row map
commutes with its right x,y actions. These checks include every altered
product; the remaining products are inherited coefficient-row relations.

The map i:A->T_c that includes the fT row and sends c to ac and d to ad
is a section of p_c. The same formula gives i:A->V, and

```text
p_c q_s i=id_A.
```

Consequently, with T'=ker p_c and V'=ker(p_c q_s), the first quotient
decomposes as an actual map

```text
V=A+V',       T_c=A+T',       q_s=id_A+q',
0 -> S2_s -> V' --q'--> T' -> 0.
```

The assertion that q_s is not categorically radical now follows from
its identity summand A. No indecomposability of T' or localness of the
remaining evaluator is inferred from this decomposition.

For later use the complement has coefficient row (1-f)T and generators

```text
b'=b-f_1,       B'=ba'-f_2,       a''=aa'-ac,
t'=t+f_2,       s,
b'c=J2(1-f)+t',       b'd=J2((1-f)y)+s.
```

Its quotient T' kills s. Writing r=dim fT=297, subtraction of the
actual direct summand A gives

```text
dimvec V'=(d-r,d-r+1,d-r+4),
dimvec T'=(d-r,d-r+1,d-r+3).
```

## 3. Shared evaluation and its actual decomposition

Take any nonzero finite ordinary R-module D and let

```text
M=Hom_Q(D,S2),       B=R semidirect M,
E1=B_b(first)+D(second),
E2=V(first)+D(second).
```

The same channel M acts on both modules, through the named s line:
(u,v)theta=theta(v) in that line. The map p_c q_s on V kills s, so
it extends by zero on D to a B-map E2->A. Its section is the inflated
map i. Thus the evaluator itself splits:

```text
E2=A+E2',       E2'=V'+D.
```

A Hom matrix which retains E2 as one object is therefore not a basic
Cartan matrix. Replacing this object by its actual indecomposable
summands is necessary before interpreting its determinant. Further
decomposition of E2' has not been settled in this note.

## 4. A cross map with nonzero action operator

There is an ordinary map j:V->B_b which kills t and includes every
other coordinate into the deleted-a-head submodule T_b of B_b. It
preserves s. Its restriction to V' is injective: ker j=kt, whereas
p_c q_s(t)=-f_2 is nonzero, so V' intersects kt trivially.

Combining this restriction with the identity of D gives a B-monomorphism

```text
tau:E2'->E1,       tau(v,d)=(j(v),d).
```

Commutation with M is the literal equality j(s)=s. The D coordinate
of tau is the identity, so its image is not contained in the first
annihilator B_b of E1. This is precisely the operator forbidden for
cross maps between the earlier independent channels.

The cokernel is inflated, since tau is onto the D coordinate and its
image contains the common action image s. There is therefore an actual
short exact sequence

```text
0 -> E2' --tau--> E1 -> Y -> 0,
Y=B_b/j(V'),       dimvec Y=(r,r+1,r+1).
```

This is an ordinary B-module sequence. It has not been asserted exact
after applying Hom from the new retained generator. Determining that
fullness, the remaining basic decomposition and the resulting Cartan
matrix are the next construction obligations. The independent-channel
annihilator theorem does not supply them, because tau has the nonzero
operator just exhibited.

## Canonical implications

The shared-action successor has an explicit split A summand and an
active inclusion after removing it. Its preliminary aggregate Hom
determinant cannot certify a Cartan unit. The new sequence above supplies
a concrete map for continuing the construction; it supplies no finite
global dimension or CDC counterexample.
