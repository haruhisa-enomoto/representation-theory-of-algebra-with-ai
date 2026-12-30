"""Conjecture OP beyond special biserial: QPA-only pipeline.

Enumerate ind A by AR-knitting (start from projectives + injectives + simples;
close under DTr, TrD, and middle-term summands of almost split sequences;
GF(2) so DecomposeModule works), emit all hom-images, then compute
profile_Q(A), profile_S(A) (direct sub-closure), profile_Q(A^op) in python
over GF(2) and triple-compare.

Validation anchor: hereditary D4 (subspace orientation) must give the D4 Weyl
Poincare polynomial on all three computations.
"""
from __future__ import annotations

import sys
import os
import subprocess
import time
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from collections import defaultdict, deque
from pathlib import Path

from tqdm import tqdm


from .qpa_pipeline_lib import run_gap_program

CAP = 60
from .paths import REPO_ROOT
RUST_PROFILE_BIN = REPO_ROOT / "lib" / "rust" / "op_profile" / "target" / "release" / (
    "op_profile.exe" if os.name == "nt" else "op_profile"
)


class RustProfileTimeout(RuntimeError):
    pass


class RustProfileFailed(RuntimeError):
    pass


class HornDumpOnly(RuntimeError):
    pass


def gap_program(cfg):
    verts = cfg["vertices"]
    nv = len(verts)
    vidx = {v: k + 1 for k, v in enumerate(verts)}
    arrows = cfg["arrows"]  # list of (label, src, tgt)
    arrow_spec = ",".join(f'[{vidx[s]},{vidx[t]},"{l}"]' for (l, s, t) in arrows)
    aidx = {l: nv + 1 + k for k, (l, s, t) in enumerate(arrows)}

    def elem(word):
        return "*".join(f"g[{aidx[x]}]" for x in word)

    rels = [elem(w) for w in cfg.get("mono", [])]
    rels += [f"{elem(a)} - {elem(b)}" for (a, b) in cfg.get("bi", [])]
    L = [f'Q := Quiver({nv}, [{arrow_spec}]);;',
         "KQ := PathAlgebra(GF(2), Q);;",
         "g := GeneratorsOfAlgebra(KQ);;"]
    if rels:
        L += [f"rels := [{', '.join(rels)}];;",
              "gb := GBNPGroebnerBasis(rels, KQ);;",
              "I := Ideal(KQ, gb);;",
              "GroebnerBasis(I, gb);;",
              "A := KQ/I;;"]
    else:
        L += ["A := KQ;;"]
    L += [
        "mods := ShallowCopy(IndecProjectiveModules(A));;",
        "addnew := function(N)",
        "  if Dimension(N) = 0 then return false; fi;",
        "  if ForAny(mods, X -> DimensionVector(X) = DimensionVector(N)",
        "        and IsomorphicModules(X, N)) then return false; fi;",
        "  Add(mods, N); return true;",
        "end;;",
        "for N in IndecInjectiveModules(A) do addnew(N); od;",
        "for N in SimpleModules(A) do addnew(N); od;",
        "changed := true;;",
        f"while changed and Length(mods) < {CAP} do",
        "  changed := false;",
        "  k := 1;",
        f"  while k <= Length(mods) and Length(mods) < {CAP} do",
        "    M := mods[k];",
        "    if not IsProjectiveModule(M) then",
        "      ass := AlmostSplitSequence(M);",
        "      if addnew(Source(ass[1])) then changed := true; fi;",
        "      for N in DecomposeModule(Range(ass[1])) do",
        "        if addnew(N) then changed := true; fi;",
        "      od;",
        "    fi;",
        "    if not IsInjectiveModule(M) then",
        "      if addnew(TrD(M)) then changed := true; fi;",
        "    fi;",
        "    k := k + 1;",
        "  od;",
        "od;",
        f'if Length(mods) >= {CAP} then Print("CAPPED\\n"); fi;',
        'Print("NMOD ", Length(mods), "\\n");',
        "n := Length(mods);;",
        "dvs := List(mods, DimensionVector);;",
        "for m in [1..n] do for z in [1..n] do",
        "  for h in HomOverAlgebra(mods[m], mods[z]) do",
        "    hm := MatricesOfPathAlgebraMatModuleHomomorphism(h);",
        "    dm := dvs[m]; dz := dvs[z]; tot := Sum(dz);",
        "    offs := []; acc := 0;",
        "    for i in [1..Length(dz)] do Add(offs, acc); acc := acc + dz[i]; od;",
        "    for i in [1..Length(dm)] do",
        "      if dm[i] > 0 then",
        "        for t in [1..dm[i]] do",
        "          vec := ListWithIdenticalEntries(tot, 0);",
        "          if dz[i] > 0 then for c in [1..dz[i]] do",
        "            vec[offs[i]+c] := IntFFE(hm[i][t][c]); od; fi;",
        '          Print("IMG ", m, " ", z, " ",',
        '            JoinStringsWithSeparator(List(vec, String), " "), "\\n");',
        "        od; fi; od; od; od; od;",
        'Print("DIMS ", JoinStringsWithSeparator(List(mods,'
        ' M -> String(Sum(DimensionVector(M)))), " "), "\\n");',
    ]
    return "LoadPackage(\"qpa\");;\n" + "\n".join(L) + "\nQUIT;"


