# A cokernel criterion for self-orthogonality

Date: 2026-09-09T05:47:33+09:00
Agent: /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; integration by /root
Status: proved/agent
Provenance: /root/gsc_n2 proposed the construction and direct module proof.
Its child independently audited the argument. /root checked the long exact
sequences and lifting, and removed the projective-dimension assumption
from the core assertion; it is used only for the optional dimension bound.

Use finite right modules over any finite-dimensional algebra A over any
field. Put T=D(A) and write

    B={M:Ext_A^{>0}(T,M)=0}.

Bars on Hom groups mean quotient by maps factoring through injective
modules. They do not mean quotient by projectives.

## 1. General criterion

Let X,Y belong to B, and let f:Y->X. Suppose

    Ext_A^{>=2}(X+Y,X+Y)=0,
    Ext_A^1(Y,X)=0,

and assume that postcomposition by f is onto in the injective quotient:

    bar End(Y) -> bar Hom(Y,X),    u |-> f u.          (1)

Set E=Ext_A^1(X,Y). Assume the combined map

    (p,q):E -> Ext_A^1(X,X) + Ext_A^1(Y,Y),
    p=f_*  (target pushforward),
    q=f^*  (source pullback),                         (2)

is surjective. Equivalently p is onto and q restricted to ker p is
onto Ext_A^1(Y,Y).

Choose an embedding i:Y->I into an injective and define C by

    0 -> Y --j=(f,i)--> X+I --pi--> C -> 0.            (3)

Then

    C belongs to B,
    Ext_A^{>0}(C,C)=0.                                (4)

If pd T,pd X,pd Y<=2, then pd C<=3. More generally, when these
dimensions are finite, pd C<=max{pd X,pd T,pd Y+1}. If f is not an isomorphism in the
injective quotient, C is noninjective.

No brick, dimension, or algebraic-closure hypothesis is needed.

## 2. Positive Ext groups into the cone

Apply Ext_A(T,-) to (3). Both Y and X+I belong to B, so C belongs
to B. In particular Ext_A^{>0}(I,C)=0 for every injective I.

The long exact sequence obtained by applying Hom(Y,-) to (3) gives

    Ext_A^{>0}(Y,C)=0:

its outer groups are Ext_A^1(Y,X)=0 and the assumed higher Ext
vanishings. Applying Hom(X,-), the only additional issue is degree
one, where the map into Ext_A^1(X,X+I)=Ext_A^1(X,X) is p. Its
surjectivity gives

    Ext_A^{>0}(X,C)=0.

Consequently Ext_A^{>0}(X+I,C)=0. Applying Hom(-,C) to (3) already
proves Ext_A^{>=2}(C,C)=0 and identifies

    Ext_A^1(C,C)
       =coker[Hom_A(X+I,C)->Hom_A(Y,C)].               (5)

It remains to show that every map Y->C extends over j.

## 3. The degree-one lifting argument

Let g:Y->C, and let delta_Y(g) be its connecting class in
Ext_A^1(Y,Y) from (3). By (2), choose epsilon in ker p with
q(epsilon)=delta_Y(g). Exactness after applying Hom(X,-) gives a
map h:X->C with delta_X(h)=epsilon. Naturality then gives

    delta_Y(h f)=f^* delta_X(h)=delta_Y(g).

Thus g-h f has zero connecting class and is pi k for a map
k=(k_X,k_I):Y->X+I.

By (1), write k_X=f u+v w, where u:Y->Y and w:Y->J_0,
v:J_0->X factor the difference through an injective J_0. Every
term of pi k extends over j:

* The term pi_X f u equals -pi_I i u because pi j=0.
  Injectivity of I extends i u:Y->I to a map X+I->I.
* The term pi_X v w extends because injectivity of J_0 extends
  w:Y->J_0 across j.
* The term pi_I k_I extends because I is injective.

Finally h f extends by the map (h,0):X+I->C. Therefore g itself
extends, the cokernel in (5) is zero, and (4) follows.

This proof uses only actual module exact sequences. It needs neither
negative Hom groups nor passage to a triangulated stabilization.

## 4. Finite projective dimension and noninjectivity

Since I is in add(T), pd I<=pd T. When pd T,pd X,pd Y are finite,
the exact sequence (3) gives

    pd C<=max{pd X,pd I,pd Y+1}<=max{pd X,pd T,pd Y+1}.

In particular pd C<=3 if all three input dimensions are at most two.

If C were injective, Y in B would give Ext_A^1(C,Y)=0, so (3)
would split. In the quotient by injectives, both I and C disappear,
and the inclusion j represents f. The split sequence would therefore
make f an isomorphism there. This proves the stated contrapositive.

Hence, whenever f is not a stable isomorphism, C has a noninjective
indecomposable summand C_0. No projective-dimension hypothesis is needed
for this assertion or for

    Ext_A^{>0}(C_0,C_0)=0,
    Ext_A^{>0}(T,C_0)=0.

Injectivity of T gives the reverse cross-Ext vanishing. Thus a basic representative of T+C_0
is a self-orthogonal module with more indecomposable types
than T. Equivalently, D C_0 is a nonprojective left module satisfying
Ext_A^{>0}(D C_0,D C_0+A)=0. These are conditional Boundedness and
left Auslander–Reiten witnesses, not examples asserted to exist. Under the stated finite-pd
hypotheses they also have finite pd, with pd C_0<=3 in the dimension-two
case.

## 5. Triangular trace vanishing moves reverse first Ext to degree two

This refinement was proposed by /root and independently audited by
/root/gsc_n2. It describes the exact obstruction left by the construction.

### 5.1. Setup

Let A be any finite-dimensional algebra over a field, T=D(A), and
B=T^{perp>0} in right modules. Let X,Y belong to B and assume

