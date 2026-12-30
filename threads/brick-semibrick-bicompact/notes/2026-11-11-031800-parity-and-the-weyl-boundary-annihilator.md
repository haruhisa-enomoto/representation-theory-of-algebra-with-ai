# Parity and the Weyl boundary annihilator

Date: 2026-11-11T03:18:00+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be the 15-dimensional Weyl window over an algebraically closed
field k of characteristic zero. Modules are right modules, with paths
in traversal order. Put I=k(t_1t_2), a one-dimensional two-sided ideal.
Use the grading

    deg t_i=0,  deg x_i=1,  deg y_i=-1.                  (1)

Canonical labels are gradable by Claim 172. Their projective symmetry
actions come from the compatible common action in Claim 176. The
[scalar-top theorem](2026-11-11-030815-scalar-top-symmetry-forces-cyclic-weyl-bricks.md)
handles a single top degree; this note handles a single top parity.

## Results

Let D be a canonical label generated at vertex 0.

1. If all degrees of its top have the same parity in (1), then either
   D=P_0 or DI=0. The number of generators is unrestricted.
2. If dim D_0=2, then DI=0. Its two top degrees differ by exactly two;
   equal degrees would contradict the scalar-top theorem.
3. A bicompact counterexample in the crossed Weyl interval either
   restricts to a bicompact counterexample over the 14-dimensional
   algebra A/I, or has a canonical label with at least three top
   generators and both top parities. In particular, a counterexample
   there whose labels all have at most two top generators descends to
   A/I.

These are a boundary-annihilator reduction and a necessary condition.
Asai for A/I is not proved, and neither alternative is excluded.

## 1. One top parity kills the translation action on the top

Let B be the connected solvable automorphism group

    t -> t,  x -> s x+a t,  y -> s^(-1)y+c x+b t.

On a label D the compatible action of Gamma induces a well-defined
projective action of B, since the kernel of Gamma->B acts by scalars.
The element s=-1 sends x,y to -x,-y and fixes t. If the top degrees
have one parity, this element acts trivially on P(D_0).

It conjugates either translation subgroup to its inverse. Thus the
projective images of a translation at parameters z and -z are equal.
The homomorphism property makes its image at 2z trivial. Characteristic
zero then makes the entire projective translation action trivial.

Set V=D_0 and take the natural cover P_0 tensor V -> D. Every lift of
a translation to Gamma acts by a scalar on V. Consequently its kernel
K is invariant under the natural translations acting on P_0 and
trivially on V; the scalar on V can be discarded. The same reasoning
with s=-1 shows that K is invariant under the sign action on P_0,
again with trivial action on V. A scalar factor on the top is harmless.

We use only these translations and this sign, not a trivial action of
the whole torus on V.

## 2. A nilpotent endomorphism unless I kills D or D=P_0

Write the cover in its three vertex spaces as V,H_1 tensor V,H_2 tensor V,
where

    H_1=span(t,x,y),
    H_2=span(t^2,tx,ty,x^2,xy,y^2),   xy-yx=t^2.

Put U={v : t^2 tensor v belongs to K_2}. The sign separates the two
parts of K_1 with monomials t and x,y. A vector x tensor a+y tensor b
in K_1 gives t tensor a and t tensor b by differentiation along the
two translations. Multiplying these by t gives a,b in U. A vector
t tensor v in K_1 likewise gives v in U. Hence

    K_1 subset H_1 tensor U.                            (2)

In K_2 the sign separates the part with monomials tx,ty from the part
with t^2,x^2,xy,y^2. Differentiating the former part shows that both
its coefficients lie in U. Applying the second derivatives
partial_x^2, partial_x partial_y and partial_y^2 to the latter part
shows that its x^2,xy,y^2 coefficients lie in U. The t^2 coefficient
can still lie outside U. These operations are valid because the
translation actions on the kernel are the natural ones established
in Section 1.

