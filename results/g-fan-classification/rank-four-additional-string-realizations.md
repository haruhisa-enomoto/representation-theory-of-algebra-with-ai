# Additional rank-four string realizations

Date: 2026-09-06T10:56:22.383349+09:00
Agent: Codex
Status: verified-computationally, with field transfer proved separately

These 41 explicit string presentations realize distinct connected
candidate fans over every field. Thirteen are absent from the complete
representation-finite quadratic string family, raising the connected
realized count from 268 to 281. Vertices are 0, 1, 2, 3; an arrow `ij` goes from i to j,
and a relation `ijk…` sets that left-to-right path to zero. The permutation
and simultaneous sign transport the stored candidate to the displayed
algebra's projective coordinates. A negative sign is accounted for by
passing to the opposite algebra when realizing the original candidate.

The JSON block is the exact input to the certificate program. It is an
explicit construction list, with no claim to exhaust all string presentations.

```json
[
  {"atlas":69,"arrows":["00","01","12","20","23","31","33"],"relations":["000","001","012","123","200","201","231","333"],"permutation":[1,0,3,2],"sign":1},
  {"atlas":72,"arrows":["00","01","12","21","23","30","32"],"relations":["000","001","012","121","232","300","301","323"],"permutation":[1,0,2,3],"sign":1},
  {"atlas":74,"arrows":["00","01","12","13","20","32","33"],"relations":["000","012","132","133","201","320","332","333"],"permutation":[2,3,0,1],"sign":1},
  {"atlas":244,"arrows":["00","01","10","12","21","23","32"],"relations":["000","010","012","101","121","123","210","212","321","323"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":245,"arrows":["00","01","10","12","21","23"],"relations":["000","010","012","101","123","210","212"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":250,"arrows":["00","01","10","12","23","32","33"],"relations":["000","001","010","100","101","123","232","323","333"],"permutation":[1,0,3,2],"sign":-1},
  {"atlas":328,"arrows":["00","01","10","12","23","32","33"],"relations":["000","010","012","101","123","232","332","333"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":354,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","010","012","101","121","123","210","323"],"permutation":[1,3,2,0],"sign":-1},
  {"atlas":369,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","012","101","121","210","232","323"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":392,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","012","101","121","210","232","321","323"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":393,"arrows":["00","01","10","12","21","23"],"relations":["000","001","012","101","121","210"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":409,"arrows":["00","01","12","13","20","23","31","32"],"relations":["000","001","013","123","131","132","200","201","232","312","320"],"permutation":[1,0,3,2],"sign":1},
  {"atlas":461,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","010","012","100","101","121","123","210","323"],"permutation":[1,3,2,0],"sign":-1},
  {"atlas":618,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","012","101","121","123","210","232","323"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":626,"arrows":["00","01","10","12","21","23"],"relations":["000","012","100","101","121","210"],"permutation":[2,3,1,0],"sign":-1},
  {"atlas":629,"arrows":["00","01","10","12","21","23","32","33"],"relations":["000","001","010","012","101","121","123","210","212","232","321","323","332","333"],"permutation":[0,1,3,2],"sign":1},
  {"atlas":632,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","010","012","101","121","123","210","212","321","323"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":640,"arrows":["00","01","10","12","23","32"],"relations":["000","001","012","101","232","323"],"permutation":[2,3,0,1],"sign":1},
  {"atlas":644,"arrows":["00","01","12","13","21","23","32"],"relations":["000","001","012","121","123","132","213","323"],"permutation":[1,3,2,0],"sign":-1},
  {"atlas":655,"arrows":["00","01","12","21","23","30","32"],"relations":["000","001","012","121","123","230","300","301","323"],"permutation":[1,0,2,3],"sign":1},
  {"atlas":657,"arrows":["01","02","10","13","20"],"relations":["013","101","201","202"],"permutation":[2,3,0,1],"sign":1},
  {"atlas":715,"arrows":["00","01","10","12","23","32","33"],"relations":["000","001","010","012","101","123","232","332","333"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":770,"arrows":["00","01","12","13","20","21","33"],"relations":["000","001","013","121","200","201","212","333"],"permutation":[0,3,1,2],"sign":1},
  {"atlas":780,"arrows":["00","01","12","13","20","21","33"],"relations":["000","001","012","121","200","201","213","333"],"permutation":[1,3,0,2],"sign":1},
  {"atlas":800,"arrows":["00","01","11","12","23","30","32"],"relations":["000","001","012","111","232","300","301","323"],"permutation":[0,2,3,1],"sign":-1},
  {"atlas":852,"arrows":["00","01","10","12","23","31","32"],"relations":["000","001","010","100","101","123","232","312"],"permutation":[1,3,0,2],"sign":-1},
  {"atlas":909,"arrows":["00","01","10","12","22","31","33"],"relations":["000","001","010","100","101","222","312","333"],"permutation":[1,3,0,2],"sign":-1},
  {"atlas":936,"arrows":["00","01","12","21","23","30","32"],"relations":["000","012","121","230","301","321","323"],"permutation":[2,0,1,3],"sign":1},
  {"atlas":940,"arrows":["00","01","10","12","22","23"],"relations":["000","012","100","101","123","222"],"permutation":[1,3,2,0],"sign":1},
  {"atlas":948,"arrows":["00","01","10","12","21","23","33"],"relations":["000","001","010","100","123","210","212","333"],"permutation":[0,1,3,2],"sign":1},
  {"atlas":952,"arrows":["00","01","10","12","21","23","33"],"relations":["000","001","010","100","101","123","212","333"],"permutation":[0,1,3,2],"sign":1},
  {"atlas":975,"arrows":["00","01","10","12","21","23","33"],"relations":["000","001","010","012","100","101","123","212","333"],"permutation":[0,1,3,2],"sign":1},
  {"atlas":1001,"arrows":["00","01","11","12","23","30","32"],"relations":["000","001","012","111","123","232","300","301"],"permutation":[0,2,3,1],"sign":-1},
  {"atlas":1159,"arrows":["00","01","10","12","32","33"],"relations":["000","012","100","101","333"],"permutation":[0,1,3,2],"sign":-1},
  {"atlas":1425,"arrows":["00","01","12","13","20","23","31"],"relations":["000","001","012","123","200","201","231","313"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":1784,"arrows":["00","01","12","21","23","30","32"],"relations":["000","001","012","121","230","300","321","323"],"permutation":[0,1,3,2],"sign":-1},
  {"atlas":1949,"arrows":["00","01","12","21","23","30","32"],"relations":["000","001","012","121","230","300","301","321","323"],"permutation":[0,1,3,2],"sign":-1},
  {"atlas":1950,"arrows":["01","02","10","13","20"],"relations":["013","101","102","202"],"permutation":[3,2,1,0],"sign":-1},
  {"atlas":4695,"arrows":["00","01","10","12","23","31","32"],"relations":["000","001","010","100","101","232","312","323"],"permutation":[1,3,0,2],"sign":1},
  {"atlas":9341,"arrows":["00","01","12","13","20","23","31","32"],"relations":["000","001","013","123","131","132","200","201","231","232","312","313","320"],"permutation":[0,1,3,2],"sign":-1},
  {"atlas":12383,"arrows":["01","12","23","30"],"relations":["01230","12301","23012","30123"],"permutation":[0,1,2,3],"sign":1}
]
```