def rank2(rows):
    """GF(2) rank; rows = iterables of 0/1 ints, packed into bitmasks."""
    basis = []
    for r in rows:
        x = 0
        for k, v in enumerate(r):
            if v & 1:
                x |= 1 << k
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def pack_row(row):
    x = 0
    for k, v in enumerate(row):
        if v & 1:
            x |= 1 << k
    return x


def add_to_packed_basis(basis, x):
    for b in basis:
        y = x ^ b
        if y < x:
            x = y
    if not x:
        return False
    basis.append(x)
    basis.sort(reverse=True)
    return True


def packed_basis(rows):
    basis = []
    for x in rows:
        add_to_packed_basis(basis, x)
    return basis


def rank2_packed(rows):
    return len(packed_basis(rows))


def iter_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def vector_space_full_mask(dim):
    return (1 << (1 << dim)) - 1


def join_subspaces_with_cache(dim, left, right, join_cache):
    if left == 1:
        return right
    if right == 1:
        return left
    full = vector_space_full_mask(dim)
    if left == full or right == full:
        return full
    key = (dim, left, right) if left <= right else (dim, right, left)
    cached = join_cache.get(key)
    if cached is not None:
        return cached
    joined = 0
    a = left
    while a:
        abit = a & -a
        avec = abit.bit_length() - 1
        b = right
        while b:
            bbit = b & -b
            bvec = bbit.bit_length() - 1
            joined |= 1 << (avec ^ bvec)
            b ^= bbit
        a ^= abit
    join_cache[key] = joined
    return joined


def antichain_add(masks, candidate):
    for old in masks:
        if old & ~candidate == 0:
            return masks
    return [old for old in masks if candidate & ~old != 0] + [candidate]


def minimal_fac_source_masks(source_states, dim):
    start_state = 1
    accept_state = vector_space_full_mask(dim)
    states = {start_state: [0]}
    accepted = []
    join_cache = {}
    for source, contribution in source_states:
        bit = 1 << source
        updates = defaultdict(list)
        for state, masks in states.items():
            new_state = join_subspaces_with_cache(dim, state, contribution, join_cache)
            if new_state == state:
                continue
            for mask in masks:
                candidate = mask | bit
                if any(old & ~candidate == 0 for old in accepted):
                    continue
                if new_state == accept_state:
                    accepted = antichain_add(accepted, candidate)
                else:
                    updates[new_state] = antichain_add(updates[new_state], candidate)
        for state, masks in updates.items():
            current = states.setdefault(state, [])
            for mask in masks:
                current[:] = antichain_add(current, mask)
    return sorted(accepted, key=lambda mask: (mask.bit_count(), mask))


