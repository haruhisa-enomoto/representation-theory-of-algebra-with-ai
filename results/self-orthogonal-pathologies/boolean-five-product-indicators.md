# Product indicators on the Boolean lattice of rank five

Date: 2026-12-05T11:10:51+09:00

Status: verified-computationally for all 23,218 connected convex supports that are products across at least one nontrivial partition of the five coordinates.

The computation uses the integral Euler pairing and ordinary Hom dimensions of the constant-line representations of these supports. Of the supports, 19,763 have self-Euler pairing one. There are 48,907,757 unordered pairs passing the two ordered Hom–Euler equalities. In their directed Hom graph each prospective cycle in a mutually compatible family is removed by a four-round check of return paths in the common compatibility graph. This proves the sharp bound of 32 over any field for families of these product indicators. [Proof](../../threads/self-orthogonal-pathologies/notes/2026-12-05-111051-the-sharp-bound-for-factorizable-convex-indicators-on-the-five-cube.md)

From the repository root, run the following with g++ and the repository Python environment. The program constructs all supports from coordinate partitions, checks the Hom and Euler tests, and verifies the successive cycle counts. It builds the two C++ programs in a temporary directory.

```sh
uv run experiments/self-orthogonal-pathologies/boolean_five_product_indicators.py --output data/self-orthogonal-pathologies/boolean-five-product-indicators.json
```

The JSON records the exact component counts and the numbers of tested and retained directed-pair orbits in every round. [Census driver](../../experiments/self-orthogonal-pathologies/boolean_five_product_indicators.py) · [Pair graph](../../experiments/self-orthogonal-pathologies/boolean_five_product_compatibility.cpp) · [Cycle check](../../experiments/self-orthogonal-pathologies/boolean_five_product_cycles.cpp)