## Regeneration and verification

```sh
uv run python experiments/g-fan-classification/certify_string_presentations.py generate data/g-fan-classification/rank-four-additional-string-gf5.json --manifest results/g-fan-classification/rank-four-additional-string-realizations.md
uv run python experiments/g-fan-classification/certify_string_presentations.py verify data/g-fan-classification/rank-four-additional-string-gf5.json --manifest results/g-fan-classification/rank-four-additional-string-realizations.md
```

The local outputs are `data/g-fan-classification/rank-four-additional-string-gf5.json`
and `data/g-fan-classification/rank-four-additional-string-gf5-verification.json`.
Backend: Python 3.12.11, QPA Rust through Python (`qpa-rust` 0.1.0),
SymPy 1.14.0, GF(5), right modules. The string field-transfer proof extends
each certified complete integral fan to every field.

The generator uses the proved finite string bound and the verifier checks
actual τ-rigid module witnesses, every maximal cone, and exact full-space
coverage. No complete AR catalog is required. The standard cyclic
Nakayama algebra with four vertices and all paths of length four zero
realizes atlas 12383. The other forty presentations have quadratic
relations and are representation-infinite.

The combined matching command is:

```sh
uv run python experiments/g-fan-classification/match_realized_fans.py --certificates data/g-fan-classification/rank-four-quadratic-string-0-20-gf5.json data/g-fan-classification/rank-four-quadratic-string-21-40-gf5.json data/g-fan-classification/rank-four-quadratic-string-41-80-gf5.json data/g-fan-classification/rank-four-quadratic-string-81-300-gf5.json data/g-fan-classification/rank-four-additional-string-gf5.json --out data/g-fan-classification/rank-four-realization-matches.json
```

The command above records the 369-class scope of these inputs, including
26 connected candidates absent from these families. The current complete
matching adds the [higher-relation presentations](rank-four-higher-string-realizations.md);
use the full command in the [classification manifest](rank-four-classification.md)
to obtain the final 395-class output.