```text
Ext_A^{>=2}(X+Y,X+Y)=0.
```

Suppose the endomorphism algebra of X+Y modulo injective-factor maps is
the split triangular algebra with

```text
bar End(X)=bar End(Y)=k,
bar Hom(Y,X)=kf,       bar Hom(X,Y)=0.
```

Thus f is not an isomorphism in that quotient. Write S for this stable
endomorphism algebra and put

```text
A1=Ext^1(X,X),  B1=Ext^1(Y,Y),
F=Ext^1(X,Y),   H=Ext^1(Y,X),
E=Ext^1(X+Y,X+Y).
```

Both actions on E factor through S because X,Y belong to B. Assume
HH_0(S,E)=0. This follows from current GSC claim 93 when X+Y is the
whole canonical kernel and its stable endomorphism algebra has the
displayed triangular form. It is not asserted for an arbitrary selected
proper corner of a larger canonical kernel.

### 5.2. The two action maps and their reverse products

Let p=f_*:F->A1 and q=f^*:F->B1. The standard length-one bimodule
resolution of the path algebra S gives the Hochschild coefficient
complex

```text
F --epsilon |-> (p(epsilon),-q(epsilon))--> A1+B1.
```

In particular HH_0(S,E)=0 is exactly surjectivity of (p,q).
Associativity of the bimodule actions gives

```text
(f epsilon)f=f(epsilon f).
```

Surjectivity allows p(epsilon) and q(epsilon) to be prescribed
independently. First prescribe q(epsilon)=0, then prescribe
p(epsilon)=0. This proves

```text
A1 f=0,         f B1=0.                                (1)
```

These are the two maps from diagonal Ext into the reverse group H.
No assertion H=0 follows.

### 5.3. The cone calculation

Choose an injective embedding i:Y->I and set

```text
0 -> Y --(f,i)--> X+I -> C -> 0.                        (2)
```

Then C belongs to B. The module calculations below may equivalently be
performed in the injective quotient, since positive Ext from injectives
to objects of B vanishes. No triangulated stabilization is necessary.

Applying Hom(X,-) to (2), surjectivity of p and the higher Ext vanishings
give

```text
Ext_A^{>0}(X,C)=0.
```

Applying Hom(Y,-), (1) makes the map B1->H zero. Therefore

```text
Ext_A^1(Y,C)=H,       Ext_A^{>=2}(Y,C)=0.                (3)
```

The same sequence in degree zero identifies bar Hom(Y,C) with B1:
the preceding map bar End(Y)->bar Hom(Y,X) is onto, and the following
map B1->H is zero. The connecting image of bar Hom(X,C) in F is ker p.
Under these identifications precomposition by f from bar Hom(X,C) to
bar Hom(Y,C) induces q restricted to ker p, which is onto because
(p,q) is onto.

For a direct module version of this last surjectivity, take g:Y->C.
Use q(ker p)=B1 to choose epsilon in ker p whose pullback is the
connecting class of g. Lift epsilon to h:X->C. Then g-hf comes from
a map Y->X+I. Modulo injective factors its X component is f times an
endomorphism of Y. Its image in C therefore extends over (f,i): the
term involving f is replaced by a map through I using (2), and all
injective-factor terms extend by injectivity. The term hf itself
extends via (h,0). Thus Hom(X+I,C)->Hom(Y,C) is onto.

Now apply Hom(-,C) to (2). Since C belongs to B, every positive Ext
from I to C is zero. Using (3) and the preceding surjectivity gives

```text
Ext_A^1(C,C)=0,
Ext_A^2(C,C) is isomorphic to H=Ext_A^1(Y,X),
Ext_A^{>=3}(C,C)=0.                                    (4)
```

Thus in this precise two-type situation C is self-orthogonal if and
only if H=0. The reverse first-Ext group is exactly the remaining
second self-Ext of C; this is a necessary as well as sufficient condition.

If C were injective, Ext^1(C,Y)=0 would split (2), making f a stable
isomorphism. Hence C is noninjective. If pd T=2 and pd X,pd Y<=2,
then pd C<=3. In general the finite bound is

```text
pd C<=max{pd X,pd T,pd Y+1}
```

when its right-hand side is finite. If H=0, a noninjective indecomposable
summand gives the conditional Boundedness and left Auslander--Reiten
witness of Sections 1–4. No canonical occurrence of this
pattern or of H=0 is proved here.

### 5.4. Why more ordinary Hochschild homology does not see H

Relation (1) means no radical action from a diagonal Ext corner enters
H. The other radical actions on H vanish by the idempotent supports.
Consequently H is an S-bimodule direct summand of E, supported in the
same orientation as f and annihilated by rad S on either side.

The length-one Hochschild complex displayed above contains only F and
the two diagonal corners. For the coefficient bimodule H alone both
terms are zero. Therefore

```text
HH_n(S,H)=0 for every n>=0.
```

Also HH_1(S,E)=ker(p,-q). Thus even a successful transfer of
HH_1(A,L)=0 would only make (p,q) an isomorphism; it would not remove
H. The reverse group is invisible to every ordinary Hochschild homology
group of this triangular stable endomorphism algebra. Controlling its
canonical occurrence requires an additional argument.

## Canonical implications

This gives a way to extract a self-orthogonal module without first finding
a rigid direct summand of the canonical Gorenstein-symmetry kernel.
The canonical kernel has the required higher Ext vanishing. In the
stated two-type triangular case, its trace vanishing supplies the map
hypotheses and the construction leaves exactly the reverse first Ext in
degree two. Neither this canonical endomorphism pattern nor vanishing
of that reverse group has been established. No Boundedness, Auslander–Reiten or Gorenstein-symmetry resolution
follows without that missing occurrence.
