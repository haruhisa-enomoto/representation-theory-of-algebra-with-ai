# Ringel--Zhang generator-cogenerator diagnostic

Date: 2026-07-21T22:15:30+09:00
Agent: codex

## Result

For the Ringel--Zhang algebra `A=Lambda(2)^op` over `Q` and its module
`M=M(2)`, QPA gives two sharply different endomorphism algebras.

The naive algebra `End_A(A⊕M)` fails the necessary 1-Gorenstein gate. After
including the unique indecomposable injective right `A`-module `I`, the true
generator-cogenerator algebra

```text
End_A(A direct-sum I direct-sum M)
```

passes that gate. One of its three indecomposable injectives is projective.
The other two remain nonprojective through degree three, with syzygy dimension
sequences `14,16,29,76` and `10,20,55,113`. The shared classifier is therefore
unresolved rather than a counterexample certificate.

Exact commands, QPA conventions, dimension vectors, and artifact hashes are
in
[`ringel-zhang-generator-cogenerator-q2.md`](../../../results/ar-map-counterexample/ringel-zhang-generator-cogenerator-q2.md).

This creates no durable exclusion claim. It is a structured open lead. The
next attack should connect the growing end-algebra resolutions to the
Ringel--Zhang parameter-shift theorem or use original GAP/QPA for targeted
rational decomposition; deeper blind whole-resolution computation showed
poor resource scaling and was not treated as evidence.
