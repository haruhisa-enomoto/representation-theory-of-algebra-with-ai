use std::collections::{HashMap, HashSet, VecDeque};
use std::env;
use std::io::{self, Read};
use std::thread;
use std::time::Instant;

const MAX_WIDE_WORDS: usize = 4;
type WideMask = [u64; MAX_WIDE_WORDS];
type FastHashMap<K, V> = HashMap<K, V>;
type FastHashSet<T> = HashSet<T>;

fn fast_hash_map<K, V>() -> FastHashMap<K, V> {
    HashMap::new()
}

fn fast_hash_set<T>() -> FastHashSet<T> {
    HashSet::new()
}

fn fast_hash_set_with_capacity<T>(capacity: usize) -> FastHashSet<T> {
    HashSet::with_capacity(capacity)
}

fn profile_threads() -> usize {
    env::var("OP_PROFILE_THREADS")
        .ok()
        .and_then(|raw| raw.parse::<usize>().ok())
        .filter(|&threads| threads > 0)
        .unwrap_or_else(|| thread::available_parallelism().map(|n| n.get()).unwrap_or(1))
}

fn profile_log_every() -> u128 {
    env::var("OP_PROFILE_LOG_EVERY")
        .ok()
        .and_then(|raw| raw.parse::<u128>().ok())
        .filter(|&step| step > 0)
        .unwrap_or(1_000_000)
}

struct UnionFind {
    parent: Vec<usize>,
    rank: Vec<u8>,
}

impl UnionFind {
    fn new(n: usize) -> Self {
        Self {
            parent: (0..n).collect(),
            rank: vec![0; n],
        }
    }

    fn find(&mut self, x: usize) -> usize {
        if self.parent[x] != x {
            self.parent[x] = self.find(self.parent[x]);
        }
        self.parent[x]
    }

    fn union(&mut self, a: usize, b: usize) {
        let mut root_a = self.find(a);
        let mut root_b = self.find(b);
        if root_a == root_b {
            return;
        }
        if self.rank[root_a] < self.rank[root_b] {
            std::mem::swap(&mut root_a, &mut root_b);
        }
        self.parent[root_b] = root_a;
        if self.rank[root_a] == self.rank[root_b] {
            self.rank[root_a] += 1;
        }
    }

    fn components(mut self) -> Vec<Vec<usize>> {
        let n = self.parent.len();
        let mut by_root: FastHashMap<usize, Vec<usize>> = fast_hash_map();
        for item in 0..n {
            let root = self.find(item);
            by_root.entry(root).or_default().push(item);
        }
        let mut components: Vec<Vec<usize>> = by_root.into_values().collect();
        components.sort_by_key(|component| (component.len(), component[0]));
        components
    }
}

fn convolve_profiles(left: &[u128], right: &[u128]) -> Vec<u128> {
    let mut result = vec![0u128; left.len() + right.len() - 1];
    for (i, &a) in left.iter().enumerate() {
        if a == 0 {
            continue;
        }
        for (j, &b) in right.iter().enumerate() {
            if b != 0 {
                result[i + j] += a * b;
            }
        }
    }
    result
}

struct HornSystem {
    n: usize,
    rule_premises: Vec<u64>,
    rule_targets: Vec<usize>,
    rule_sizes: Vec<u16>,
    rules_by_source: Vec<Vec<usize>>,
    premises_by_target: Vec<Vec<u64>>,
    empty_targets: Vec<usize>,
}

impl HornSystem {
    fn full_mask(&self) -> u64 {
        if self.n == 64 {
            u64::MAX
        } else {
            (1u64 << self.n) - 1
        }
    }

    fn forced_mask(&self) -> u64 {
        let mut mask = 0u64;
        for &target in &self.empty_targets {
            mask |= 1u64 << target;
        }
        mask
    }

    fn close(&self, seed: u64) -> u64 {
        let mut closed = seed;
        let mut counts = self.rule_sizes.clone();
        let mut queue = VecDeque::new();

        let mut mask = closed;
        while mask != 0 {
            let bit = mask & mask.wrapping_neg();
            queue.push_back(bit.trailing_zeros() as usize);
            mask ^= bit;
        }

        for &target in &self.empty_targets {
            let bit = 1u64 << target;
            if closed & bit == 0 {
                closed |= bit;
                queue.push_back(target);
            }
        }

        while let Some(source) = queue.pop_front() {
            for &rule_index in &self.rules_by_source[source] {
                if counts[rule_index] == 0 {
                    continue;
                }
                counts[rule_index] -= 1;
                if counts[rule_index] != 0 {
                    continue;
                }
                let target = self.rule_targets[rule_index];
                let bit = 1u64 << target;
                if closed & bit == 0 {
                    closed |= bit;
                    queue.push_back(target);
                }
            }
        }

        closed
    }

