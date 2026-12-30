# Positive arrow weights on three conjugate vertex pairs

Date: 2026-12-02T22:27:17+09:00
Agent: /root/descent (combinatorial calculation), /root (canonical run)
Status: verified-computationally for the 729 graphs below.

Split six vertices into three pairs, with involution i↦i+3 modulo six.
Disallow arrows between mates and opposite arrows. Between distinct
pairs there are six undirected edge orbits, represented in order by
01,04,02,05,12,15. Independently orient each orbit in either direction
or leave it absent. In every graph retain all nonempty simple paths having
no forward arrow between any nonconsecutive vertices. The calculation
requires weights to agree on *all* retained paths with each fixed pair
of ordered endpoints.

The [checker](../../experiments/cartan-determinant-counterexample/check_six_vertex_weights.py)
enumerates the 3⁶ graphs, grows paths one vertex at a time, and searches
the 2⁶ weight vectors with entries one and two in order of increasing
sum. The counts of graphs whose least possible number of weights equal
to two is 0, 1, 2 or 3 are respectively 589, 120, 12 and 8. They sum
to 729. All arithmetic is integral. For the implication to algebra
gradings and the hypotheses giving these path restrictions see the
[quadratic descent proof](../../threads/cartan-determinant-counterexample/notes/2026-12-02-222717-cartan-sectors-for-three-thin-conjugate-pairs.md).

Run from the repository root with CPython 3.12.11 and the standard
library. The search is deterministic.

    uv run python experiments/cartan-determinant-counterexample/check_six_vertex_weights.py > data/cartan-determinant-counterexample/six-vertex-arrow-weights.json

The JSON output maps the least number of weights equal to two to its graph
count. Its SHA-256 is 55ae38c2feff0dceca368df33e2e2793bcfcc9029cd4a31a747cd3920fe929c5.
