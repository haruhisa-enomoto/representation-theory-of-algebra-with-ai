# Homogeneous categories under representation and tau-tilting finiteness

Date: 2026-09-05T13:39:22+09:00
Agent: Codex (GPT-6)

Status: proved/literature for the module-category characterization below;
proved/agent for the elementary deductions and examples. These deductions
are not claimed as novel. The owner supplied the module-category argument
and clarified its relevance to the finite cases.

## The precise distinction

Let A be finite-dimensional over an algebraically closed field k. If A
is tau-tilting finite, every wide subcategory is functorially finite and
therefore is equivalent to a finite-dimensional module category. In
particular, for a brick B,

    E(B) equivalent to mod R_B

for a finite-dimensional basic local k-algebra R_B, with B corresponding
to its unique simple. Locality does not imply that R_B is Nakayama.

If A is representation-finite, so is E(B): a wide subcategory is closed
under direct summands and is full, so its intrinsic indecomposables are
ambient indecomposables. Consequently R_B is representation-finite and
local. Over k this forces

    R_B isomorphic to k[t]/(t^N), for some N>=1.           (1)

For completeness, if dim(rad R_B/rad^2 R_B)>=2, R_B has a quotient
k[x,y]/(x,y)^2. This quotient has infinitely many pairwise nonisomorphic
indecomposables of dimension two: x acts as a fixed nonzero nilpotent
Jordan block J, and y as lambda J, for lambda in k. An isomorphism must
commute with J and then forces equality of lambda. Thus the radical has
at most one generator modulo its square. With zero generators R_B=k;
with one, a lift t generates R_B as a k-algebra by nilpotence and Nakayama's
lemma. Its defining ideal in k[t] is (t^N). This proves (1).

Conversely, any finite-dimensional local k-algebra R can occur in the
tau-tilting-finite case: take A=R and B its simple. Then E(B)=mod R.
There are only two torsion classes, since a nonzero torsion class contains
B as a quotient and hence contains all modules by extension closure.
Thus R is tau-tilting finite. In particular k[x,y]/(x,y)^2 gives a
rank-one module category which is not Nakayama; its simple has
self-extension dimension two.

## Consequence for the proposed uniform question

Under tau-tilting finiteness, the uniform ambient brick set of any E(B)
is finite simply because A has finitely many bricks. Equivalently there
are already only finitely many ambient torsion radicals. No application
of our pointwise finiteness theorem is needed for this conclusion.
The existence question in claim 55 is therefore automatic in both
finite settings emphasized by the owner and is not a new target there.

What remains structural is the embedding and interaction of these local
categories. Even E(B)=mod k does not determine ambient filtrations:
over k(1->2), a simple has one brick chain filtration, whereas P_1 is
also a brick with E(P_1)=add(P_1) equivalent to mod k and has the two
types (P_1) and (S_2,S_1). Thus the intrinsic category and its ambient
refinement theory are different data, already in representation-finite
type. Exact replacement rules and comparison of embedded homogeneous
factors remain possible directions; mere existence of finite tests does not.

## Literature locators

- Haruhisa Enomoto and Arashi Sakai, *ICE-closed subcategories and wide
  tau-tilting modules*, arXiv:2010.05433v2, `source/arxiv-source.tex`,
  Lemma `lem:fwide`, lines 998--1002: a wide subcategory is functorially
  finite iff it has an Ext-progenerator iff it is a module category of
  an artin algebra. Line 990 recalls tau-tilting finiteness iff all
  torsion classes are functorially finite iff there are finitely many.
- Sota Asai, *Semibricks*, arXiv:1610.05860v5,
  `source/arxiv-source.tex`, lines 1997--2006 identify left finiteness
  through the generated torsion class; lines 2096--2116 realize these
  wide categories as finite-dimensional module categories; lines
  2177--2194 prove their functorial finiteness. Under tau-tilting
  finiteness these results apply to every wide subcategory.

## Canonical implications

Claim 55 retains its general statement. Its uniform-finiteness existence
question is automatic under tau-tilting finiteness, and the ledger now
records this limitation in light of the owner's emphasis on finite type.
