# Rank-four string realizations with higher relations

Date: 2026-09-06T11:09:26.148745+09:00
Agent: Codex
Status: verified-computationally, with the proved arbitrary-field transfer

The twenty-six presentations below realize connected candidates absent from
the previously certified families. Paths use vertices 0, 1, 2, 3, with
left-to-right multiplication; each listed relation sets its path to zero.
The permutation and sign send the atlas fan to the presentation's
projective coordinates. Passing to the opposite algebra accounts for
a negative sign when realizing the original atlas representative.

```json
[
  {"atlas":100,"arrows":["00","01","10","12","22","23","31"],"relations":["000","010","012","1001","101","122","1231","222","223","2312","310","3123"],"permutation":[2,3,0,1],"sign":1},
  {"atlas":158,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","010","012","100","101","121","12321","210","21232","23212","32123","323"],"permutation":[1,3,2,0],"sign":1},
  {"atlas":175,"arrows":["00","01","10","12","22","23","31"],"relations":["000","001","010","012","100","101","12231","123","222","22312","23122","310","31223"],"permutation":[1,3,2,0],"sign":-1},
  {"atlas":263,"arrows":["00","01","12","21","23","30","32"],"relations":["000","001","012","121","12321","21232","230","23212","300","301","32123","323"],"permutation":[1,0,2,3],"sign":1},
  {"atlas":266,"arrows":["00","01","10","12","21","23"],"relations":["000","001","010","01210","100","10121","12101","123","21012","212"],"permutation":[0,2,3,1],"sign":1},
  {"atlas":268,"arrows":["00","01","12","13","20","32"],"relations":["000","00120","01200","013","12001","132","20012","201","320"],"permutation":[2,0,3,1],"sign":-1},
  {"atlas":271,"arrows":["00","01","11","12","20","23"],"relations":["000","001","01120","012","111","11201","12011","123","200","20112"],"permutation":[0,2,3,1],"sign":1},
  {"atlas":274,"arrows":["00","01","12","20","23","31"],"relations":["000","00120","01200","12001","123","20012","201","231","312"],"permutation":[2,0,3,1],"sign":1},
  {"atlas":275,"arrows":["00","01","11","12","20","23"],"relations":["000","00120","011","01200","111","112","12001","123","20012","201"],"permutation":[2,0,3,1],"sign":1},
  {"atlas":390,"arrows":["00","01","10","12","22","23","31"],"relations":["000","001","010","012","101","122","1231","222","223","2312","310","3123"],"permutation":[2,3,0,1],"sign":1},
  {"atlas":973,"arrows":["00","01","11","12","20","23","33"],"relations":["000","001","011","0120","111","112","1201","123","200","2012","333"],"permutation":[0,1,3,2],"sign":1},
  {"atlas":5720,"arrows":["00","01","12","13","20","23","31","32"],"relations":["000","001","0120","013","1201","123","131","132","200","2012","231","232","312","313","320"],"permutation":[0,1,3,2],"sign":1},
  {"atlas":9695,"arrows":["00","01","12","13","20","23","31"],"relations":["000","001","0120","013","1201","123","131","200","2012","231","312"],"permutation":[0,2,3,1],"sign":1},
  {"atlas":9715,"arrows":["00","01","12","13","20","23","32"],"relations":["000","001","0120","013","1201","123","132","200","2012","232","320"],"permutation":[0,3,2,1],"sign":1},
  {"atlas":10096,"arrows":["00","01","12","13","20","23"],"relations":["000","001","0120","013","1201","123","200","2012"],"permutation":[0,2,3,1],"sign":1},
  {"atlas":11857,"arrows":["00","01","12","20","23","31"],"relations":["000","001","012","120","1231","200","201","2312","3123"],"permutation":[2,1,3,0],"sign":1},
  {"atlas":11858,"arrows":["00","01","12","13","20","32"],"relations":["000","001","0120","013","1201","132","200","2012","320"],"permutation":[0,1,3,2],"sign":-1},
  {"atlas":12307,"arrows":["00","01","10","12","22","23","31"],"relations":["000","001","010","012","100","101","122","1231","222","223","2312","310","3123"],"permutation":[2,3,0,1],"sign":1},
  {"atlas":12330,"arrows":["00","01","11","12","20","23"],"relations":["000","001","011","0120","111","112","1201","123","200","2012"],"permutation":[0,2,3,1],"sign":1},
  {"atlas":1315,"arrows":["00","01","10","12","22","23","31"],"relations":["000","001","010","012310","100","101231","122","123101","222","223","231012","310123","312"],"permutation":[2,3,0,1],"sign":-1},
  {"atlas":1370,"arrows":["00","01","11","12","22","23","30"],"relations":["000","001","011","012230","111","112","122301","123","222","223012","230122","300","301223"],"permutation":[1,0,3,2],"sign":1},
  {"atlas":654,"arrows":["00","01","10","12","21","23"],"relations":["000","001","010","01210","100","1012","12101","123","212"],"permutation":[0,2,3,1],"sign":1},
  {"atlas":1296,"arrows":["00","01","10","12","21","23"],"relations":["000","001","010","01210","100","10121","123","2101","212"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":455,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","010","012","100","101","121","1232","210","23212","32123","323"],"permutation":[1,3,2,0],"sign":-1},
  {"atlas":337,"arrows":["00","01","10","12","21","23","32"],"relations":["000","001","010","012","101","121","1232","210","23212","32123","323"],"permutation":[2,3,1,0],"sign":1},
  {"atlas":928,"arrows":["00","01","10","12","21","23","33"],"relations":["000","001","010","01210","100","10121","123","2101","212","333"],"permutation":[0,1,3,2],"sign":1}
]
```

## Regeneration and verification

```sh
uv run python experiments/g-fan-classification/certify_string_presentations.py generate data/g-fan-classification/rank-four-higher-string-gf5.json --manifest results/g-fan-classification/rank-four-higher-string-realizations.md
uv run python experiments/g-fan-classification/certify_string_presentations.py verify data/g-fan-classification/rank-four-higher-string-gf5.json --manifest results/g-fan-classification/rank-four-higher-string-realizations.md
```

Backend: Python 3.12.11, QPA Rust through Python (`qpa-rust` 0.1.0),
SymPy 1.14.0, GF(5), right modules. The fixed-string-presentation proof
extends each complete integral fan to every field. Module witnesses
and verification records are in the local ignored outputs
`data/g-fan-classification/rank-four-higher-string-gf5.json` and
`data/g-fan-classification/rank-four-higher-string-gf5-verification.json`.


These twenty-six distinct fans exhaust the formerly unresolved connected
candidates. Eleven presentations were found using cubic zero paths, eight
using quartic zero paths, two using quintic zero paths, and five using
selected cubic and quartic zero paths. These are explicit verified
realizations; no finite relation-length bound on all realizing algebras
is presumed. The [final classification](rank-four-classification.md)
records all 395 classes and the complete matching command.
