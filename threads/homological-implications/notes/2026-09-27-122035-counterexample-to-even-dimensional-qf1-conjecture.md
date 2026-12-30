# A 21-dimensional counterexample to the even-dimensional QF-1 conjecture

Date: 2026-09-27T12:20:35+09:00
Agent: /root/fresh_candidates (construction and certificate); /root (recording)
Evidence: proved/agent, with a finite QPA certificate over GF(3).
The symbolic argument below works over every field. It has not been
independently audited or owner-checked.

## Exact target and conclusion

Cruz–Marczinzik, *An Auslander–Buchsbaum formula for higher Auslander
algebras and applications*, arXiv:2502.08422v2, Conjecture 4.8, predicts
that a higher Auslander algebra of even global dimension with
pd tau_g(DA) <= g-1 is QF-1. It is the implication (3) => (1) in their
Conjecture 4.1. The TeX labels are `conjecturesmaller` (lines 672–677)
and `mainconjecture` (553–566) in
`references/items/arxiv/2502.08422v2/source/QF-1_higher_Auslandershort.tex`.
The numbering is also displayed in the primary arXiv HTML:
https://arxiv.org/html/2502.08422v2.

For every field k, the algebra A constructed below is connected and has

    dim_k A = 21,
    gl.dim A = dom.dim A = 4,
    tau_4(DA) = S_1 direct_sum S_2,
    pd S_1 = pd S_2 = 3,

but A is not QF-1. Hence both Conjectures 4.8 and 4.1 are false, already
over C or F_2. These are two formulations of the same conjectural criterion,
not two independent campaign resolutions.

We use finite-dimensional right modules and compose paths in traversal order.
Write P_i=e_i A, S_i=top P_i, and I_i=D(Ae_i).

## Presentation and path basis

The arrows of Q are

    u:1->5,   v,w:2->4,   x:3->2,
    y:4->1,   z:4->3,     t:5->2.

Let A=kQ/I, where

    vy = wz = xv = tw = utv = wyu = 0,
    zx = yut.                                             (1)

Here is a basis, grouped by starting vertex:

| Projective | Basis |
|---|---|
| P_1 | e_1, u, ut |
| P_2 | e_2, v, w, vz, wy |
| P_3 | e_3, x, xw, xwy |
| P_4 | e_4, y, z, yu, yut |
| P_5 | e_5, t, tv, tvz |

To prove this without an independence assumption, orient the seven
relations as the six displayed zero reductions and zx -> yut.
The only overlap ambiguities involving zx are wzx and zxv.
The first reduces either through wz=0 or to wyut=0; the second reduces
to yutv=0 or through xv=0.
No leading word of length three ends in z or starts in x, so there
are no further overlaps with zx. Zero-versus-zero ambiguities agree.
The replacement does not create a new zx, and there is no zx self-overlap.
Thus reduction terminates and is confluent, and the irreducible paths
are exactly those in the table. In particular I is admissible, J^4=0,
and dim A=21.

Equivalently one can avoid rewriting language by defining the five right
modules with the displayed basis and path multiplication, with the single
nontrivial replacement z*x=yut in P_4; their actions satisfy (1).
They give matching lower bounds for the spanning sets.

There is an anti-involution theta given on vertices by

    theta=(1 5)(2 4),  theta(3)=3,

and on arrows by

    theta(u)=u, theta(v)=w, theta(w)=v,
    theta(x)=z, theta(z)=x, theta(y)=t, theta(t)=y.

It reverses products. It exchanges the pairs of zero relations vy,tw;
wz,xv; and utv,wyu, and fixes zx-yut. Thus it induces an exact duality
F on right modules satisfying F(P_i)=I_theta(i) and F(I_i)=P_theta(i).

## Minimal simple resolutions

All maps below are right-module maps given by left multiplication by the
displayed paths. A row (a,b) sends (r,s) to ar+bs. A column sends r to
the displayed tuple. Every entry is radical, so these resolutions are
minimal.

For S_1:

    0 -> P_1 --y--> P_4 --tv--> P_5 --u--> P_1 -> S_1 -> 0.

For S_3:

    0 -> P_1 --y--> P_4 --v--> P_2 --x--> P_3 -> S_3 -> 0.

For S_4:

    0 -> P_1 --y--> P_4 --v--> P_2 --(ut,-x)^T-->
    P_1 + P_3 --(y,z)--> P_4 -> S_4 -> 0.