def minimal_sub_source_masks(source_states, dim):
    start_state = vector_space_full_mask(dim)
    accept_state = 1
    states = {start_state: [0]}
    accepted = []
    for source, contribution in source_states:
        bit = 1 << source
        updates = defaultdict(list)
        for state, masks in states.items():
            new_state = state & contribution
            if new_state == state:
                continue
            for mask in masks:
                candidate = mask | bit
                if any(old & ~candidate == 0 for old in accepted):
                    continue
                if new_state == accept_state:
                    accepted = antichain_add(accepted, candidate)
                else:
                    updates[new_state] = antichain_add(updates[new_state], candidate)
        for state, masks in updates.items():
            current = states.setdefault(state, [])
            for mask in masks:
                current[:] = antichain_add(current, mask)
    return sorted(accepted, key=lambda mask: (mask.bit_count(), mask))


def fac_generator_task(task):
    target, source_states, dim = task
    return target, minimal_fac_source_masks(source_states, dim)


def sub_generator_task(task):
    target, source_states, dim = task
    return target, minimal_sub_source_masks(source_states, dim)


def make_progress_bar(total, label, unit, enabled):
    if not enabled or not sys.stderr.isatty():
        return None
    return tqdm(
        total=total,
        desc=label,
        unit=unit,
        dynamic_ncols=True,
        leave=True,
    )


def write_progress(message, progress_bar=None):
    if progress_bar is None:
        print(message, file=sys.stderr, flush=True)
    else:
        progress_bar.write(message)


def update_horn_progress(progress_bar, result, completed, total):
    if progress_bar is None:
        return
    progress_bar.update(1)
    progress_bar.set_postfix(
        target=result[0],
        generators=len(result[1]),
        completed=f"{completed}/{total}",
        refresh=True,
    )


def parallel_target_generators(tasks, worker_fn, workers, label=None, stats_enabled=False):
    bar_label = f"{label or 'horn'} horn"
    progress_bar = make_progress_bar(len(tasks), bar_label, "target", stats_enabled)
    if workers <= 1 or len(tasks) <= 1:
        out = []
        started = time.perf_counter()
        try:
            for done_count, task in enumerate(tasks, start=1):
                result = worker_fn(task)
                out.append(result)
                update_horn_progress(progress_bar, result, done_count, len(tasks))
                if stats_enabled and progress_bar is None:
                    write_progress(
                        f"[nonsb-op] {label or 'horn'} horn target={result[0]} "
                        f"generators={len(result[1])} completed={done_count}/{len(tasks)} "
                        f"elapsed={time.perf_counter() - started:.3f}s"
                    )
            return out
        finally:
            if progress_bar is not None:
                progress_bar.close()
    started = time.perf_counter()
    try:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            future_to_target = {pool.submit(worker_fn, task): task[0] for task in tasks}
            pending = set(future_to_target)
            out = []
            completed = 0
            while pending:
                done, pending = wait(pending, timeout=30, return_when=FIRST_COMPLETED)
                if not done:
                    if progress_bar is not None:
                        progress_bar.set_postfix(
                            pending=len(pending),
                            completed=f"{completed}/{len(tasks)}",
                            refresh=True,
                        )
                    elif stats_enabled:
                        write_progress(
                            f"[nonsb-op] {label or 'horn'} horn pending={len(pending)} "
                            f"completed={completed}/{len(tasks)} "
                            f"elapsed={time.perf_counter() - started:.3f}s"
                        )
                    continue
                for future in done:
                    result = future.result()
                    out.append(result)
                    completed += 1
                    update_horn_progress(progress_bar, result, completed, len(tasks))
                    if stats_enabled and progress_bar is None:
                        write_progress(
                            f"[nonsb-op] {label or 'horn'} horn target={result[0]} "
                            f"generators={len(result[1])} completed={completed}/{len(tasks)} "
                            f"elapsed={time.perf_counter() - started:.3f}s"
                        )
            return out
    finally:
        if progress_bar is not None:
            progress_bar.close()


