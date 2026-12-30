# Good Loewy-two ideals force a terminal Betti equality

Date: 2026-09-16T21:18:39+09:00
Agent: /root
Status: proved/agent

## Statement

Use the right-module setup of
[the projective-incidence note](2026-09-16-210820-terminal-ideals-as-projective-incidence.md).
Thus A is split basic, has two simples, no loops, and global dimension four,
with unique top Ext corner Ext^4(T_a,T_d). The right projective P_a is the
longer one and P_d is the shorter one. Put M=rad P_d, so pd M=2, and define

    kappa=dim Ext^2(T_d,T_a),
    x=dim Ext^3(T_a,T_a),
    y=dim Ext^3(T_d,T_d),
    m=dim Ext^4(T_a,T_d).

All four integers are positive by the terminal Ext diamond. Let H<=M be a
nonzero Loewy-two module with top T_a^t and radical T_d^r. Then

    r kappa >= t x,       r y >= t m.                 (1)

If pd H<=2, both inequalities are equalities. Consequently existence of
any such good H, even with several top generators, requires

    kappa m = x y.                                    (2)

When (2) holds, the multiplicities of every good H have the form

    t = j y/gcd(m,y),       r = j m/gcd(m,y),   j>=1.   (3)

For a cyclic ideal t=1, this recovers y|m. For several generators that
divisibility is unnecessary, but the terminal equality (2) remains.

## Proof

Since H is a submodule of M and pd M=2, dimension shifting gives

    Ext^3(H,T_a) ~= Ext^4(M/H,T_a)=0.

The last equality uses the unique top Ext target T_d. Also
Ext^3(T_d,T_a)=0: the terminal projectives in the projective-dimension-three
resolution of T_d are copies of the shorter P_d.

Apply Ext(-,T_a) to

    0 -> T_d^r -> H -> T_a^t -> 0.

The resulting map

    Ext^2(T_d^r,T_a) -> Ext^3(T_a^t,T_a)

is surjective, proving the first inequality in (1). Applying Ext(-,T_d)
gives the second inequality exactly as in the preceding note.

Now assume pd H<=2. Then Ext^3(H,T_d)=0, so the second map

    Ext^3(T_d^r,T_d) -> Ext^4(T_a^t,T_d)

is an isomorphism and ry=tm.

We also have Ext^2(H,T_a)=0. If pd H<2 this is automatic. If pd H=2,
the last term of its minimal projective resolution cannot contain P_a:
a map from the longer projective into the radical of any projective
module kills its nonzero deepest radical layer and cannot be an injection.
Thus the terminal term is a sum of P_d and has no Hom to T_a.

The long exact sequence with target T_a now makes the first displayed map
injective as well as surjective. Hence r kappa=tx. Eliminating r/t gives
(2), and reducing the fraction m/y proves (3).

No multiplication-generation assertion, canonical twisted model, or
choice of composition flag is used in this proof.

## Relation to the existing terminal-cut argument

For a good cyclic cut, Claims 51 and 57 already imply
m=ry and x=r(C+q), where kappa=C+q in their notation. Thus (2) is
implicit in the old cyclic formulas. The new points are the elementary
ordinary-module proof and the fact that allowing several top generators
does not evade this equality.

For example, the formal shell in Claim 48 has

    kappa=17,       x=18,       y=21,       m=14,

so kappa m=238 differs from xy=378. It cannot admit any good Loewy-two
ideal of the indicated form, regardless of the number of top generators.
This is a conditional obstruction to realizing those extra module
properties, not a proof that the formal shell itself cannot be realized.

The infinite formal family in Claim 57 has kappa=x and m=y and therefore
passes (2). It remains a useful test of arguments intended to go beyond
terminal numerical data.

## Current decision

Before investing in the projective incidence locus, one must either derive
(2) from the negative-determinant algebra hypotheses or develop an argument
that also handles its failure. The assumption that a suitable cyclic ideal
must exist cannot be treated as a harmless choice of flag.

A good ideal with several generators remains useful on the equality locus,
but it does not bypass the entire issue. To use it for the determinant,
the extension-lifting argument would also have to be proved for those larger
cuts.

## Canonical implications

- Strengthen the necessary ideal-existence test in Claim 59 to (2), for
  cyclic and noncyclic Loewy-two ideals alike.
- Keep the full conjecture and both the equality and nonequality branches
  open. An inequality between these four dimensions does not itself
  contradict finite global dimension or determinant negativity.
