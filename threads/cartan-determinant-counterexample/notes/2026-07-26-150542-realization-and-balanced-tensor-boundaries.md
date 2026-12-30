# Ordinary-realization and balanced-tensor boundaries

Date: 2026-07-26T15:05:42+09:00
Agent: codex, with independent constructions by internal agents
`loewy_overlap_bridge` and `yoneda_surplus_compatibility`
Status: proved/agent

## Strict `A_infinity` identities do not couple the two relation families

In the two-plus-one shape, let `E` be the three-object semisimple category,
with left peak `l` and right peaks `r,s`.  Choose

```text
X_j:j->l in degree 1,       j in {r,s},
Y_i:l->i in degree 2,       i in {r,s},
```

and form the graded tensor category

```text
S=T_E(X direct-sum Y).
```

Every degree-three path from a right peak `j` to a right peak `i` has the
unique form `X_jY_i`, so multiplication is an isomorphism

```text
X_j tensor Y_i -> S^3(j,i).                        (1)
```

This realizes the perfect terminal products and their complete
three-step replication.

Let `P` be an arbitrary degree-two bimodule supported on the four
same-side peak endpoints and set

```text
H_B=S semidirect (S tensor_E P),
```

where the induced ideal is square-zero and its right `S`-action is through
the augmentation.  This is an associative graded category containing
arbitrary old same-side relation surpluses.  Those classes recur after
degree-three prefixes, while (1) remains perfect.

There is a concrete negative numerical package.  Take

```text
dim X_r=dim X_s=3,
dim Y_r=dim Y_s=1,
dim P(r,r)=dim P(s,s)=1,
dim P(r,s)=dim P(s,r)=3.
```

After adjoining two degree-one arrows from `l` to each right peak and four
degree-two loops at `l` as a further square-zero ideal, the finite
degree-three side has

```text
B_1=[[0,2,2],
     [3,0,0],
     [3,0,0]],

B_2=[[4,0,0],
     [0,1,3],
     [0,3,1]],

B_3=[[0,2,2],
     [0,0,0],
     [0,0,0]].
```

Hence

```text
E_A=I-B_1+B_2-B_3
   =[[ 5,-4,-4],
     [-3, 2, 3],
     [-3, 3, 2]],

C_A=E_A^(-T)
   =[[5,3,3],
     [4,2,3],
     [4,3,2]],

det C_A=-1.                                        (2)
```

The peak minors, exact Cartan factorizations, Claim 189 inequalities,
perfect products, replication matrix, and Claim 199 relation separation
all hold.  Killing `Y_r,Y_s` gives the formal `H_B->H_A` relation map.
Equipping both categories with ordinary multiplication and zero higher
operations makes them strict minimal `A_infinity` categories satisfying
every Stasheff identity.

This is not the Ext category of an ordinary algebra.  Indeed (2) has total
Cartan dimension `29`, already excluded by Claim 177.  More intrinsically,
minimal relations of a bound-quiver algebra must be jointly detected by
the Taylor maps

```text
m_q:(Ext^1)^(tensor q)->Ext^2.
```

The strict model deliberately leaves `Y` and `P` undetected.  It proves
that the missing condition is ordinary-algebra realization—relation
generation together with radical valuations and finite Loewy geometry—not
another formal Stasheff identity.

## The peak-corner top tensor need not inject

Delete a singleton left peak `l` and use Claim 184's notation

```text
Gamma=fAf,        M=fAe_l,        N=e_lAf,
T_l=Te_l subset M,
K=ker(N tensor_Gamma M -> e_lAe_l).
```

The tempting map

```text
(N/NJ(Gamma)) tensor_E T_l -> N tensor_Gamma M     (3)
```

need not be injective.  The long exact sequence associated to
`0->T_l->M->M/T_l->0` gives the exact kernel

```text
ker(3) isomorphic to coker[
 Tor_1^Gamma(N,M) -> Tor_1^Gamma(N,M/T_l)].         (4)
```

The image of (3) lies in `K`, and Claim 184 gives `dim K=b_l`, but (4)
shows that terminal perfection does not imply

```text
sum_r R(r,l)t_(r,l)<=b_l.
```

There is an actual counterexample to that proposed implication over every
field.  Take the unit-weight directed-cycle algebra from Claim 188:

```text
1 --a--> 2 --b--> 3 --c--> 1,
A=kQ/(ba,ac),
T=k(cb).
```

With left peak `l=2`, deleting `l` gives

```text
Gamma=k(3 --c--> 1),
M=span{b,cb}=Gamma e_3,
T_l=k(cb),
N=ka.
```

Then

```text
N tensor_Gamma M=0,
(N/NJ) tensor_E T_l=k(a tensor cb),
b_l=dim Ext_A^2(S_l,S_l)=0,
Tor_1^Gamma(N,M)=0,
Tor_1^Gamma(N,M/T_l)=k.
```

Thus (4) is nonzero even though the top repair is terminal-perfect.  The
example has determinant `+1`, so it does not settle the negative branch;
it proves that a new negative-corner theorem would be needed to kill (4).

## Canonical implications

- Bare associativity and all formal minimal Stasheff identities are now a
  closed coupling route.
- Claim 184's free-tensor derived quotient does not make the top-socle
  tensors inject into its multiplication kernel.
- The surviving target is ordinary relation realization at shared radical
  valuations, or a new theorem forcing the Tor map in (4) to be onto under
  specifically negative peak-corner hypotheses.
