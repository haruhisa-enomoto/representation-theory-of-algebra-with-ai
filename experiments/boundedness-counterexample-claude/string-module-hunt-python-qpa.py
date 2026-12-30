#!/usr/bin/env python3
"""Hunt self-orthogonal pairs among string modules over string algebras.

Axis opened by the claim-11 re-scoping: over a local algebra any witness
avoiding ARC-hardness is a pair of non-projective non-injective
self-orthogonal modules.  String algebras (monomial special biserial)
provide targeted candidates: string modules are indecomposable, their
syzygies remain (sums of) string modules, so the existing finite
syzygy-closure certificates stay small, and candidate generation is
combinatorial rather than an enumeration of all modules.  This program

1. builds a monomial special biserial presentation (families below),
2. enumerates strings (reduced walks avoiding relations) up to a length
   bound, deduplicated under inversion,
3. constructs each string module in the QPA engine and certifies
   all-degree self-orthogonality by finite syzygy closure,
4. searches certified non-projective non-injective survivors for
   mutually all-degree-orthogonal pairs (a witness when the algebra is
   local) and larger cliques.

Families:
  local-trunc  Local 2-loop truncations GF(p)<a,b>/(a^2, b^2, W_a, W_b)
               where W_a, W_b are the alternating words of lengths
               (m_a, m_b) starting with a resp. b, |m_a - m_b| <= 1.
               Dimension 2*min + (1 if unequal) - 1 basis words.

Quiver arrows must be single lowercase letters; capital letters denote
formal inverses inside walk words.  Letters in a walk act left-to-right:
letter c_i direct means node_{i-1} * arrow = node_i.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    mutually_orthogonal,
    self_orthogonal_closure,
)


# ---------------------------------------------------------------- strings


def alternating_word(first: str, second: str, length: int) -> str:
    return "".join(first if i % 2 == 0 else second for i in range(length))


class StringPresentation:
    """Monomial special biserial presentation with string-walk support."""

    def __init__(self, vertices, arrows, relations, prime):
        # arrows: dict name -> (source, target); relations: list of words
        self.vertices = list(vertices)
        self.arrows = dict(arrows)
        self.relations = [str(w) for w in relations]
        self.prime = prime
        self.field = qpa.Field.prime(prime)
        self.quiver = qpa.Quiver(
            self.vertices,
            [(s, t, n) for n, (s, t) in self.arrows.items()],
        )
        parent = qpa.PathAlgebra(self.field, self.quiver)
        gens = {n: parent.generator(n) for n in self.arrows}

        def element(word):
            el = None
            for ch in word:
                el = gens[ch] if el is None else el * gens[ch]
            return el

        self.quotient = parent.quotient([element(w) for w in self.relations])
        self.algebra = qpa.QuiverAlgebra.from_quotient_algebra(self.quotient)
        self.dimension = int(self.quotient.dimension())

    # -- walk combinatorics

    def letter_edge(self, letter: str):
        """Return (arrow, source_vertex, target_vertex, direct?) of a letter."""
        name = letter.lower()
        src, tgt = self.arrows[name]
        if letter.islower():
            return name, src, tgt, True
        return name, tgt, src, False

    def path_is_zero(self, word: str) -> bool:
        return any(rel in word for rel in self.relations)

    def valid_walk(self, letters: str) -> bool:
        """Reduced, composable, and every same-direction run is nonzero."""
        prev = None
        run = ""
        run_direct = None
        runs = []
        position_vertex = None
        for ch in letters:
            name, src, tgt, direct = self.letter_edge(ch)
            if position_vertex is not None and src != position_vertex:
                return False
            position_vertex = tgt
            if prev is not None and ch.swapcase() == prev:
                return False
            if run_direct is None or direct == run_direct:
                run += name
                run_direct = direct
            else:
                runs.append((run, run_direct))
                run, run_direct = name, direct
            prev = ch
        runs.append((run, run_direct))
        for word, direct in runs:
            path = word if direct else word[::-1]
            if self.path_is_zero(path):
                return False
        return True

    def walk_vertices(self, letters: str):
        """Vertices z_0..z_len of the walk (assumes valid)."""
        _, src, tgt, _ = self.letter_edge(letters[0])
        out = [src, tgt]
        for ch in letters[1:]:
            _, _, tgt, _ = self.letter_edge(ch)
            out.append(tgt)
        return out

    def enumerate_strings(self, max_length: int):
        """All strings of length 1..max_length, deduplicated by inversion."""
        alphabet = []
        for name in self.arrows:
            alphabet.append(name)
            alphabet.append(name.upper())
        seen = set()
        out = []
        frontier = [ch for ch in alphabet]
        for length in range(1, max_length + 1):
            next_frontier = []
            for w in frontier:
                if len(w) == length and self.valid_walk(w):
                    inverse = w[::-1].swapcase()
                    key = min(w, inverse)
                    if key not in seen:
                        seen.add(key)
                        out.append(w)
                    if length < max_length:
                        next_frontier.extend(w + ch for ch in alphabet)
            frontier = next_frontier
        return out

    # -- module construction

    def string_module(self, letters: str):
        vertex_nodes = {v: [] for v in self.vertices}
        walk = self.walk_vertices(letters)
        node_slot = []
        for node, vertex in enumerate(walk):
            node_slot.append((vertex, len(vertex_nodes[vertex])))
            vertex_nodes[vertex].append(node)
        dims = {v: len(vertex_nodes[v]) for v in self.vertices}
        one = 1
        matrices = {
            n: [
                [0] * dims[t] for _ in range(dims[s])
            ]
            for n, (s, t) in self.arrows.items()
        }
        for index, ch in enumerate(letters):
            name, _, _, direct = self.letter_edge(ch)
            tail, head = (index, index + 1) if direct else (index + 1, index)
            _, row = node_slot[tail]
            _, col = node_slot[head]
            matrices[name][row][col] = one
        S = lambda v: self.field.element(int(v) % self.prime, 1)
        actions = [
            (name, [[S(v) for v in row] for row in matrix])
            for name, matrix in matrices.items()
            if dims[self.arrows[name][0]] and dims[self.arrows[name][1]]
        ]
        dim_vector = [dims[v] for v in self.vertices]
        return self.algebra.right_module_over_path_algebra_with_dimensions(
            dim_vector, actions
        )


def local_truncation(prime: int, m_a: int, m_b: int) -> StringPresentation:
    if abs(m_a - m_b) > 1:
        raise ValueError("subword closure requires |m_a - m_b| <= 1")
    relations = ["aa", "bb",
                 alternating_word("a", "b", m_a),
                 alternating_word("b", "a", m_b)]
    return StringPresentation(["v"], {"a": ("v", "v"), "b": ("v", "v")},
                              relations, prime)


TWO_VERTEX_ARROWS = {"a": ("v1", "v1"), "c": ("v1", "v2"), "d": ("v2", "v1")}
TWO_VERTEX_PAIRS = ("aa", "ac", "cd", "da", "dc")


def two_vertex_host(prime: int, dead_pairs: tuple[str, ...],
                    cutoff: int) -> StringPresentation:
    """Loop-plus-cycle quiver with monomial length-2 mask and cutoff.

    Kills the listed length-2 paths plus every surviving path of length
    `cutoff`.  The caller must pick masks satisfying the string-algebra
    successor/predecessor uniqueness; the constructor's `is_string` check
    is asserted downstream.
    """
    relations = list(dead_pairs)

    def alive(word):
        return all(word[i:i + 2] not in dead_pairs for i in range(len(word) - 1))

    def compose_ok(word):
        pos = TWO_VERTEX_ARROWS[word[0]][0]
        for ch in word:
            src, tgt = TWO_VERTEX_ARROWS[ch]
            if src != pos:
                return False
            pos = tgt
        return True

    frontier = [w for w in TWO_VERTEX_ARROWS]
    for _ in range(cutoff - 1):
        frontier = [w + ch for w in frontier for ch in TWO_VERTEX_ARROWS
                    if compose_ok(w + ch) and alive(w + ch)]
    relations.extend(frontier)
    return StringPresentation(["v1", "v2"], TWO_VERTEX_ARROWS,
                              relations, prime)


# ---------------------------------------------------------------- search


def run_family(pres: StringPresentation, label: str, max_length: int,
               type_bound: int, dimension_bound: int) -> dict:
    started = time.perf_counter()
    if not pres.quotient.is_string:
        raise RuntimeError(f"{label}: presentation is not a string algebra")
    projectives = pres.quotient.indecomposable_projectives()
    proj_inj = sum(1 for p in projectives if p.is_injective)
    self_injective = proj_inj == len(projectives)
    rank = len(pres.vertices)
    pair_suffices = rank == 1 or (
        rank == 2 and proj_inj >= 1 and not self_injective
    )
    strings = pres.enumerate_strings(max_length)
    print(f"[{label}] dim {pres.dimension}, proj-inj {proj_inj}/{rank}, "
          f"self-inj {self_injective}, pair-suffices {pair_suffices}, "
          f"{len(strings)} strings of length <= {max_length}",
          file=sys.stderr, flush=True)

    certified = []
    rigid_diagnostics = []
    unresolved = []
    for w in strings:
        module = pres.string_module(w)
        if module is None:
            raise RuntimeError(f"string {w!r} violates relations")
        if module.ext1(module).dimension != 0:
            continue
        closure = self_orthogonal_closure(module, type_bound, dimension_bound)
        flags = []
        if module.is_projective:
            flags.append("projective")
        if module.is_injective:
            flags.append("injective")
        rigid_diagnostics.append(
            {"word": w, "dimension": int(module.dimension),
             "flags": flags, "closure": closure.status}
        )
        if closure.status == "certified":
            if flags:
                continue
            certified.append((w, module, closure))
        elif closure.status == "unresolved":
            unresolved.append(w)
    print(f"[{label}] rigid {len(rigid_diagnostics)}, certified non-proj "
          f"non-inj {len(certified)}, unresolved {len(unresolved)}",
          file=sys.stderr, flush=True)
    for entry in rigid_diagnostics:
        print(f"    rigid {entry['word']} dim {entry['dimension']} "
              f"{entry['flags']} closure={entry['closure']}",
              file=sys.stderr, flush=True)

    pairs = []
    for (w1, m1, c1), (w2, m2, c2) in itertools.combinations(certified, 2):
        if mutually_orthogonal(m1, c1, m2, c2):
            pairs.append((w1, w2))
            if pair_suffices:
                print(f"[{label}] WITNESS-GRADE PAIR: {w1} , {w2}",
                      file=sys.stderr, flush=True)

    adjacency = {w: set() for w, _, _ in certified}
    for w1, w2 in pairs:
        adjacency[w1].add(w2)
        adjacency[w2].add(w1)
    triangles = [
        (w1, w2, w3)
        for w1, w2 in pairs
        for w3 in sorted(adjacency[w1] & adjacency[w2])
        if w3 > max(w1, w2)
    ]
    for tri in triangles:
        print(f"[{label}] TRIANGLE: {tri}", file=sys.stderr, flush=True)

    return {
        "label": label,
        "algebra_dimension": pres.dimension,
        "field": f"GF({pres.prime})",
        "relations": pres.relations,
        "rank": rank,
        "proj_inj_count": proj_inj,
        "self_injective": self_injective,
        "pair_suffices": pair_suffices,
        "max_string_length": max_length,
        "strings": len(strings),
        "ext1_rigid": rigid_diagnostics,
        "certified_nonproj_noninj": [w for w, _, _ in certified],
        "unresolved": unresolved,
        "orthogonal_pairs": pairs,
        "triangles": triangles,
        "seconds": round(time.perf_counter() - started, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--truncations", type=str, default="",
                        help="comma list of m_a:m_b local truncations")
    parser.add_argument("--two-vertex", type=str, default="",
                        help="comma list of mask:cutoff entries, mask a "
                             "dash-joined dead-pair list, e.g. aa-dc:6")
    parser.add_argument("--max-length", type=int, default=6)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--dimension-bound", type=int, default=600)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    for chunk in filter(None, args.truncations.split(",")):
        m_a, m_b = (int(t) for t in chunk.split(":"))
        pres = local_truncation(args.prime, m_a, m_b)
        label = f"local-trunc({m_a},{m_b})/GF({args.prime})"
        results.append(run_family(pres, label, args.max_length,
                                  args.type_bound, args.dimension_bound))
    for chunk in filter(None, args.two_vertex.split(",")):
        mask, cutoff = chunk.split(":")
        dead = tuple(mask.split("-"))
        pres = two_vertex_host(args.prime, dead, int(cutoff))
        label = f"two-vertex[{mask};L{cutoff}]/GF({args.prime})"
        results.append(run_family(pres, label, args.max_length,
                                  args.type_bound, args.dimension_bound))

    payload = {
        "engine": f"qpa python binding {getattr(qpa, '__version__', 'unknown')}",
        "module_side": "right",
        "results": results,
    }
    text = json.dumps(payload, indent=2)
    if args.output:
        args.output.write_text(text)
        print(f"wrote {args.output}", file=sys.stderr)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