def horn_workers_from_env():
    raw = os.environ.get("NONS_B_OP_HORN_WORKERS", "1")
    try:
        return max(1, int(raw))
    except ValueError:
        return 1


def max_subspace_dim_from_env():
    raw = os.environ.get("NONS_B_OP_MAX_SUBSPACE_DIM")
    if raw is None or raw.strip().lower() in {"", "none", "off", "unlimited", "all"}:
        return None
    try:
        return max(1, int(raw))
    except ValueError:
        return None


def profiles(cfg, want_sub=True, timeout: int | None = 580):
    stats_enabled = bool(os.environ.get("NONS_B_OP_STATS"))
    horn_workers = horn_workers_from_env()
    max_subspace_dim = max_subspace_dim_from_env()
    profile_start = time.perf_counter()
    status, out = run_gap_program(gap_program(cfg), timeout)
    gap_elapsed = time.perf_counter() - profile_start
    out = out.replace("\\\n", "")
    if "CAPPED" in out:
        return None, None, "CAP reached (possibly rep-infinite)"
    if "NMOD" not in out or "DIMS" not in out:
        return None, None, f"GAP fail ({status}) {out[-200:]}"
    if stats_enabled:
        print(f"[nonsb-op] GAP elapsed={gap_elapsed:.3f}s", file=sys.stderr, flush=True)
    parse_start = time.perf_counter()
    IMG = defaultdict(list)
    DIMS = []
    for line in out.splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "IMG":
            IMG[(int(p[1]), int(p[2]))].append([int(t) for t in p[3:]])
        elif p[0] == "DIMS":
            DIMS = [int(x) for x in p[1:]]
    n = len(DIMS)
    max_dim = max(DIMS, default=0)
    img_row_count = sum(len(rows) for rows in IMG.values())
    if stats_enabled:
        print(
            f"[nonsb-op] parse done elapsed={time.perf_counter() - parse_start:.3f}s "
            f"n={n} max_dim={max_dim} img_pairs={len(IMG)} img_rows={img_row_count} "
            f"output_bytes={len(out)}",
            file=sys.stderr,
            flush=True,
        )
    pack_start = time.perf_counter()
    IMG_PACKED = {
        (m - 1, z - 1): [pack_row(row) for row in rows]
        for (m, z), rows in IMG.items()
    }
    IMG_BASIS = {
        key: packed_basis(rows)
        for key, rows in IMG_PACKED.items()
    }
    fac_by_source = [[] for _ in range(n)]
    for (source, target), rows in IMG_BASIS.items():
        if rows:
            fac_by_source[source].append((target, rows))

    sub_by_source = [[] for _ in range(n)]
    for (target, source), rows in IMG_PACKED.items():
        if rows:
            sub_by_source[source].append((target, rows))
    if stats_enabled:
        print(
            f"[nonsb-op] pack done elapsed={time.perf_counter() - pack_start:.3f}s "
            f"fac_edges={sum(len(items) for items in fac_by_source)} "
            f"sub_edges={sum(len(items) for items in sub_by_source)}",
            file=sys.stderr,
            flush=True,
        )

    def closure_fac_seed(seed):
        C = seed
        bases = [[] for _ in range(n)]

        def add_source(source):
            for target, rows in fac_by_source[source]:
                if len(bases[target]) == DIMS[target]:
                    continue
                for row in rows:
                    add_to_packed_basis(bases[target], row)
                    if len(bases[target]) == DIMS[target]:
                        break

        for source in iter_bits(C):
            add_source(source)

        changed = True
        while changed:
            changed = False
            for target in range(n):
                bit = 1 << target
                if not (C & bit) and len(bases[target]) == DIMS[target]:
                    C |= bit
                    add_source(target)
                    changed = True
        return C

    def closure_sub_seed(seed):
        C = seed
        rows_by_target = [[0] * dz for dz in DIMS]
        offsets = [0] * n
        ranks = [0] * n

        def add_source(source):
            for target, data in sub_by_source[source]:
                dz = DIMS[target]
                if ranks[target] == dz:
                    continue
                rows = rows_by_target[target]
                offset = offsets[target]
                nh = len(data) // dz if dz else 0
                for h in range(nh):
                    block = data[h * dz:(h + 1) * dz]
                    for r in range(dz):
                        rows[r] |= block[r] << offset
                    offset += DIMS[source]
                offsets[target] = offset
                ranks[target] = rank2_packed(rows) if offset > 0 else 0

        for source in iter_bits(C):
            add_source(source)

        changed = True
        while changed:
            changed = False
            for target in range(n):
                bit = 1 << target
                if not (C & bit) and offsets[target] > 0 and ranks[target] == DIMS[target]:
                    C |= bit
                    add_source(target)
                    changed = True
        return C

    if max_subspace_dim is not None and max_dim > max_subspace_dim:
        return (
            None,
            None,
            f"max_dim={max_dim} exceeds NONS_B_OP_MAX_SUBSPACE_DIM={max_subspace_dim}; "
            "refusing silent closure fallback",
        )
    use_subspace_antichains = True
    if stats_enabled:
        print(
            f"[nonsb-op] profile mode=horn-rust max_dim={max_dim} "
            f"max_subspace_dim={max_subspace_dim}",
            file=sys.stderr,
            flush=True,
        )

    def subspace_mask_from_rows(rows):
        vectors = [0]
        for row in rows:
            vectors += [vec ^ row for vec in vectors]
        mask = 0
        for vec in vectors:
            mask |= 1 << vec
        return mask

    def sub_kernel_mask(target, source, data):
        dz = DIMS[target]
        rows = [0] * dz
        offset = 0
        nh = len(data) // dz if dz else 0
        for h in range(nh):
            block = data[h * dz:(h + 1) * dz]
            for r in range(dz):
                rows[r] |= block[r] << offset
            offset += DIMS[source]

        kernel = 0
        for vec in range(1 << dz):
            image = 0
            for r in range(dz):
                if vec & (1 << r):
                    image ^= rows[r]
            if image == 0:
                kernel |= 1 << vec
        return kernel

    horn_prep_start = time.perf_counter()
    full_space_masks = [vector_space_full_mask(dim) for dim in DIMS]

    fac_sources_by_target = [[] for _ in range(n)]
    for source, targets in enumerate(fac_by_source):
        for target, rows in targets:
            space = subspace_mask_from_rows(rows)
            if space != 1:
                fac_sources_by_target[target].append((source, space))

    if stats_enabled:
        print(
            f"[nonsb-op] FAC horn prep elapsed={time.perf_counter() - horn_prep_start:.3f}s "
            f"source_states={sum(len(items) for items in fac_sources_by_target)}",
            file=sys.stderr,
            flush=True,
        )
        print(
            f"[nonsb-op] FAC horn generator workers={horn_workers}",
            file=sys.stderr,
            flush=True,
        )
    fac_tasks = [
        (target, source_states, DIMS[target])
        for target, source_states in enumerate(fac_sources_by_target)
    ]
    fac_generators = [[] for _ in range(n)]
    for target, generators in parallel_target_generators(
        fac_tasks,
        fac_generator_task,
        horn_workers,
        "FAC",
        stats_enabled,
    ):
        fac_generators[target] = generators

    sub_generators = None
    if want_sub:
        sub_prep_start = time.perf_counter()
        sub_sources_by_target = [[] for _ in range(n)]
        for source, targets in enumerate(sub_by_source):
            for target, data in targets:
                full = full_space_masks[target]
                kernel = sub_kernel_mask(target, source, data)
                if kernel != full:
                    sub_sources_by_target[target].append((source, kernel))

        if stats_enabled:
            print(
                f"[nonsb-op] SUB horn prep elapsed={time.perf_counter() - sub_prep_start:.3f}s "
                f"source_states={sum(len(items) for items in sub_sources_by_target)}",
                file=sys.stderr,
                flush=True,
            )
            print(
                f"[nonsb-op] SUB horn generator workers={horn_workers}",
                file=sys.stderr,
                flush=True,
            )
        sub_tasks = [
            (target, source_states, DIMS[target])
            for target, source_states in enumerate(sub_sources_by_target)
        ]
        sub_generators = [[] for _ in range(n)]
        for target, generators in parallel_target_generators(
            sub_tasks,
            sub_generator_task,
            horn_workers,
            "SUB",
            stats_enabled,
        ):
            sub_generators[target] = generators

    def rule_profile(generators_by_target, label):
        started = time.perf_counter()
        rule_targets = []
        rule_sizes = []
        rules_by_source = [[] for _ in range(n)]
        empty_targets = []
        for target, generators in enumerate(generators_by_target):
            for premise in generators:
                if premise == 0:
                    empty_targets.append(target)
                    continue
                rule_index = len(rule_targets)
                rule_targets.append(target)
                rule_sizes.append(premise.bit_count())
                for source in iter_bits(premise):
                    rules_by_source[source].append(rule_index)
        if stats_enabled:
            print(
                f"[nonsb-op] {label}: targets={n} generators="
                f"{sum(len(items) for items in generators_by_target)} rules={len(rule_targets)} "
                f"incidence={sum(len(items) for items in rules_by_source)} "
                f"max_rules/source={max((len(items) for items in rules_by_source), default=0)}",
                file=sys.stderr,
                flush=True,
            )

        def advance(start, initial_sources, counts):
            C = start
            changes = {}
            queue = deque()
            for source in initial_sources:
                bit = 1 << source
                if not (C & bit):
                    C |= bit
                    queue.append(source)
            while queue:
                source = queue.popleft()
                for rule_index in rules_by_source[source]:
                    if rule_index not in changes:
                        changes[rule_index] = counts.get(rule_index)
                    previous = counts.get(rule_index, rule_sizes[rule_index])
                    if previous == 0:
                        continue
                    count = previous - 1
                    counts[rule_index] = count
                    if count:
                        continue
                    target = rule_targets[rule_index]
                    bit = 1 << target
                    if not (C & bit):
                        C |= bit
                        queue.append(target)
            return C, changes

        def rollback(counts, changes):
            for rule_index, old_count in reversed(list(changes.items())):
                if old_count is None:
                    counts.pop(rule_index, None)
                else:
                    counts[rule_index] = old_count

        counts = {}
        bot, bot_changes = advance(0, empty_targets, counts)
        fam = {bot}
        sys.setrecursionlimit(max(sys.getrecursionlimit(), n * 4 + 100))

        def explore(C):
            for target in range(n):
                bit = 1 << target
                if C & bit:
                    continue
                D, changes = advance(C, [target], counts)
                if D not in fam:
                    fam.add(D)
                    if stats_enabled and len(fam) % 10000 == 0:
                        print(
                            f"[nonsb-op] {label}: closed={len(fam)} "
                            f"elapsed={time.perf_counter() - started:.3f}s",
                            file=sys.stderr,
                            flush=True,
                        )
                    explore(D)
                rollback(counts, changes)

        try:
            explore(bot)
        finally:
            rollback(counts, bot_changes)

        poly = [0] * (n + 1)
        for C in fam:
            poly[C.bit_count()] += 1
        if stats_enabled:
            print(
                f"[nonsb-op] {label}: done closed={len(fam)} "
                f"elapsed={time.perf_counter() - started:.3f}s",
                file=sys.stderr,
                flush=True,
            )
        return poly

    def rust_rule_profile(generators_by_target, label):
        if not RUST_PROFILE_BIN.exists():
            return None
        rule_count = sum(len(generators) for generators in generators_by_target)
        if n <= 64:
            lines = [f"OP_PROFILE_V1 {n} {rule_count}"]
            for target, generators in enumerate(generators_by_target):
                for premise in generators:
                    lines.append(f"{target} {premise}")
        else:
            words = (n + 63) // 64
            lines = [f"OP_PROFILE_V2 {n} {rule_count} {words}"]
            for target, generators in enumerate(generators_by_target):
                for premise in generators:
                    parts = [
                        str((premise >> (64 * word_index)) & ((1 << 64) - 1))
                        for word_index in range(words)
                    ]
                    lines.append(f"{target} " + " ".join(parts))
        env = os.environ.copy()
        if stats_enabled:
            env["OP_PROFILE_STATS"] = "1"
        dump_prefix = os.environ.get("OP_PROFILE_DUMP_PREFIX")
        if dump_prefix:
            dump_path = Path(f"{dump_prefix}_{label}_n{n}.horn")
            dump_path.parent.mkdir(parents=True, exist_ok=True)
            dump_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
            if stats_enabled:
                print(f"[nonsb-op] {label}: dumped horn input to {dump_path}", file=sys.stderr, flush=True)
            if os.environ.get("OP_PROFILE_DUMP_ONLY"):
                raise HornDumpOnly(f"{label}: horn input dumped to {dump_path}")
        try:
            completed = subprocess.run(
                [str(RUST_PROFILE_BIN)],
                input="\n".join(lines) + "\n",
                text=True,
                stdout=subprocess.PIPE,
                check=False,
                stderr=None if stats_enabled else subprocess.PIPE,
                env=env,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            if stats_enabled:
                print(
                    f"[nonsb-op] {label}: rust profile timeout after {timeout}s",
                    file=sys.stderr,
                    flush=True,
                )
            raise RustProfileTimeout(f"{label}: rust profile timeout after {timeout}s")
        except OSError as err:
            if stats_enabled:
                print(f"[nonsb-op] {label}: rust profile unavailable: {err}", file=sys.stderr, flush=True)
            return None
        if completed.stderr and stats_enabled:
            print(completed.stderr, file=sys.stderr, end="", flush=True)
        if completed.returncode != 0:
            stderr_tail = (completed.stderr or "")[-500:]
            if stats_enabled:
                print(
                    f"[nonsb-op] {label}: rust profile failed code={completed.returncode}: "
                    f"{stderr_tail}",
                    file=sys.stderr,
                    flush=True,
                )
            raise RustProfileFailed(
                f"{label}: rust profile failed code={completed.returncode}: {stderr_tail}"
            )
        for line in completed.stdout.splitlines():
            parts = line.split()
            if parts and parts[0] == "PROFILE":
                profile = [int(part) for part in parts[1:]]
                if len(profile) == n + 1:
                    return profile
        if stats_enabled:
            print(
                f"[nonsb-op] {label}: rust profile returned no parseable PROFILE line",
                file=sys.stderr,
                flush=True,
            )
        return None

    def closure(close_seed):
        cl_cache = {}

        def close(X):
            cached = cl_cache.get(X)
            if cached is not None:
                return cached
            closed = close_seed(X)
            cl_cache[X] = closed
            return closed

        bot = close(0)
        fam = {bot}
        dq = deque([bot])
        while dq:
            C = dq.popleft()
            for z in range(n):
                if C & (1 << z):
                    continue
                D = close(C | (1 << z))
                if D not in fam:
                    fam.add(D)
                    dq.append(D)
        poly = [0] * (n + 1)
        for C in fam:
            poly[C.bit_count()] += 1
        return poly

    def closure_old(pred):
        def cl(X):
            C = X
            ch = True
            while ch:
                ch = False
                for z in range(n):
                    if not (C & (1 << z)) and pred(C, z):
                        C |= 1 << z
                        ch = True
            return C
        bot = cl(0)
        fam = {bot}
        dq = deque([bot])
        while dq:
            C = dq.popleft()
            for z in range(n):
                if C & (1 << z):
                    continue
                D = cl(C | (1 << z))
                if D not in fam:
                    fam.add(D)
                    dq.append(D)
        poly = [0] * (n + 1)
        for C in fam:
            poly[C.bit_count()] += 1
        return poly

    try:
        pq = rust_rule_profile(fac_generators, "FAC")
    except HornDumpOnly as err:
        return None, None, str(err)
    except RustProfileTimeout as err:
        return None, None, str(err)
    except RustProfileFailed as err:
        return None, None, str(err)
    if pq is None:
        return None, None, "rust profile unavailable; refusing silent Python fallback"
    if want_sub:
        try:
            assert sub_generators is not None
            ps = rust_rule_profile(sub_generators, "SUB")
        except HornDumpOnly as err:
            return None, None, str(err)
        except RustProfileTimeout as err:
            return None, None, str(err)
        except RustProfileFailed as err:
            return None, None, str(err)
        if ps is None:
            return None, None, "rust profile unavailable for SUB; refusing silent Python fallback"
    else:
        ps = None
    return pq, ps, None


def op_cfg(cfg):
    return {"vertices": cfg["vertices"],
            "arrows": [(l, t, s) for (l, s, t) in cfg["arrows"]],
            "mono": [list(reversed(w)) for w in cfg.get("mono", [])],
            "bi": [(list(reversed(a)), list(reversed(b)))
                   for (a, b) in cfg.get("bi", [])]}


CASES = {
    # validation anchor: hereditary D4 subspace -> Weyl Poincare polynomial
    "D4_hereditary": {"vertices": ["0", "1", "2", "3"],
                      "arrows": [("a", "0", "1"), ("b", "0", "2"), ("c", "0", "3")],
                      "mono": [], "bi": []},
    # commutative square (binomial, 4 vertices; outside the tested zoo)
    "comm_square": {"vertices": ["1", "2", "3", "4"],
                    "arrows": [("a", "1", "2"), ("b", "1", "3"),
                               ("c", "2", "4"), ("d", "3", "4")],
                    "mono": [], "bi": [(["a", "c"], ["b", "d"])]},
    # loop with two exits: out-degree 3 => NOT special biserial
    "loop_two_exits": {"vertices": ["0", "1", "2"],
                       "arrows": [("x", "0", "0"), ("a", "0", "1"), ("b", "0", "2")],
                       "mono": [["x", "x"], ["x", "a"], ["x", "b"]], "bi": []},
    # star with a tail and one relation: out-degree 3 => NOT special biserial
    "star_tail": {"vertices": ["0", "1", "2", "3", "4"],
                  "arrows": [("a", "0", "1"), ("b", "0", "2"),
                             ("c", "0", "3"), ("d", "1", "4")],
                  "mono": [["a", "d"]], "bi": []},
}


def main():
    for name, cfg in CASES.items():
        pqA, psA, e1 = profiles(cfg, want_sub=True)
        if pqA is None:
            print(f"{name}: A-side ERROR: {e1}")
            continue
        pqO, _, e2 = profiles(op_cfg(cfg), want_sub=False)
        if pqO is None:
            print(f"{name}: OP-side ERROR: {e2}")
            continue
        op_ok = (pqA == pqO)
        dual_ok = (psA == pqO)
        verdict = "MATCH" if op_ok and dual_ok else "*** MISMATCH ***"
        print(f"{name}: {verdict} opOK={op_ok} dualOK={dual_ok}")
        print(f"   Q(A) = {pqA}")
        if not (op_ok and dual_ok):
            print(f"   Q(op) = {pqO}")
            print(f"   S(A) = {psA}")


if __name__ == "__main__":
    main()