    fn profile_closure(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let mut cache: FastHashMap<u64, u64> = fast_hash_map();
        let mut found: FastHashSet<u64> = fast_hash_set();
        let mut queue = VecDeque::new();

        let bot = self.close(0);
        cache.insert(0, bot);
        found.insert(bot);
        queue.push_back(bot);

        while let Some(closed) = queue.pop_front() {
            for target in 0..self.n {
                let bit = 1u64 << target;
                if closed & bit != 0 {
                    continue;
                }
                let seed = closed | bit;
                let next = if let Some(&cached) = cache.get(&seed) {
                    cached
                } else {
                    let computed = self.close(seed);
                    cache.insert(seed, computed);
                    computed
                };
                if found.insert(next) {
                    queue.push_back(next);
                    if stats && found.len() % 10000 == 0 {
                        eprintln!(
                            "[op-profile-rs] closed={} queue={} cache={} elapsed={:.3}s",
                            found.len(),
                            queue.len(),
                            cache.len(),
                            started.elapsed().as_secs_f64()
                        );
                    }
                }
            }
        }

        let mut profile = vec![0u128; self.n + 1];
        for mask in found {
            profile[mask.count_ones() as usize] += 1;
        }
        if stats {
            eprintln!(
                "[op-profile-rs] done closed={} cache={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                cache.len(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn is_deletable_naive(&self, closed: u64, target: usize, forced: u64) -> bool {
        let bit = 1u64 << target;
        if forced & bit != 0 {
            return false;
        }
        let deleted = closed & !bit;
        for &premise in &self.premises_by_target[target] {
            if premise & !deleted == 0 {
                return false;
            }
        }
        true
    }

    fn profile_delete_naive(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut found: FastHashSet<u64> = fast_hash_set();
        let mut queue = VecDeque::new();
        let top = self.full_mask();
        let mut profile = vec![0u128; self.n + 1];

        found.insert(top);
        queue.push_back((top, self.n));
        profile[self.n] = 1;

        while let Some((closed, rank)) = queue.pop_front() {
            let mut candidates = closed & !forced;
            while candidates != 0 {
                let bit = candidates & candidates.wrapping_neg();
                let target = bit.trailing_zeros() as usize;
                candidates ^= bit;
                if !self.is_deletable_naive(closed, target, forced) {
                    continue;
                }
                let next = closed & !bit;
                if found.insert(next) {
                    queue.push_back((next, rank - 1));
                    profile[rank - 1] += 1;
                    if stats && found.len() % 10000 == 0 {
                        eprintln!(
                            "[op-profile-rs delete-naive] closed={} queue={} elapsed={:.3}s",
                            found.len(),
                            queue.len(),
                            started.elapsed().as_secs_f64()
                        );
                    }
                }
            }
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-naive] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_layer(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let log_every = profile_log_every();
        let mut profile = vec![0u128; self.n + 1];
        let mut current = vec![self.full_mask()];
        let mut total = 1u128;
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let mut next_set: FastHashSet<u64> =
                fast_hash_set_with_capacity(current.len().saturating_mul(2).max(16));
            for &closed in &current {
                let mut candidates = closed & !forced;
                while candidates != 0 {
                    let bit = candidates & candidates.wrapping_neg();
                    let target = bit.trailing_zeros() as usize;
                    candidates ^= bit;
                    if !self.is_deletable_naive(closed, target, forced) {
                        continue;
                    }
                    let next = closed & !bit;
                    if next_set.insert(next) && stats && (next_set.len() as u128) % log_every == 0 {
                        eprintln!(
                            "[op-profile-rs delete-layer] rank={} next={} total={} elapsed={:.3}s",
                            rank - 1,
                            next_set.len(),
                            total,
                            started.elapsed().as_secs_f64()
                        );
                    }
                }
            }

            if next_set.is_empty() {
                break;
            }
            let count = next_set.len() as u128;
            profile[rank - 1] = count;
            total += count;
            if stats {
                eprintln!(
                    "[op-profile-rs delete-layer] finished rank={} count={} total={} elapsed={:.3}s",
                    rank - 1,
                    count,
                    total,
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_set.into_iter().collect();
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-layer] done closed={} elapsed={:.3}s",
                total,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_layer_par(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let requested_threads = profile_threads();
        let log_every = profile_log_every();
        let mut profile = vec![0u128; self.n + 1];
        let mut current = vec![self.full_mask()];
        let mut total = 1u128;
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let worker_count = requested_threads.min(current.len()).max(1);
            let chunk_count = worker_count.saturating_mul(8).min(current.len()).max(1);
            let chunk_size = current.len().div_ceil(chunk_count);
            let batch_span = chunk_size.saturating_mul(worker_count).max(1);
            let mut next_set: FastHashSet<u64> =
                fast_hash_set_with_capacity(current.len().saturating_mul(2).max(16));
            let mut candidate_count = 0usize;

            for batch_start in (0..current.len()).step_by(batch_span) {
                let batch_end = (batch_start + batch_span).min(current.len());
                let local_layers: Vec<Vec<u64>> = thread::scope(|scope| {
                    let mut handles = Vec::new();
                    for chunk in current[batch_start..batch_end].chunks(chunk_size) {
                        handles.push(scope.spawn(|| self.expand_delete_level_chunk(chunk, forced)));
                    }
                    handles
                        .into_iter()
                        .map(|handle| handle.join().expect("delete-layer-par worker panicked"))
                        .collect()
                });

                for local_layer in local_layers {
                    candidate_count += local_layer.len();
                    for next in local_layer {
                        next_set.insert(next);
                    }
                }
                if stats && (next_set.len() as u128) % log_every == 0 {
                    eprintln!(
                        "[op-profile-rs delete-layer-par] rank={} next={} processed={}/{} elapsed={:.3}s",
                        rank - 1,
                        next_set.len(),
                        batch_end,
                        current.len(),
                        started.elapsed().as_secs_f64()
                    );
                }
            }

            if next_set.is_empty() {
                break;
            }
            let count = next_set.len() as u128;
            profile[rank - 1] = count;
            total += count;
            if stats {
                eprintln!(
                    "[op-profile-rs delete-layer-par] finished rank={} count={} total={} workers={} candidates={} elapsed={:.3}s",
                    rank - 1,
                    count,
                    total,
                    worker_count,
                    candidate_count,
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_set.into_iter().collect();
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-layer-par] done closed={} elapsed={:.3}s",
                total,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_level(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut found: FastHashSet<u64> = fast_hash_set();
        let mut current = vec![self.full_mask()];
        let mut profile = vec![0u128; self.n + 1];

        found.insert(current[0]);
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let mut next_layer = Vec::with_capacity(current.len().saturating_mul(2).max(16));
            for &closed in &current {
                let mut candidates = closed & !forced;
                while candidates != 0 {
                    let bit = candidates & candidates.wrapping_neg();
                    let target = bit.trailing_zeros() as usize;
                    candidates ^= bit;
                    if !self.is_deletable_naive(closed, target, forced) {
                        continue;
                    }
                    let next = closed & !bit;
                    if found.insert(next) {
                        next_layer.push(next);
                        profile[rank - 1] += 1;
                        if stats && found.len() % 10000 == 0 {
                            eprintln!(
                                "[op-profile-rs delete-level] closed={} rank={} next_layer={} elapsed={:.3}s",
                                found.len(),
                                rank - 1,
                                next_layer.len(),
                                started.elapsed().as_secs_f64()
                            );
                        }
                    }
                }
            }

            if next_layer.is_empty() {
                break;
            }
            if stats {
                eprintln!(
                    "[op-profile-rs delete-level] finished rank={} count={} total={} elapsed={:.3}s",
                    rank - 1,
                    next_layer.len(),
                    found.len(),
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_layer;
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-level] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn expand_delete_level_chunk(&self, chunk: &[u64], forced: u64) -> Vec<u64> {
        let mut local: FastHashSet<u64> =
            fast_hash_set_with_capacity(chunk.len().saturating_mul(2).max(16));
        for &closed in chunk {
            let mut candidates = closed & !forced;
            while candidates != 0 {
                let bit = candidates & candidates.wrapping_neg();
                let target = bit.trailing_zeros() as usize;
                candidates ^= bit;
                if self.is_deletable_naive(closed, target, forced) {
                    local.insert(closed & !bit);
                }
            }
        }
        local.into_iter().collect()
    }

    fn profile_delete_level_par(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let requested_threads = profile_threads();
        let mut found: FastHashSet<u64> = fast_hash_set();
        let mut current = vec![self.full_mask()];
        let mut profile = vec![0u128; self.n + 1];

        found.insert(current[0]);
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let worker_count = requested_threads.min(current.len()).max(1);
            let chunk_size = current.len().div_ceil(worker_count);
            let local_layers: Vec<Vec<u64>> = thread::scope(|scope| {
                let mut handles = Vec::new();
                for chunk in current.chunks(chunk_size) {
                    handles.push(scope.spawn(move || self.expand_delete_level_chunk(chunk, forced)));
                }
                handles
                    .into_iter()
                    .map(|handle| handle.join().expect("delete-level-par worker panicked"))
                    .collect()
            });

            let candidate_count: usize = local_layers.iter().map(Vec::len).sum();
            let mut next_layer =
                Vec::with_capacity(candidate_count.max(current.len().saturating_mul(2)).max(16));
            for local_layer in local_layers {
                for next in local_layer {
                    if found.insert(next) {
                        next_layer.push(next);
                        profile[rank - 1] += 1;
                    }
                }
            }

            if next_layer.is_empty() {
                break;
            }
            if stats {
                eprintln!(
                    "[op-profile-rs delete-level-par] finished rank={} count={} total={} workers={} candidates={} elapsed={:.3}s",
                    rank - 1,
                    next_layer.len(),
                    found.len(),
                    worker_count,
                    candidate_count,
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_layer;
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-level-par] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_incremental(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut found: FastHashSet<u64> = fast_hash_set();
        let mut profile = vec![0u128; self.n + 1];
        let mut missing = vec![0u16; self.rule_targets.len()];
        let mut blockers = vec![0u32; self.n];

        for (rule_index, &target) in self.rule_targets.iter().enumerate() {
            let premise = self.rule_premises[rule_index];
            if premise & (1u64 << target) == 0 {
                blockers[target] += 1;
            }
        }

        fn apply_delete(system: &HornSystem, source: usize, missing: &mut [u16], blockers: &mut [u32]) {
            for &rule_index in &system.rules_by_source[source] {
                let target = system.rule_targets[rule_index];
                if system.rule_premises[rule_index] & (1u64 << target) == 0 && missing[rule_index] == 0 {
                    blockers[target] -= 1;
                }
                missing[rule_index] += 1;
            }
        }

        fn undo_delete(system: &HornSystem, source: usize, missing: &mut [u16], blockers: &mut [u32]) {
            for &rule_index in &system.rules_by_source[source] {
                missing[rule_index] -= 1;
                let target = system.rule_targets[rule_index];
                if system.rule_premises[rule_index] & (1u64 << target) == 0 && missing[rule_index] == 0 {
                    blockers[target] += 1;
                }
            }
        }

        fn dfs(
            system: &HornSystem,
            closed: u64,
            forced: u64,
            missing: &mut [u16],
            blockers: &mut [u32],
            found: &mut FastHashSet<u64>,
            profile: &mut [u128],
            stats: bool,
            started: &Instant,
        ) {
            let mut candidates = closed & !forced;
            while candidates != 0 {
                let bit = candidates & candidates.wrapping_neg();
                let source = bit.trailing_zeros() as usize;
                candidates ^= bit;
                if blockers[source] != 0 {
                    continue;
                }
                let next = closed & !bit;
                if !found.insert(next) {
                    continue;
                }
                profile[next.count_ones() as usize] += 1;
                if stats && found.len() % 10000 == 0 {
                    eprintln!(
                        "[op-profile-rs delete-incremental] closed={} elapsed={:.3}s",
                        found.len(),
                        started.elapsed().as_secs_f64()
                    );
                }
                apply_delete(system, source, missing, blockers);
                dfs(system, next, forced, missing, blockers, found, profile, stats, started);
                undo_delete(system, source, missing, blockers);
            }
        }

        let top = self.full_mask();
        found.insert(top);
        profile[self.n] = 1;
        dfs(
            self,
            top,
            forced,
            &mut missing,
            &mut blockers,
            &mut found,
            &mut profile,
            stats,
            &started,
        );

        if stats {
            eprintln!(
                "[op-profile-rs delete-incremental] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn is_add_one_closed(&self, closed: u64, source: usize) -> bool {
        let expanded = closed | (1u64 << source);
        for &rule_index in &self.rules_by_source[source] {
            let target = self.rule_targets[rule_index];
            if expanded & (1u64 << target) != 0 {
                continue;
            }
            let premise = self.rule_premises[rule_index];
            if premise & !expanded == 0 {
                return false;
            }
        }
        true
    }

    fn has_smaller_addable_parent(&self, closed: u64, source: usize) -> bool {
        for candidate in 0..source {
            if closed & (1u64 << candidate) == 0 && self.is_add_one_closed(closed, candidate) {
                return true;
            }
        }
        false
    }

    fn profile_delete_parent(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut profile = vec![0u128; self.n + 1];
        let mut seen = 0u128;
        let log_every = profile_log_every();

        fn dfs(
            system: &HornSystem,
            closed: u64,
            forced: u64,
            profile: &mut [u128],
            seen: &mut u128,
            stats: bool,
            started: &Instant,
            log_every: u128,
        ) {
            *seen += 1;
            profile[closed.count_ones() as usize] += 1;
            if stats && *seen % log_every == 0 {
                eprintln!(
                    "[op-profile-rs delete-parent] closed={} elapsed={:.3}s",
                    *seen,
                    started.elapsed().as_secs_f64()
                );
            }

            let mut candidates = closed & !forced;
            while candidates != 0 {
                let bit = candidates & candidates.wrapping_neg();
                let source = bit.trailing_zeros() as usize;
                candidates ^= bit;
                if !system.is_deletable_naive(closed, source, forced) {
                    continue;
                }
                let next = closed & !bit;
                if system.has_smaller_addable_parent(next, source) {
                    continue;
                }
                dfs(system, next, forced, profile, seen, stats, started, log_every);
            }
        }

        dfs(
            self,
            self.full_mask(),
            forced,
            &mut profile,
            &mut seen,
            stats,
            &started,
            log_every,
        );

        if stats {
            eprintln!(
                "[op-profile-rs delete-parent] done closed={} elapsed={:.3}s",
                seen,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_parent_incremental(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let log_every = profile_log_every();
        let mut profile = vec![0u128; self.n + 1];
        let mut seen = 0u128;
        let mut missing = vec![0u16; self.rule_targets.len()];
        let mut blockers = vec![0u32; self.n];

        for (rule_index, &target) in self.rule_targets.iter().enumerate() {
            let premise = self.rule_premises[rule_index];
            if premise & (1u64 << target) == 0 {
                blockers[target] += 1;
            }
        }

        fn apply_delete(system: &HornSystem, source: usize, missing: &mut [u16], blockers: &mut [u32]) {
            for &rule_index in &system.rules_by_source[source] {
                let target = system.rule_targets[rule_index];
                if system.rule_premises[rule_index] & (1u64 << target) == 0 && missing[rule_index] == 0 {
                    blockers[target] -= 1;
                }
                missing[rule_index] += 1;
            }
        }

        fn undo_delete(system: &HornSystem, source: usize, missing: &mut [u16], blockers: &mut [u32]) {
            for &rule_index in &system.rules_by_source[source] {
                missing[rule_index] -= 1;
                let target = system.rule_targets[rule_index];
                if system.rule_premises[rule_index] & (1u64 << target) == 0 && missing[rule_index] == 0 {
                    blockers[target] += 1;
                }
            }
        }

        fn is_add_one_closed_incremental(
            system: &HornSystem,
            closed: u64,
            candidate: usize,
            missing: &[u16],
        ) -> bool {
            for &rule_index in &system.rules_by_source[candidate] {
                if missing[rule_index] == 1 {
                    let target = system.rule_targets[rule_index];
                    if closed & (1u64 << target) == 0 {
                        return false;
                    }
                }
            }
            true
        }

        fn has_smaller_addable_parent_incremental(
            system: &HornSystem,
            closed: u64,
            source: usize,
            missing: &[u16],
        ) -> bool {
            for candidate in 0..source {
                if closed & (1u64 << candidate) == 0
                    && is_add_one_closed_incremental(system, closed, candidate, missing)
                {
                    return true;
                }
            }
            false
        }

        fn dfs(
            system: &HornSystem,
            closed: u64,
            forced: u64,
            missing: &mut [u16],
            blockers: &mut [u32],
            profile: &mut [u128],
            seen: &mut u128,
            stats: bool,
            started: &Instant,
            log_every: u128,
        ) {
            *seen += 1;
            profile[closed.count_ones() as usize] += 1;
            if stats && *seen % log_every == 0 {
                eprintln!(
                    "[op-profile-rs delete-parent-inc] closed={} elapsed={:.3}s",
                    *seen,
                    started.elapsed().as_secs_f64()
                );
            }

            let mut candidates = closed & !forced;
            while candidates != 0 {
                let bit = candidates & candidates.wrapping_neg();
                let source = bit.trailing_zeros() as usize;
                candidates ^= bit;
                if blockers[source] != 0 {
                    continue;
                }
                let next = closed & !bit;
                apply_delete(system, source, missing, blockers);
                let skip = has_smaller_addable_parent_incremental(system, next, source, missing);
                if !skip {
                    dfs(
                        system,
                        next,
                        forced,
                        missing,
                        blockers,
                        profile,
                        seen,
                        stats,
                        started,
                        log_every,
                    );
                }
                undo_delete(system, source, missing, blockers);
            }
        }

        dfs(
            self,
            self.full_mask(),
            forced,
            &mut missing,
            &mut blockers,
            &mut profile,
            &mut seen,
            stats,
            &started,
            log_every,
        );

        if stats {
            eprintln!(
                "[op-profile-rs delete-parent-inc] done closed={} elapsed={:.3}s",
                seen,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn components(&self) -> Vec<Vec<usize>> {
        let mut uf = UnionFind::new(self.n);
        for (rule_index, &target) in self.rule_targets.iter().enumerate() {
            let mut premise = self.rule_premises[rule_index];
            while premise != 0 {
                let bit = premise & premise.wrapping_neg();
                uf.union(target, bit.trailing_zeros() as usize);
                premise ^= bit;
            }
        }
        uf.components()
    }

    fn sub_system(&self, component: &[usize]) -> HornSystem {
        let mut old_to_new = vec![usize::MAX; self.n];
        for (new, &old) in component.iter().enumerate() {
            old_to_new[old] = new;
        }

        let n = component.len();
        let mut rule_premises = Vec::new();
        let mut rule_targets = Vec::new();
        let mut rule_sizes = Vec::new();
        let mut rules_by_source = vec![Vec::new(); n];
        let mut premises_by_target = vec![Vec::new(); n];
        let mut empty_targets = Vec::new();

        for &target in &self.empty_targets {
            let mapped_target = old_to_new[target];
            if mapped_target != usize::MAX {
                empty_targets.push(mapped_target);
            }
        }

        for (old_rule_index, &old_target) in self.rule_targets.iter().enumerate() {
            let target = old_to_new[old_target];
            if target == usize::MAX {
                continue;
            }
            let mut old_premise = self.rule_premises[old_rule_index];
            let mut premise = 0u64;
            while old_premise != 0 {
                let bit = old_premise & old_premise.wrapping_neg();
                let old_source = bit.trailing_zeros() as usize;
                let source = old_to_new[old_source];
                debug_assert_ne!(source, usize::MAX);
                premise |= 1u64 << source;
                old_premise ^= bit;
            }
            if premise & (1u64 << target) != 0 {
                continue;
            }

            let rule_index = rule_targets.len();
            rule_premises.push(premise);
            rule_targets.push(target);
            rule_sizes.push(premise.count_ones() as u16);
            premises_by_target[target].push(premise);
            let mut sources = premise;
            while sources != 0 {
                let bit = sources & sources.wrapping_neg();
                rules_by_source[bit.trailing_zeros() as usize].push(rule_index);
                sources ^= bit;
            }
        }

        HornSystem {
            n,
            rule_premises,
            rule_targets,
            rule_sizes,
            rules_by_source,
            premises_by_target,
            empty_targets,
        }
    }

    fn profile_direct(&self, algo: &str, stats: bool) -> Result<Vec<u128>, String> {
        match algo {
            "closure" => Ok(self.profile_closure(stats)),
            "delete-naive" => Ok(self.profile_delete_naive(stats)),
            "delete-layer" => Ok(self.profile_delete_layer(stats)),
            "delete-layer-par" => Ok(self.profile_delete_layer_par(stats)),
            "delete-level" => Ok(self.profile_delete_level(stats)),
            "delete-level-par" => Ok(self.profile_delete_level_par(stats)),
            "delete-incremental" => Ok(self.profile_delete_incremental(stats)),
            "delete-parent" => Ok(self.profile_delete_parent(stats)),
            "delete-parent-inc" => Ok(self.profile_delete_parent_incremental(stats)),
            other => Err(format!("unsupported OP_PROFILE_ALGO={other}")),
        }
    }

    fn profile_factored(&self, algo: &str, stats: bool) -> Result<Vec<u128>, String> {
        let components = self.components();
        if components.len() <= 1 {
            return self.profile_direct(algo, stats);
        }
        if stats {
            let sizes: Vec<usize> = components.iter().map(Vec::len).collect();
            eprintln!(
                "[op-profile-rs factor] components={} sizes={:?}",
                sizes.len(),
                sizes
            );
        }
        let mut profile = vec![1u128];
        for component in components {
            let sub = self.sub_system(&component);
            let sub_profile = sub.profile_direct(algo, stats)?;
            profile = convolve_profiles(&profile, &sub_profile);
        }
        Ok(profile)
    }
}

struct WideHornSystem {
    n: usize,
    words: usize,
    rule_premises: Vec<WideMask>,
    rule_targets: Vec<usize>,
    rule_sizes: Vec<u16>,
    rules_by_source: Vec<Vec<usize>>,
    premises_by_target: Vec<Vec<WideMask>>,
    empty_targets: Vec<usize>,
}

impl WideHornSystem {
    fn zero(&self) -> WideMask {
        [0; MAX_WIDE_WORDS]
    }

    fn full_mask(&self) -> WideMask {
        let mut mask = [0; MAX_WIDE_WORDS];
        for word in mask.iter_mut().take(self.words) {
            *word = u64::MAX;
        }
        let last_bits = self.n % 64;
        if last_bits != 0 {
            let last = self.words - 1;
            mask[last] = (1u64 << last_bits) - 1;
        }
        mask
    }

    fn forced_mask(&self) -> WideMask {
        let mut mask = [0; MAX_WIDE_WORDS];
        for &target in &self.empty_targets {
            Self::set_bit(&mut mask, target);
        }
        mask
    }

    fn is_set(mask: &WideMask, bit_index: usize) -> bool {
        (mask[bit_index / 64] & (1u64 << (bit_index % 64))) != 0
    }

    fn set_bit(mask: &mut WideMask, bit_index: usize) -> bool {
        let word = bit_index / 64;
        let bit = 1u64 << (bit_index % 64);
        if mask[word] & bit != 0 {
            return false;
        }
        mask[word] |= bit;
        true
    }

    fn clear_bit(mask: &mut WideMask, bit_index: usize) {
        let word = bit_index / 64;
        let bit = 1u64 << (bit_index % 64);
        mask[word] &= !bit;
    }

    fn subset(left: &WideMask, right: &WideMask, words: usize) -> bool {
        match words {
            1 => left[0] & !right[0] == 0,
            2 => left[0] & !right[0] == 0 && left[1] & !right[1] == 0,
            3 => {
                left[0] & !right[0] == 0
                    && left[1] & !right[1] == 0
                    && left[2] & !right[2] == 0
            }
            4 => {
                left[0] & !right[0] == 0
                    && left[1] & !right[1] == 0
                    && left[2] & !right[2] == 0
                    && left[3] & !right[3] == 0
            }
            _ => left
                .iter()
                .zip(right)
                .take(words)
                .all(|(&l, &r)| l & !r == 0),
        }
    }

    fn count_ones(mask: &WideMask, words: usize) -> usize {
        match words {
            1 => mask[0].count_ones() as usize,
            2 => (mask[0].count_ones() + mask[1].count_ones()) as usize,
            3 => (mask[0].count_ones() + mask[1].count_ones() + mask[2].count_ones()) as usize,
            4 => {
                (mask[0].count_ones()
                    + mask[1].count_ones()
                    + mask[2].count_ones()
                    + mask[3].count_ones()) as usize
            }
            _ => mask
                .iter()
                .take(words)
                .map(|word| word.count_ones() as usize)
                .sum(),
        }
    }

    fn initial_sources(mask: &WideMask, n: usize) -> VecDeque<usize> {
        let mut queue = VecDeque::new();
        for bit_index in 0..n {
            if Self::is_set(mask, bit_index) {
                queue.push_back(bit_index);
            }
        }
        queue
    }

    fn close(&self, seed: &WideMask) -> WideMask {
        let mut closed = *seed;
        let mut counts = self.rule_sizes.clone();
        let mut queue = Self::initial_sources(&closed, self.n);

        for &target in &self.empty_targets {
            if Self::set_bit(&mut closed, target) {
                queue.push_back(target);
            }
        }

        while let Some(source) = queue.pop_front() {
            for &rule_index in &self.rules_by_source[source] {
                if counts[rule_index] == 0 {
                    continue;
                }
                counts[rule_index] -= 1;
                if counts[rule_index] != 0 {
                    continue;
                }
                let target = self.rule_targets[rule_index];
                if Self::set_bit(&mut closed, target) {
                    queue.push_back(target);
                }
            }
        }

        closed
    }

    fn profile_closure(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let mut cache: FastHashMap<WideMask, WideMask> = fast_hash_map();
        let mut found: FastHashSet<WideMask> = fast_hash_set();
        let mut queue = VecDeque::new();

        let zero = self.zero();
        let bot = self.close(&zero);
        cache.insert(zero, bot);
        found.insert(bot);
        queue.push_back(bot);

        while let Some(closed) = queue.pop_front() {
            for target in 0..self.n {
                if Self::is_set(&closed, target) {
                    continue;
                }
                let mut seed = closed;
                Self::set_bit(&mut seed, target);
                let next = if let Some(cached) = cache.get(&seed) {
                    *cached
                } else {
                    let computed = self.close(&seed);
                    cache.insert(seed, computed);
                    computed
                };
                if found.insert(next) {
                    queue.push_back(next);
                    if stats && found.len() % 10000 == 0 {
                        eprintln!(
                            "[op-profile-rs] closed={} queue={} cache={} elapsed={:.3}s",
                            found.len(),
                            queue.len(),
                            cache.len(),
                            started.elapsed().as_secs_f64()
                        );
                    }
                }
            }
        }

        let mut profile = vec![0u128; self.n + 1];
        for mask in found {
            profile[Self::count_ones(&mask, self.words)] += 1;
        }
        if stats {
            eprintln!(
                "[op-profile-rs] done closed={} cache={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                cache.len(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn is_deletable_naive(&self, closed: &WideMask, target: usize, forced: &WideMask) -> bool {
        if Self::is_set(forced, target) {
            return false;
        }
        let mut deleted = *closed;
        Self::clear_bit(&mut deleted, target);
        for premise in &self.premises_by_target[target] {
            if Self::subset(premise, &deleted, self.words) {
                return false;
            }
        }
        true
    }

    fn profile_delete_naive(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut found: FastHashSet<WideMask> = fast_hash_set();
        let mut queue = VecDeque::new();
        let top = self.full_mask();
        let mut profile = vec![0u128; self.n + 1];

        found.insert(top);
        queue.push_back((top, self.n));
        profile[self.n] = 1;

        while let Some((closed, rank)) = queue.pop_front() {
            for word_index in 0..self.words {
                let mut candidates = closed[word_index] & !forced[word_index];
                while candidates != 0 {
                    let bit = candidates & candidates.wrapping_neg();
                    let target = word_index * 64 + bit.trailing_zeros() as usize;
                    candidates ^= bit;
                if !self.is_deletable_naive(&closed, target, &forced) {
                    continue;
                }
                let mut next = closed;
                Self::clear_bit(&mut next, target);
                if found.insert(next) {
                    profile[rank - 1] += 1;
                    queue.push_back((next, rank - 1));
                    if stats && found.len() % 10000 == 0 {
                        eprintln!(
                            "[op-profile-rs delete-naive] closed={} queue={} elapsed={:.3}s",
                            found.len(),
                            queue.len(),
                            started.elapsed().as_secs_f64()
                        );
                    }
                }
                }
            }
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-naive] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_layer(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let log_every = profile_log_every();
        let mut profile = vec![0u128; self.n + 1];
        let mut current = vec![self.full_mask()];
        let mut total = 1u128;
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let mut next_set: FastHashSet<WideMask> =
                fast_hash_set_with_capacity(current.len().saturating_mul(2).max(16));
            for closed in &current {
                for word_index in 0..self.words {
                    let mut candidates = closed[word_index] & !forced[word_index];
                    while candidates != 0 {
                        let bit = candidates & candidates.wrapping_neg();
                        let target = word_index * 64 + bit.trailing_zeros() as usize;
                        candidates ^= bit;
                        if !self.is_deletable_naive(closed, target, &forced) {
                            continue;
                        }
                        let mut next = *closed;
                        Self::clear_bit(&mut next, target);
                        if next_set.insert(next) && stats && (next_set.len() as u128) % log_every == 0 {
                            eprintln!(
                                "[op-profile-rs delete-layer] rank={} next={} total={} elapsed={:.3}s",
                                rank - 1,
                                next_set.len(),
                                total,
                                started.elapsed().as_secs_f64()
                            );
                        }
                    }
                }
            }

            if next_set.is_empty() {
                break;
            }
            let count = next_set.len() as u128;
            profile[rank - 1] = count;
            total += count;
            if stats {
                eprintln!(
                    "[op-profile-rs delete-layer] finished rank={} count={} total={} elapsed={:.3}s",
                    rank - 1,
                    count,
                    total,
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_set.into_iter().collect();
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-layer] done closed={} elapsed={:.3}s",
                total,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_level(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut found: FastHashSet<WideMask> = fast_hash_set();
        let mut current = vec![self.full_mask()];
        let mut profile = vec![0u128; self.n + 1];

        found.insert(current[0]);
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let mut next_layer = Vec::with_capacity(current.len().saturating_mul(2).max(16));
            for closed in &current {
                for word_index in 0..self.words {
                    let mut candidates = closed[word_index] & !forced[word_index];
                    while candidates != 0 {
                        let bit = candidates & candidates.wrapping_neg();
                        let target = word_index * 64 + bit.trailing_zeros() as usize;
                        candidates ^= bit;
                        if !self.is_deletable_naive(closed, target, &forced) {
                            continue;
                        }
                        let mut next = *closed;
                        Self::clear_bit(&mut next, target);
                        if found.insert(next) {
                            next_layer.push(next);
                            profile[rank - 1] += 1;
                            if stats && found.len() % 10000 == 0 {
                                eprintln!(
                                    "[op-profile-rs delete-level] closed={} rank={} next_layer={} elapsed={:.3}s",
                                    found.len(),
                                    rank - 1,
                                    next_layer.len(),
                                    started.elapsed().as_secs_f64()
                                );
                            }
                        }
                    }
                }
            }

            if next_layer.is_empty() {
                break;
            }
            if stats {
                eprintln!(
                    "[op-profile-rs delete-level] finished rank={} count={} total={} elapsed={:.3}s",
                    rank - 1,
                    next_layer.len(),
                    found.len(),
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_layer;
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-level] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_layer_par(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let requested_threads = profile_threads();
        let log_every = profile_log_every();
        let mut profile = vec![0u128; self.n + 1];
        let mut current = vec![self.full_mask()];
        let mut total = 1u128;
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let worker_count = requested_threads.min(current.len()).max(1);
            let chunk_count = worker_count.saturating_mul(8).min(current.len()).max(1);
            let chunk_size = current.len().div_ceil(chunk_count);
            let batch_span = chunk_size.saturating_mul(worker_count).max(1);
            let mut next_set: FastHashSet<WideMask> =
                fast_hash_set_with_capacity(current.len().saturating_mul(2).max(16));
            let mut candidate_count = 0usize;

            for batch_start in (0..current.len()).step_by(batch_span) {
                let batch_end = (batch_start + batch_span).min(current.len());
                let local_layers: Vec<Vec<WideMask>> = thread::scope(|scope| {
                    let mut handles = Vec::new();
                    for chunk in current[batch_start..batch_end].chunks(chunk_size) {
                        let forced_ref = &forced;
                        handles.push(scope.spawn(move || self.expand_delete_level_chunk(chunk, forced_ref)));
                    }
                    handles
                        .into_iter()
                        .map(|handle| handle.join().expect("delete-layer-par worker panicked"))
                        .collect()
                });

                for local_layer in local_layers {
                    candidate_count += local_layer.len();
                    for next in local_layer {
                        next_set.insert(next);
                    }
                }
                if stats && (next_set.len() as u128) % log_every == 0 {
                    eprintln!(
                        "[op-profile-rs delete-layer-par] rank={} next={} processed={}/{} elapsed={:.3}s",
                        rank - 1,
                        next_set.len(),
                        batch_end,
                        current.len(),
                        started.elapsed().as_secs_f64()
                    );
                }
            }

            if next_set.is_empty() {
                break;
            }
            let count = next_set.len() as u128;
            profile[rank - 1] = count;
            total += count;
            if stats {
                eprintln!(
                    "[op-profile-rs delete-layer-par] finished rank={} count={} total={} workers={} candidates={} elapsed={:.3}s",
                    rank - 1,
                    count,
                    total,
                    worker_count,
                    candidate_count,
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_set.into_iter().collect();
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-layer-par] done closed={} elapsed={:.3}s",
                total,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn expand_delete_level_chunk(&self, chunk: &[WideMask], forced: &WideMask) -> Vec<WideMask> {
        let mut local: FastHashSet<WideMask> =
            fast_hash_set_with_capacity(chunk.len().saturating_mul(2).max(16));
        for closed in chunk {
            for word_index in 0..self.words {
                let mut candidates = closed[word_index] & !forced[word_index];
                while candidates != 0 {
                    let bit = candidates & candidates.wrapping_neg();
                    let target = word_index * 64 + bit.trailing_zeros() as usize;
                    candidates ^= bit;
                    if !self.is_deletable_naive(closed, target, forced) {
                        continue;
                    }
                    let mut next = *closed;
                    Self::clear_bit(&mut next, target);
                    local.insert(next);
                }
            }
        }
        local.into_iter().collect()
    }

    fn profile_delete_level_par(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let requested_threads = profile_threads();
        let mut found: FastHashSet<WideMask> = fast_hash_set();
        let mut current = vec![self.full_mask()];
        let mut profile = vec![0u128; self.n + 1];

        found.insert(current[0]);
        profile[self.n] = 1;

        for rank in (1..=self.n).rev() {
            let worker_count = requested_threads.min(current.len()).max(1);
            let chunk_size = current.len().div_ceil(worker_count);
            let local_layers: Vec<Vec<WideMask>> = thread::scope(|scope| {
                let mut handles = Vec::new();
                for chunk in current.chunks(chunk_size) {
                    let forced_ref = &forced;
                    handles.push(scope.spawn(move || self.expand_delete_level_chunk(chunk, forced_ref)));
                }
                handles
                    .into_iter()
                    .map(|handle| handle.join().expect("delete-level-par worker panicked"))
                    .collect()
            });

            let candidate_count: usize = local_layers.iter().map(Vec::len).sum();
            let mut next_layer =
                Vec::with_capacity(candidate_count.max(current.len().saturating_mul(2)).max(16));
            for local_layer in local_layers {
                for next in local_layer {
                    if found.insert(next) {
                        next_layer.push(next);
                        profile[rank - 1] += 1;
                    }
                }
            }

            if next_layer.is_empty() {
                break;
            }
            if stats {
                eprintln!(
                    "[op-profile-rs delete-level-par] finished rank={} count={} total={} workers={} candidates={} elapsed={:.3}s",
                    rank - 1,
                    next_layer.len(),
                    found.len(),
                    worker_count,
                    candidate_count,
                    started.elapsed().as_secs_f64()
                );
            }
            current = next_layer;
        }

        if stats {
            eprintln!(
                "[op-profile-rs delete-level-par] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_incremental(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut found: FastHashSet<WideMask> = fast_hash_set();
        let mut profile = vec![0u128; self.n + 1];
        let mut missing = vec![0u16; self.rule_targets.len()];
        let mut blockers = vec![0u32; self.n];

        for (rule_index, &target) in self.rule_targets.iter().enumerate() {
            if !Self::is_set(&self.rule_premises[rule_index], target) {
                blockers[target] += 1;
            }
        }

        fn apply_delete(
            system: &WideHornSystem,
            source: usize,
            missing: &mut [u16],
            blockers: &mut [u32],
        ) {
            for &rule_index in &system.rules_by_source[source] {
                let target = system.rule_targets[rule_index];
                if !WideHornSystem::is_set(&system.rule_premises[rule_index], target)
                    && missing[rule_index] == 0
                {
                    blockers[target] -= 1;
                }
                missing[rule_index] += 1;
            }
        }

        fn undo_delete(
            system: &WideHornSystem,
            source: usize,
            missing: &mut [u16],
            blockers: &mut [u32],
        ) {
            for &rule_index in &system.rules_by_source[source] {
                missing[rule_index] -= 1;
                let target = system.rule_targets[rule_index];
                if !WideHornSystem::is_set(&system.rule_premises[rule_index], target)
                    && missing[rule_index] == 0
                {
                    blockers[target] += 1;
                }
            }
        }

        fn dfs(
            system: &WideHornSystem,
            closed: &WideMask,
            forced: &WideMask,
            missing: &mut [u16],
            blockers: &mut [u32],
            found: &mut FastHashSet<WideMask>,
            profile: &mut [u128],
            stats: bool,
            started: &Instant,
        ) {
            for source in 0..system.n {
                if !WideHornSystem::is_set(closed, source)
                    || WideHornSystem::is_set(forced, source)
                    || blockers[source] != 0
                {
                    continue;
                }
                let mut next = *closed;
                WideHornSystem::clear_bit(&mut next, source);
                if !found.insert(next) {
                    continue;
                }
                profile[WideHornSystem::count_ones(&next, system.words)] += 1;
                if stats && found.len() % 10000 == 0 {
                    eprintln!(
                        "[op-profile-rs delete-incremental] closed={} elapsed={:.3}s",
                        found.len(),
                        started.elapsed().as_secs_f64()
                    );
                }
                apply_delete(system, source, missing, blockers);
                dfs(system, &next, forced, missing, blockers, found, profile, stats, started);
                undo_delete(system, source, missing, blockers);
            }
        }

        let top = self.full_mask();
        found.insert(top);
        profile[self.n] = 1;
        dfs(
            self,
            &top,
            &forced,
            &mut missing,
            &mut blockers,
            &mut found,
            &mut profile,
            stats,
            &started,
        );

        if stats {
            eprintln!(
                "[op-profile-rs delete-incremental] done closed={} elapsed={:.3}s",
                profile.iter().sum::<u128>(),
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn is_add_one_closed(&self, closed: &WideMask, source: usize) -> bool {
        let mut expanded = *closed;
        Self::set_bit(&mut expanded, source);
        for &rule_index in &self.rules_by_source[source] {
            let target = self.rule_targets[rule_index];
            if Self::is_set(&expanded, target) {
                continue;
            }
            if Self::subset(&self.rule_premises[rule_index], &expanded, self.words) {
                return false;
            }
        }
        true
    }

    fn has_smaller_addable_parent(&self, closed: &WideMask, source: usize) -> bool {
        for candidate in 0..source {
            if !Self::is_set(closed, candidate) && self.is_add_one_closed(closed, candidate) {
                return true;
            }
        }
        false
    }

    fn profile_delete_parent(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let mut profile = vec![0u128; self.n + 1];
        let mut seen = 0u128;
        let log_every = profile_log_every();

        fn dfs(
            system: &WideHornSystem,
            closed: WideMask,
            forced: &WideMask,
            profile: &mut [u128],
            seen: &mut u128,
            stats: bool,
            started: &Instant,
            log_every: u128,
        ) {
            *seen += 1;
            profile[WideHornSystem::count_ones(&closed, system.words)] += 1;
            if stats && *seen % log_every == 0 {
                eprintln!(
                    "[op-profile-rs delete-parent] closed={} elapsed={:.3}s",
                    *seen,
                    started.elapsed().as_secs_f64()
                );
            }

            for source in 0..system.n {
                if !WideHornSystem::is_set(&closed, source)
                    || WideHornSystem::is_set(forced, source)
                    || !system.is_deletable_naive(&closed, source, forced)
                {
                    continue;
                }
                let mut next = closed;
                WideHornSystem::clear_bit(&mut next, source);
                if system.has_smaller_addable_parent(&next, source) {
                    continue;
                }
                dfs(system, next, forced, profile, seen, stats, started, log_every);
            }
        }

        dfs(
            self,
            self.full_mask(),
            &forced,
            &mut profile,
            &mut seen,
            stats,
            &started,
            log_every,
        );

        if stats {
            eprintln!(
                "[op-profile-rs delete-parent] done closed={} elapsed={:.3}s",
                seen,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn profile_delete_parent_incremental(&self, stats: bool) -> Vec<u128> {
        let started = Instant::now();
        let forced = self.forced_mask();
        let log_every = profile_log_every();
        let mut profile = vec![0u128; self.n + 1];
        let mut seen = 0u128;
        let mut missing = vec![0u16; self.rule_targets.len()];
        let mut blockers = vec![0u32; self.n];

        for (rule_index, &target) in self.rule_targets.iter().enumerate() {
            if !Self::is_set(&self.rule_premises[rule_index], target) {
                blockers[target] += 1;
            }
        }

        fn apply_delete(
            system: &WideHornSystem,
            source: usize,
            missing: &mut [u16],
            blockers: &mut [u32],
        ) {
            for &rule_index in &system.rules_by_source[source] {
                let target = system.rule_targets[rule_index];
                if !WideHornSystem::is_set(&system.rule_premises[rule_index], target)
                    && missing[rule_index] == 0
                {
                    blockers[target] -= 1;
                }
                missing[rule_index] += 1;
            }
        }

        fn undo_delete(
            system: &WideHornSystem,
            source: usize,
            missing: &mut [u16],
            blockers: &mut [u32],
        ) {
            for &rule_index in &system.rules_by_source[source] {
                missing[rule_index] -= 1;
                let target = system.rule_targets[rule_index];
                if !WideHornSystem::is_set(&system.rule_premises[rule_index], target)
                    && missing[rule_index] == 0
                {
                    blockers[target] += 1;
                }
            }
        }

        fn is_add_one_closed_incremental(
            system: &WideHornSystem,
            closed: &WideMask,
            candidate: usize,
            missing: &[u16],
        ) -> bool {
            for &rule_index in &system.rules_by_source[candidate] {
                if missing[rule_index] == 1 {
                    let target = system.rule_targets[rule_index];
                    if !WideHornSystem::is_set(closed, target) {
                        return false;
                    }
                }
            }
            true
        }

        fn has_smaller_addable_parent_incremental(
            system: &WideHornSystem,
            closed: &WideMask,
            source: usize,
            missing: &[u16],
        ) -> bool {
            for candidate in 0..source {
                if !WideHornSystem::is_set(closed, candidate)
                    && is_add_one_closed_incremental(system, closed, candidate, missing)
                {
                    return true;
                }
            }
            false
        }

        fn dfs(
            system: &WideHornSystem,
            closed: WideMask,
            forced: &WideMask,
            missing: &mut [u16],
            blockers: &mut [u32],
            profile: &mut [u128],
            seen: &mut u128,
            stats: bool,
            started: &Instant,
            log_every: u128,
        ) {
            *seen += 1;
            profile[WideHornSystem::count_ones(&closed, system.words)] += 1;
            if stats && *seen % log_every == 0 {
                eprintln!(
                    "[op-profile-rs delete-parent-inc] closed={} elapsed={:.3}s",
                    *seen,
                    started.elapsed().as_secs_f64()
                );
            }

            for source in 0..system.n {
                if !WideHornSystem::is_set(&closed, source)
                    || WideHornSystem::is_set(forced, source)
                    || blockers[source] != 0
                {
                    continue;
                }
                let mut next = closed;
                WideHornSystem::clear_bit(&mut next, source);
                apply_delete(system, source, missing, blockers);
                let skip = has_smaller_addable_parent_incremental(system, &next, source, missing);
                if !skip {
                    dfs(
                        system,
                        next,
                        forced,
                        missing,
                        blockers,
                        profile,
                        seen,
                        stats,
                        started,
                        log_every,
                    );
                }
                undo_delete(system, source, missing, blockers);
            }
        }

        dfs(
            self,
            self.full_mask(),
            &forced,
            &mut missing,
            &mut blockers,
            &mut profile,
            &mut seen,
            stats,
            &started,
            log_every,
        );

        if stats {
            eprintln!(
                "[op-profile-rs delete-parent-inc] done closed={} elapsed={:.3}s",
                seen,
                started.elapsed().as_secs_f64()
            );
        }
        profile
    }

    fn components(&self) -> Vec<Vec<usize>> {
        let mut uf = UnionFind::new(self.n);
        for (rule_index, &target) in self.rule_targets.iter().enumerate() {
            let premise = &self.rule_premises[rule_index];
            for source in 0..self.n {
                if Self::is_set(premise, source) {
                    uf.union(target, source);
                }
            }
        }
        uf.components()
    }

    fn sub_system(&self, component: &[usize]) -> WideHornSystem {
        let mut old_to_new = vec![usize::MAX; self.n];
        for (new, &old) in component.iter().enumerate() {
            old_to_new[old] = new;
        }

        let n = component.len();
        let words = (n + 63) / 64;
        let mut rule_premises = Vec::new();
        let mut rule_targets = Vec::new();
        let mut rule_sizes = Vec::new();
        let mut rules_by_source = vec![Vec::new(); n];
        let mut premises_by_target = vec![Vec::new(); n];
        let mut empty_targets = Vec::new();

        for &target in &self.empty_targets {
            let mapped_target = old_to_new[target];
            if mapped_target != usize::MAX {
                empty_targets.push(mapped_target);
            }
        }

        for (old_rule_index, &old_target) in self.rule_targets.iter().enumerate() {
            let target = old_to_new[old_target];
            if target == usize::MAX {
                continue;
            }
            let old_premise = &self.rule_premises[old_rule_index];
            let mut premise = [0u64; MAX_WIDE_WORDS];
            for old_source in 0..self.n {
                if Self::is_set(old_premise, old_source) {
                    let source = old_to_new[old_source];
                    debug_assert_ne!(source, usize::MAX);
                    Self::set_bit(&mut premise, source);
                }
            }
            if Self::is_set(&premise, target) {
                continue;
            }

            let rule_index = rule_targets.len();
            rule_premises.push(premise);
            rule_targets.push(target);
            rule_sizes.push(Self::count_ones(&premise, words) as u16);
            premises_by_target[target].push(premise);
            for source in 0..n {
                if Self::is_set(&premise, source) {
                    rules_by_source[source].push(rule_index);
                }
            }
        }

        WideHornSystem {
            n,
            words,
            rule_premises,
            rule_targets,
            rule_sizes,
            rules_by_source,
            premises_by_target,
            empty_targets,
        }
    }

    fn profile_direct(&self, algo: &str, stats: bool) -> Result<Vec<u128>, String> {
        match algo {
            "closure" => Ok(self.profile_closure(stats)),
            "delete-naive" => Ok(self.profile_delete_naive(stats)),
            "delete-layer" => Ok(self.profile_delete_layer(stats)),
            "delete-layer-par" => Ok(self.profile_delete_layer_par(stats)),
            "delete-level" => Ok(self.profile_delete_level(stats)),
            "delete-level-par" => Ok(self.profile_delete_level_par(stats)),
            "delete-incremental" => Ok(self.profile_delete_incremental(stats)),
            "delete-parent" => Ok(self.profile_delete_parent(stats)),
            "delete-parent-inc" => Ok(self.profile_delete_parent_incremental(stats)),
            other => Err(format!("unsupported OP_PROFILE_ALGO={other}")),
        }
    }

    fn profile_factored(&self, algo: &str, stats: bool) -> Result<Vec<u128>, String> {
        let components = self.components();
        if components.len() <= 1 {
            return self.profile_direct(algo, stats);
        }
        if stats {
            let sizes: Vec<usize> = components.iter().map(Vec::len).collect();
            eprintln!(
                "[op-profile-rs factor] components={} sizes={:?}",
                sizes.len(),
                sizes
            );
        }
        let mut profile = vec![1u128];
        for component in components {
            let sub = self.sub_system(&component);
            let sub_profile = sub.profile_direct(algo, stats)?;
            profile = convolve_profiles(&profile, &sub_profile);
        }
        Ok(profile)
    }
}

enum ParsedSystem {
    Small(HornSystem),
    Wide(WideHornSystem),
}

fn parse_v1(
    header_parts: &mut std::str::SplitWhitespace<'_>,
    lines: std::str::Lines<'_>,
) -> Result<HornSystem, String> {
    let n: usize = header_parts
        .next()
        .ok_or_else(|| "missing n".to_string())?
        .parse()
        .map_err(|err| format!("bad n: {err}"))?;
    if n > 64 {
        return Err(format!("n={n} exceeds u64 mask limit"));
    }
    let rule_count: usize = header_parts
        .next()
        .ok_or_else(|| "missing rule count".to_string())?
        .parse()
        .map_err(|err| format!("bad rule count: {err}"))?;

    let mut rule_targets = Vec::with_capacity(rule_count);
    let mut rule_premises = Vec::with_capacity(rule_count);
    let mut rule_sizes = Vec::with_capacity(rule_count);
    let mut rules_by_source = vec![Vec::new(); n];
    let mut premises_by_target = vec![Vec::new(); n];
    let mut empty_targets = Vec::new();
    let mut seen_rules = 0usize;

    for (line_index, line) in lines.enumerate() {
        let mut parts = line.split_whitespace();
        let target: usize = parts
            .next()
            .ok_or_else(|| format!("line {}: missing target", line_index + 2))?
            .parse()
            .map_err(|err| format!("line {}: bad target: {err}", line_index + 2))?;
        if target >= n {
            return Err(format!("line {}: target {target} out of range", line_index + 2));
        }
        let premise: u64 = parts
            .next()
            .ok_or_else(|| format!("line {}: missing premise", line_index + 2))?
            .parse()
            .map_err(|err| format!("line {}: bad premise: {err}", line_index + 2))?;
        seen_rules += 1;
        if premise == 0 {
            empty_targets.push(target);
            continue;
        }
        if n < 64 && premise >> n != 0 {
            return Err(format!("line {}: premise has bits outside n", line_index + 2));
        }
        if premise & (1u64 << target) != 0 {
            continue;
        }

        let rule_index = rule_targets.len();
        rule_premises.push(premise);
        rule_targets.push(target);
        rule_sizes.push(premise.count_ones() as u16);
        premises_by_target[target].push(premise);

        let mut mask = premise;
        while mask != 0 {
            let bit = mask & mask.wrapping_neg();
            rules_by_source[bit.trailing_zeros() as usize].push(rule_index);
            mask ^= bit;
        }
    }

    if seen_rules != rule_count {
        return Err(format!(
            "header declared {rule_count} rules but input contained {seen_rules}"
        ));
    }

    Ok(HornSystem {
        n,
        rule_premises,
        rule_targets,
        rule_sizes,
        rules_by_source,
        premises_by_target,
        empty_targets,
    })
}

fn parse_v2(
    header_parts: &mut std::str::SplitWhitespace<'_>,
    lines: impl Iterator<Item = String>,
) -> Result<WideHornSystem, String> {
    let n: usize = header_parts
        .next()
        .ok_or_else(|| "missing n".to_string())?
        .parse()
        .map_err(|err| format!("bad n: {err}"))?;
    let rule_count: usize = header_parts
        .next()
        .ok_or_else(|| "missing rule count".to_string())?
        .parse()
        .map_err(|err| format!("bad rule count: {err}"))?;
    let words: usize = header_parts
        .next()
        .ok_or_else(|| "missing word count".to_string())?
        .parse()
        .map_err(|err| format!("bad word count: {err}"))?;
    if words != (n + 63) / 64 {
        return Err(format!("word count {words} does not match n={n}"));
    }
    if words > MAX_WIDE_WORDS {
        return Err(format!(
            "n={n} requires {words} words; this optimized profiler supports at most {} words",
            MAX_WIDE_WORDS
        ));
    }

    let mut rule_targets = Vec::with_capacity(rule_count);
    let mut rule_premises = Vec::with_capacity(rule_count);
    let mut rule_sizes = Vec::with_capacity(rule_count);
    let mut rules_by_source = vec![Vec::new(); n];
    let mut premises_by_target = vec![Vec::new(); n];
    let mut empty_targets = Vec::new();
    let mut seen_rules = 0usize;

    for (line_index, line) in lines.enumerate() {
        let mut parts = line.split_whitespace();
        let target: usize = parts
            .next()
            .ok_or_else(|| format!("line {}: missing target", line_index + 2))?
            .parse()
            .map_err(|err| format!("line {}: bad target: {err}", line_index + 2))?;
        if target >= n {
            return Err(format!("line {}: target {target} out of range", line_index + 2));
        }

        let mut premise = [0u64; MAX_WIDE_WORDS];
        for word_index in 0..words {
            let word: u64 = parts
                .next()
                .ok_or_else(|| {
                    format!(
                        "line {}: missing premise word {}",
                        line_index + 2,
                        word_index
                    )
                })?
                .parse()
                .map_err(|err| {
                    format!(
                        "line {}: bad premise word {}: {err}",
                        line_index + 2,
                        word_index
                    )
                })?;
            premise[word_index] = word;
        }
        seen_rules += 1;

        if premise.iter().take(words).all(|&word| word == 0) {
            empty_targets.push(target);
            continue;
        }
        if WideHornSystem::is_set(&premise, target) {
            continue;
        }

        let rule_index = rule_targets.len();
        rule_premises.push(premise);
        rule_targets.push(target);
        rule_sizes.push(WideHornSystem::count_ones(&premise, words) as u16);
        premises_by_target[target].push(premise);
        for source in 0..n {
            if WideHornSystem::is_set(&premise, source) {
                rules_by_source[source].push(rule_index);
            }
        }
    }

    if seen_rules != rule_count {
        return Err(format!(
            "header declared {rule_count} rules but input contained {seen_rules}"
        ));
    }

    Ok(WideHornSystem {
        n,
        words,
        rule_premises,
        rule_targets,
        rule_sizes,
        rules_by_source,
        premises_by_target,
        empty_targets,
    })
}

fn parse_input(input: &str) -> Result<ParsedSystem, String> {
    let mut raw_lines = input.lines().filter(|line| !line.trim().is_empty());
    let header = raw_lines.next().ok_or_else(|| "missing header".to_string())?;
    let mut header_parts = header.split_whitespace();
    let magic = header_parts.next().ok_or_else(|| "missing magic".to_string())?;
    let lines: Vec<String> = raw_lines.map(str::to_owned).collect();
    match magic {
        "OP_PROFILE_V1" => {
            let joined = lines.join("\n");
            parse_v1(&mut header_parts, joined.lines()).map(ParsedSystem::Small)
        }
        "OP_PROFILE_V2" => parse_v2(&mut header_parts, lines.into_iter()).map(ParsedSystem::Wide),
        _ => Err(format!("unsupported magic {magic}")),
    }
}

fn main() {
    let mut input = String::new();
    if let Err(err) = io::stdin().read_to_string(&mut input) {
        eprintln!("failed to read stdin: {err}");
        std::process::exit(2);
    }

    let stats = env::var_os("OP_PROFILE_STATS").is_some();
    let algo = env::var("OP_PROFILE_ALGO").unwrap_or_else(|_| "closure".to_string());
    let system = match parse_input(&input) {
        Ok(system) => system,
        Err(err) => {
            eprintln!("{err}");
            std::process::exit(2);
        }
    };

    let profile_result = match system {
        ParsedSystem::Small(system) => {
            if stats {
                let incidence: usize = system.rules_by_source.iter().map(Vec::len).sum();
                let max_source = system
                    .rules_by_source
                    .iter()
                    .map(Vec::len)
                    .max()
                    .unwrap_or(0);
                eprintln!(
                    "[op-profile-rs] n={} rules={} empty={} incidence={} max_rules/source={}",
                    system.n,
                    system.rule_targets.len(),
                    system.empty_targets.len(),
                    incidence,
                    max_source
                );
            }
            system.profile_factored(algo.as_str(), stats)
        }
        ParsedSystem::Wide(system) => {
            if stats {
                let incidence: usize = system.rules_by_source.iter().map(Vec::len).sum();
                let max_source = system
                    .rules_by_source
                    .iter()
                    .map(Vec::len)
                    .max()
                    .unwrap_or(0);
                eprintln!(
                    "[op-profile-rs] n={} words={} rules={} empty={} incidence={} max_rules/source={}",
                    system.n,
                    system.words,
                    system.rule_targets.len(),
                    system.empty_targets.len(),
                    incidence,
                    max_source
                );
            }
            system.profile_factored(algo.as_str(), stats)
        }
    };
    let profile = match profile_result {
        Ok(profile) => profile,
        Err(err) => {
            eprintln!("{err}");
            std::process::exit(2);
        }
    };
    print!("PROFILE");
    for value in profile {
        print!(" {value}");
    }
    println!();
}