If 0<U<V, choose a nonzero beta:V->U vanishing on U. Then beta^2=0.
The map 1 tensor beta preserves K: it kills (2) and every coefficient
other than the possible t^2 coefficient, which it sends into t^2 tensor U.
It induces a nonzero square-zero A-endomorphism of D, nonzero already
on its top. This contradicts D being a brick.

If U=0, the same observations force K_1=K_2=0. Thus D=P_0^r, where
r=dim V; the brick condition forces r=1. If U=V, the cover kills
t^2 tensor V, which is precisely DI=0. This proves result 1.

## 3. The two-generator case from SL_2

The full SL_2 acts on the pair (x,y), with t fixed. This action
preserves the Weyl relations and the vertex idempotents. Open orbit
of a canonical label, from Claim 97, makes every twist isomorphic to
that label, just as in the construction of Claim 176.

We spell out the infinitesimal lift to avoid assuming a splitting of
a projective group representation. For each derivation delta in sl_2,
there is a linear operator H_delta on D such that

    H_delta(v a)-H_delta(v)a = v delta(a).               (3)

Indeed the corresponding infinitesimal symmetry direction lies in the
change-of-basis orbit: the symmetry acts on the reduced representation
variety, the orbit is open there, and the orbit map has smooth scalar
stabilizer. Operators satisfying (3) differ by an A-endomorphism and
hence by a scalar. Choose the unique one with trace zero. These choices
are linear in delta. The difference

    [H_delta,H_epsilon]-H_[delta,epsilon]

commutes with A and has trace zero, so it is zero. Thus they form a
representation of sl_2. They preserve vertex components, since the
derivations kill the idempotents.

On a two-dimensional vertex component, an sl_2 representation is either
trivial or has Cartan eigenvalues 1,-1. For completeness, the relations
[H,E]=2E, [H,F]=-2F and [E,F]=H imply tracelessness and nilpotence of E.
If E=0 they force H=F=0. Otherwise choose E with its sole nonzero entry
in the upper right. The first relation makes H upper triangular with
diagonal 1,-1. This proves the assertion without a classification of
larger representations.

The degree operator for (1) satisfies the same compatibility identity
as H_h, for h(x)=x, h(y)=-y and h(t)=0. Their difference is scalar
because D is a brick. Hence its two top degrees are equal or differ
by two. Equal top degrees would make D cyclic by the scalar-top
theorem, contrary to dim D_0=2. They therefore differ by two and
have one parity. Result 1 gives DI=0, since D is not P_0. This proves
result 2.

## 4. Descent of the crossed-interval pair

Normalize a hypothetical bicompact member (T,F) of the crossed interval
so S_1 is in F. The restrictions in Claim 174 give that all lower labels
are generated at vertex 0, while every upper label is generated there
or is S_1 or S_2.

The module P_0 cannot be a label on either boundary of this pair. The
crossed-interval note, Section 3(g), puts both P_0 and its proper
quotient Theta=P_0/(t_1t_2)A in F. Therefore P_0 is not a lower label;
it cannot be an upper label either, since every proper nonzero quotient
of an upper label belongs to T. This uses the recorded cyclic-family
argument, not a new assumption that projectives are always torsion-free.

If all labels generated at 0 have one top parity, result 1 annihilates
them by I; S_1,S_2 are annihilated by I as well. Thus I annihilates both
canonical generators. By Claim 89 the restricted pair over A/I is
bicompact, and functorial finiteness is preserved and reflected. The
original pair is not functorially finite by Claim 174, so neither is
the restricted pair. Since I is one-dimensional, dim A/I=14.

Otherwise some label has both parities. It has at least three top
generators by result 2 and the one-dimensional case. This proves the
alternative in result 3. No general theorem for the quotient A/I is
being used.

## Canonical implications

The scalar-top obstruction now has a parity extension, and the
two-generator case is handled uniformly. A counterexample in the Weyl
interval with at most two generators per canonical label would already
give one over A/I. The remaining Weyl analysis can either treat that
proper quotient or treat mixed-parity top actions of dimension at
least three. Neither branch has been resolved here, and the full
network goal remains open.