For S_5:

    0 -> P_2 --(x,-t)^T--> P_3 + P_5 --(z,yu)-->
    P_4 --w--> P_2 --t--> P_5 -> S_5 -> 0.

For S_2:

    0 -> P_2 --(0,x,-t)^T--> P_1 + P_3 + P_5
      --[[y,0,0],[0,z,yu]]--> P_4 + P_4
      --(v,w)--> P_2 -> S_2 -> 0.

For clarity, the kernel calculations establishing exactness are:

* ker(P_5 --u--> P_1)=tvA; ker(P_4 --tv--> P_5)=yA;
  the map P_1 --y--> P_4 is injective.
* ker(P_2 --x--> P_3)=vA and ker(P_4 --v--> P_2)=yA.
* ker(y,z)=(ut,-x)A. The map P_2 -> (ut,-x)A has kernel vA.
* ker(P_2 --t--> P_5)=wA, and
  ker(P_4 --w--> P_2)=K:=span{z,yu,yut}.
  The map (z,yu):P_3+P_5 -> K is onto with kernel (x,-t)A,
  which is isomorphic to P_2.
* ker(v,w)=yA in the first P_4 summand, direct_sum K in the second.

Each assertion follows by applying the map to the listed projective bases.
For example, (x,-t)A has independent basis

    (x,-t), (0,-tv), (xw,0), (0,-tvz), (xwy,0),

the images of e_2,v,w,vz,wy. Thus it is P_2, in every characteristic.
These resolutions give

    (pd S_1,pd S_2,pd S_3,pd S_4,pd S_5)=(3,3,3,4,4),

so gl.dim A=4.

## Injectives and dominant dimension

The basis table gives

    I_1=P_3,  I_2=P_4,  I_3=P_5.                       (2)

Indeed P_3,P_4,P_5 have respective simple essential socles S_1,S_2,S_3
and dimensions dim Ae_1=4, dim Ae_2=5, dim Ae_3=4.
The other injectives have the presentations

    I_4 = coker[(xw,tv)^T:P_4 -> P_3+P_5],
    I_5 = P_4/zA.                                      (3)

For the first equality, the quotient has basis represented by
e_3,x,e_5,t,xw, with tv=-xw. These actions identify it with D(Ae_4),
whose dual path basis comes from e_4,v,w,xw,tv. The second equality
is the uniserial module on 4 --y--> 1 --u--> 5, which is D(Ae_5).
The injective I_4 has nonsimple top S_3+S_5; I_5 has top S_4 but
dimension three, whereas dim P_4=5. Thus neither is projective.

The projectives P_1,P_2 are not injective: P_1 is a proper submodule of
I_2 under multiplication by y, while P_2 has socle S_1+S_3.
Consequently the projective-injectives are exactly P_3,P_4,P_5.

The following are minimal projective resolutions of (3):

    0 -> P_1 --y--> P_4 --tv--> P_5 --yu--> P_4
      --(xw,tv)^T--> P_3+P_5 -> I_4 -> 0,              (4)

    0 -> P_2 --(x,-t)^T--> P_3+P_5 --(z,yu)--> P_4
      --xw--> P_3 --z--> P_4 -> I_5 -> 0.              (5)

For (4), the kernel of (xw,tv)^T is yuA; the kernel of multiplication
by yu from P_5 is tvA. For (5), ker(P_3 --z--> P_4)=xwA and
ker(P_4 --xw--> P_3)=K. The remaining kernels were computed above.

Apply F to (4) and (5). Using (2), the minimal injective coresolutions
of the noninjective projectives have successive terms

| Module | I^0 | I^1 | I^2 | I^3 | I^4 |
|---|---|---|---|---|---|
| P_1 | I_2 | I_3 | I_2 | I_1+I_3 | I_4 |
| P_2 | I_1+I_3 | I_2 | I_1 | I_2 | I_5 |

The first four terms are projective and the last is not. Hence
dom.dim P_1=dom.dim P_2=4, and dom.dim A=4. Combined with gl.dim A=4,
this proves that A is a higher Auslander algebra of even global dimension.

## The higher translate

Here tau_4=tau Omega^3 and tau=DTr, as in the source.
By (4), Omega^3 I_4=tvA. Its minimal presentation is

    P_1 --y--> P_4 -> tvA -> 0.

After applying Hom_A(-,A), its transpose is

    Ae_1 / Ay = the simple left module at vertex 1.

Indeed Ae_1 has basis e_1,y,wy,xwy and Ay spans its radical.
Therefore tau_4 I_4=S_1.

