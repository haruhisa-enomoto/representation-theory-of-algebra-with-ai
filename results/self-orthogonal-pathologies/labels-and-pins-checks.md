# Labels, the two-layer Kronecker pencil and sl₂: three exact checks

Date: 2026-12-05T21:53:14+09:00
Agent: Claude Fable 5.2
Status: verified-computationally over ℚ for the finite lists of modules and degrees stated below

The [note](../../threads/self-orthogonal-pathologies/notes/2026-12-05-215314-the-trace-gluing-as-two-layers-of-a-pencil-of-deformed-preprojective-algebras.md) reads the trace gluing as two layers of a pencil of deformed preprojective algebras. These checks test its three statements on small ordinary algebras with QPA. Modules are right modules, and each entry lists the dimensions of Hom, Ext¹, Ext², … for an ordered pair (row, column).

## Twisted labels on k[x]/(x²)

The algebra has vertices 0,1, a loop x at each vertex with x²=0, and arrows al, be:0→1 with al·x=x·al and be·x=q·x·be. Its dimension is 8. The module W(κ) has one-dimensional spaces, x=0, al=1 and be=κ. The predicted table has a 1 in degree n for the pair (W(κ),W(κ′)) for each i in {n,n−1} with κ′=κqⁱ.

| q | κ | Degrees | Result |
|---|---|---|---|
| 2 | 1, 2, 4, 3, 5, 7 | 0 to 6 | equal to the prediction: the diagonal is 1100000; (1,2) and (2,4) give 0110000; (1,4) gives 0011000; every other pair is zero |
| 1 | 1, 2, 3 | 0 to 6 | equal to the prediction: the diagonal is 1222222, every other pair is zero |
| −1 | 1, 2, 3 | 0 to 6 | equal to the prediction: the diagonal is 1111111, every other pair is zero |

## Two layers of the pencil of the Kronecker quiver

Vertices (v,l) for v=0,1 and l=0,1. Arrows x₁,x₂:(0,l)→(1,l), reversed arrows t₁,t₂:(1,0)→(0,1), and label arrows a_v,b_v:(v,0)→(v,1) commuting with x₁,x₂, with t₁x₁+t₂x₂=−a₀ and x₁t₁+x₂t₂=−b₁ as operators. After eliminating a₀ and b₁ the quotient is admissible. Its dimension is 28 and its global dimension is 2.

The modules are the lifts of the preprojective modules P₀,…,P₆ and the preinjective modules I₀,…,I₆, with the explicit reversed arrows of the note. The program checks the two deformed preprojective relations exactly before building each module. For all 196 ordered pairs and degrees 0 to 4 the table equals the reflection formula: the diagonal is 10000, and for different modules Z,Z′ the entry is (0, dim Ext¹(X′,X), dim Hom(X′,X), 0, 0) for the underlying Kronecker modules.

## The relations of sl₂

For the lifts of P₁,…,P₆ the operators e=t₁x₂, f=t₂x₁, h=t₁x₁−t₂x₂ on the source space satisfy [e,f]=h, [h,e]=2e, [h,f]=−2f exactly. The matrix of h is diagonal with entries 1−n,…,n−1, the operators e and f connect neighbouring eigenvectors with nonzero coefficients, and ef+fe+h²/2 is the scalar (n²−1)/2.

Reproduce from the repository root. The run took 3 seconds.

```sh
uv run python experiments/self-orthogonal-pathologies/labels_and_pins_checks.py --nmax 6 --output data/self-orthogonal-pathologies/labels-and-pins-checks.json
```

The run used qpa-rust 0.2.1. The program asserts each comparison, so a disagreement stops it. The JSON records all tables. Its SHA-256 is da332cb81350b886a9d00663f77aaa4d88623a53d0faa475fb957507b41d10d0.
