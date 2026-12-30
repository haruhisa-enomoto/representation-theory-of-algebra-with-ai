#!/usr/bin/env python3
"""Measure the new Case I/II discriminators on the real sibling pairs.

The only sibling covers in scope live in two s5 algebras
(S5_11.12.32_rad3: a lower pair; S5_11.21.23_rad3: an upper pair).
The residue-B second pass (2026-09-01) asks which side of the
triple-case dichotomy real near-triple configurations occupy, and
which branch of the Claim 31 anchor fork their shared charge uses.
For every 3-middle mesh with a same-polarity charge pair (algebra
level and DK-terminal level), this script reports:

  * pairwise and triple intersection dimensions of the lower images
    (dually, kernel sums), and whether the pair's intersection lies
    inside the third arm's kernel submodule ("pair-Case-II-like"),
  * the shared charge's anchor data: simple?  projective/injective?
    alpha (middle count of its own mesh) when defined,
  * the third arm's charge for contrast.

Exit 0 means the probe ran on both algebras and found the two
expected pair meshes (counts printed); the measured values are data.
"""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import importlib.util


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402
from verify_nonstandard_magnitude import value  # noqa: E402
from verify_twist3_crown import mesh_arms  # noqa: E402

layer = load(
    "sibling_pair_layer",
    ROOT
    / ".research-scratch/magnitude-module-categories/claude-layer-hammock/layer_hammock.py",
)
CENSUS = json.loads(
    (
        ROOT
        / ".research-scratch/magnitude-module-categories/claude-layer-hammock/s5_census.json"
    ).read_text()
)
NAMES = ("S5_11.12.32_rad3", "S5_11.21.23_rad3")


def algebra_for(name: str):
    for item in CENSUS["algebras"]:
        if item["name"] == name:
            return layer.algebra_from_spec(
                {
                    "name": name,
                    "vertices": ["1", "2", "3"],
                    "arrows": item["arrows"],
                    "mono": item["mono"],
                    "bi": [],
                }
            )
    raise KeyError(name)


def probe(name: str, found: Counter) -> None:
    algebra = algebra_for(name)
    mods = list(knit_indecomposables(algebra).modules)
    by_dimvec = defaultdict(list)
    for idx, mod in enumerate(mods):
        by_dimvec[tuple(mod.dimension_vector)].append(idx)

    def identify(module) -> int:
        for idx in by_dimvec[tuple(module.dimension_vector)]:
            if module.isomorphism_to(mods[idx]) is not None:
                return idx
        raise RuntimeError("unidentified module")

    def summand_ids(module):
        if value(module.is_zero):
            return []
        return [identify(x) for x in module.decompose()]

    proj = {i for i, mod in enumerate(mods) if mod.is_projective}
    inj = {i for i, mod in enumerate(mods) if mod.is_injective}
    meshes = {}
    mesh_maps = {}
    for i, mod in enumerate(mods):
        if i in proj:
            continue
        left, right = value(mod.almost_split_sequence)
        meshes[i] = (identify(left.source), tuple(sorted(summand_ids(left.range))))
        mesh_maps[i] = (left, right)
    radmap = {
        i: tuple(sorted(summand_ids(value(mods[i].radical)))) for i in proj
    }

    def charge_info(idx: int) -> str:
        mod = mods[idx]
        simple = bool(value(mod.is_simple))
        p = idx in proj
        j = idx in inj
        alpha = "-"
        if not p:
            left, _right = mesh_maps[idx]
            alpha = len(summand_ids(value(left.range)))
        return f"id={idx} dim={int(value(mod.dimension))} simple={simple} proj={p} inj={j} alpha={alpha}"

    def scan(level: str, mesh_set) -> None:
        for end in mesh_set:
            _start, middles = meshes[end]
            if len(middles) != 3:
                continue
            left, right = mesh_maps[end]
            lowers, uppers = mesh_arms(left, right)
            p = sum(1 for a in uppers if value(a.is_injective))
            q = sum(1 for b in lowers if value(b.is_injective))
            lower_ch = [
                identify(value(b.cokernel_projection().range))
                if value(b.is_injective)
                else None
                for b in lowers
            ]
            upper_ch = [
                identify(value(a.kernel_inclusion().source))
                if value(a.is_surjective)
                else None
                for a in uppers
            ]
            pair = None
            for x in range(3):
                for y in range(x + 1, 3):
                    if lower_ch[x] is not None and lower_ch[x] == lower_ch[y]:
                        pair = ("lower", x, y)
                    if upper_ch[x] is not None and upper_ch[x] == upper_ch[y]:
                        pair = ("upper", x, y)
            if pair is None:
                continue
            found[(name, level)] += 1
            side, x, y = pair
            z = ({0, 1, 2} - {x, y}).pop()
            print(f"{name} [{level}] mesh_end={end} type=({p},{q}) pair={side} ({x},{y})")
            print(f"  X: {charge_info(end)}")
            if side == "lower":
                images = [b.image_inclusion() for b in lowers]
                inter_xy = qpa.ModuleHomomorphism.intersection_list(
                    [images[x], images[y]]
                )
                inter_all = qpa.ModuleHomomorphism.intersection_list(
                    [images[x], images[y], images[z]]
                )
                dxy = int(value(value(inter_xy.source).dimension))
                dall = int(value(value(inter_all.source).dimension))
                print(
                    f"  dim(Bx n By)={dxy} dim(Bx n By n Bz)={dall} "
                    f"pair_in_third={dxy == dall}"
                )
                print(f"  shared charge C: {charge_info(lower_ch[x])}")
                if lower_ch[z] is not None:
                    print(f"  third charge:  {charge_info(lower_ch[z])}")
                else:
                    print("  third arm not monic")
            else:
                kernels = [a.kernel_inclusion() for a in uppers]
                sum_xy = qpa.ModuleHomomorphism.sum_list([kernels[x], kernels[y]])
                sum_all = qpa.ModuleHomomorphism.sum_list(
                    [kernels[x], kernels[y], kernels[z]]
                )
                dxy = int(value(value(sum_xy.source).dimension))
                dall = int(value(value(sum_all.source).dimension))
                print(
                    f"  dim(Kx + Ky)={dxy} dim(Kx + Ky + Kz)={dall} "
                    f"third_in_pair={dxy == dall}"
                )
                print(f"  shared charge K: {charge_info(upper_ch[x])}")
                if upper_ch[z] is not None:
                    print(f"  third charge:  {charge_info(upper_ch[z])}")
                else:
                    print("  third arm not epic")

    scan("algebra", list(meshes))

    alive = set(range(len(mods)))
    while True:
        candidates = [
            u for u in alive
            if u in proj and u in inj and mods[u].dimension > 1
        ]
        if not candidates:
            break
        u = candidates[0]
        owner = [end for end, (_s, mid) in meshes.items() if u in mid]
        assert len(owner) == 1
        end = owner[0]
        start, middles = meshes.pop(end)
        mesh_maps.pop(end)
        alive.remove(u)
        proj.discard(u)
        inj.discard(u)
        proj.add(end)
        inj.add(start)
        rest = list(middles)
        rest.remove(u)
        radmap[end] = tuple(sorted(rest))
    scan("terminal", list(meshes))


def main() -> int:
    found: Counter = Counter()
    for name in NAMES:
        probe(name, found)
    print("pair meshes found:", dict(found))
    if not found:
        print("NO PAIR MESHES FOUND")
        return 1
    print("DONE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