By (5), Omega^3 I_5=K, with minimal presentation

    P_2 --(x,-t)^T--> P_3+P_5 -> K -> 0.

Its transpose is Ae_2/(Ax+At), the simple left module at vertex 2:
Ae_2 has basis e_2,x,t,ut,yut and Ax+At spans its radical.
Thus tau_4 I_5=S_2. The three remaining injectives are projective, so
their higher translates vanish. Consequently

    tau_4(DA)=S_1+S_2,     pd tau_4(DA)=3.              (6)

No stable-category identification is substituted for an actual module here.

## Failure of QF-1

Let X be the module of dimension vector (1,0,0,0,1) with u acting as the
identity and every other arrow acting as zero. It satisfies (1), has
End_A(X)=k, and is indecomposable. Its top is S_1 and its socle is S_5.
Its projective cover is P_1, which is not injective; its injective envelope
is I_5, which is not projective. Hence

    codom.dim X = dom.dim X = 0.

Morita's criterion, stated as Theorem 2.2 (`moritatheorem`, TeX 302–309)
in Cruz–Marczinzik, says that a positive-dominant-dimension QF-1 algebra
has positive dominant or codominant dimension on every indecomposable
module. Thus A is not QF-1. This is the only literature input needed
to convert the explicit module obstruction to the ring-theoretic QF-1
condition. The source's Theorem 4.13 supplies an alternative: e_1A and
Ae_5 are noninjective but e_1Ae_5 contains u.

Equations (6) and gl.dim A=dom.dim A=4 now refute the exact conjecture.

## Source eligibility and provenance

The local settled-conjecture index and canonical ledgers/claim catalogs
were searched by paper identifier, authors, QF-1, and the distinctive
statement. No internal closure or separate active allocation was found.
The official arXiv page, checked 2026-09-27, still gives v2 (19 Feb 2025)
as latest. A two-provider forward-citation query completed successfully:
Semantic Scholar returned three citing works and OpenAlex none. The three
works are arXiv:2604.19582, 2508.18398, and 2508.19079. All are local;
their relevant source occurrences do not settle this conjecture. Focused
current public searches for the title, QF-1, higher Auslander, and the
conjectural criterion found no matching settlement. This is a dated
eligibility check, not a guarantee of publication priority.

The constructing agent found the example by examining End_B(M), where
M is a basic additive generator of add(B+DB), for the eight-dimensional
algebra with arrows a:1->2,b:1->3,c:2->1,d:3->1
and every length-two path except da zero. QPA produced the presentation
above; the proof presented here uses the explicit presentation directly.
The search and this direct proof are by /root/fresh_candidates. Parent
/root located supporting literature on trivial higher cluster tilting,
and /root/homological_candidates briefly explored an independent
construction strand; neither independently audited this witness.

## Finite verification package

`experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py`
constructs this one fixed presentation using Python QPA,
checks the certificate's simple projective resolutions and the injective
coresolutions of projectives, computes the two higher translates, and checks X.
It never reruns the discovery search. The certificate is
`data/homological-implications/cruz-marczinzik-qf1-counterexample.json`.
The exact numerical scope is GF(3), QPA Rust Python package 0.1.0.
The proof above separately establishes the field-independent statement.

Generation:

    uv run python experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py --write data/homological-implications/cruz-marczinzik-qf1-counterexample.json

Checking:

    uv run python experiments/homological-implications/cruz_marczinzik_qf1_counterexample.py data/homological-implications/cruz-marczinzik-qf1-counterexample.json

The constructing agent ran the latter command successfully on 2026-09-27:

    PASS: fixed GF(3) witness has dimension 21, global=dominant=4, pd tau_4(DA)=3,
    and a brick with dominant=codominant=0 (projective=injective dimension 4).
    All recorded finite resolution and translate tables match the certificate.

This is a required constructing-agent certificate check, not an independent
audit. The scratch discovery outputs are not durable evidence.

## Canonical implications

Homological-implications claim 189 records the field-independent refutation.
The two printed formulations, Conjectures 4.1 and 4.8, enter the settled-target
index as one resolution. The fifth September 27 campaign is complete at
constructing-agent level; no independent audit, lead recheck, owner checking
or publication-priority certification is claimed. No manuscript was edited.

The [computation manifest](../../../results/homological-implications/cruz-marczinzik-qf1-counterexample.md)
records the local certificate, regeneration command and exact finite scope.
The argument above is preserved from the constructing agent without a lead
proof replay. Only metadata, source paths and wording were normalized.
