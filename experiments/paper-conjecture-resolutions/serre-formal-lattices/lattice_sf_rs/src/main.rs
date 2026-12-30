//! Enumerate finite lattices by size (as meet-semilattices with bottom plus a top)
//! and test combinatorial Serre formality of their incidence algebras.
//! Port of lattice_sf.py; same encoding (up-masks, bit j of up[i] set iff i <= j).
use rayon::prelude::*;
use std::collections::HashSet;

const MAXN: usize = 16;
type Up = Vec<u16>;

fn down_masks(up: &[u16]) -> Vec<u16> {
    let m = up.len();
    let mut down = vec![0u16; m];
    for i in 0..m {
        let mut u = up[i];
        while u != 0 {
            let j = u.trailing_zeros() as usize;
            down[j] |= 1 << i;
            u &= u - 1;
        }
    }
    down
}

fn bits(mut mask: u16) -> impl Iterator<Item = usize> {
    std::iter::from_fn(move || {
        if mask == 0 { None } else { let j = mask.trailing_zeros() as usize; mask &= mask - 1; Some(j) }
    })
}

fn refine(up: &[u16], down: &[u16], colors: &mut Vec<u32>) {
    let m = up.len();
    loop {
        let mut sig: Vec<(u32, Vec<u32>, Vec<u32>)> = Vec::with_capacity(m);
        for i in 0..m {
            let mut a: Vec<u32> = bits(up[i]).filter(|&j| j != i).map(|j| colors[j]).collect();
            a.sort_unstable();
            let mut b: Vec<u32> = bits(down[i]).filter(|&j| j != i).map(|j| colors[j]).collect();
            b.sort_unstable();
            sig.push((colors[i], a, b));
        }
        let mut keys: Vec<&(u32, Vec<u32>, Vec<u32>)> = sig.iter().collect();
        keys.sort();
        keys.dedup();
        let nclasses_old = { let mut c = colors.clone(); c.sort_unstable(); c.dedup(); c.len() };
        let newcolors: Vec<u32> = sig.iter().map(|s| keys.binary_search(&s).unwrap() as u32).collect();
        *colors = newcolors;
        if keys.len() == nclasses_old { return; }
    }
}

fn encode(up: &[u16], order: &[usize]) -> Vec<u16> {
    let m = up.len();
    let mut pos = vec![0usize; m];
    for (i, &v) in order.iter().enumerate() { pos[v] = i; }
    order.iter().map(|&v| { let mut r = 0u16; for j in bits(up[v]) { r |= 1 << pos[j]; } r }).collect()
}

fn canon_rec(up: &[u16], down: &[u16], colors: Vec<u32>, best: &mut Option<Vec<u16>>) {
    let m = up.len();
    // classes
    let mut classes: Vec<(u32, Vec<usize>)> = Vec::new();
    for i in 0..m {
        match classes.iter_mut().find(|(c, _)| *c == colors[i]) {
            Some((_, v)) => v.push(i),
            None => classes.push((colors[i], vec![i])),
        }
    }
    let nontriv: Vec<&(u32, Vec<usize>)> = classes.iter().filter(|(_, v)| v.len() > 1).collect();
    if nontriv.is_empty() {
        let mut order: Vec<usize> = (0..m).collect();
        order.sort_by_key(|&i| colors[i]);
        let enc = encode(up, &order);
        if best.is_none() || &enc < best.as_ref().unwrap() { *best = Some(enc); }
        return;
    }
    let (ccol, cl) = nontriv.iter().min_by_key(|(c, v)| (v.len(), *c)).map(|(c, v)| (*c, v.clone())).unwrap();
    let mut clmask = 0u16; for &v in &cl { clmask |= 1 << v; }
    let u0 = up[cl[0]] & !clmask; let d0 = down[cl[0]] & !clmask;
    let twins = cl.iter().all(|&v| (up[v] & !clmask) == u0 && (down[v] & !clmask) == d0 && (up[v] & clmask) == (1 << v));
    let cands: Vec<usize> = if twins { vec![cl[0]] } else { cl.clone() };
    for v in cands {
        let mut c2: Vec<u32> = colors.iter().map(|&c| if c < ccol { c } else { c + 1 }).collect();
        c2[v] = ccol;
        refine(up, down, &mut c2);
        canon_rec(up, down, c2, best);
    }
}

fn canonical(up: &[u16]) -> Vec<u16> {
    let down = down_masks(up);
    let mut colors = vec![0u32; up.len()];
    refine(up, &down, &mut colors);
    let mut best = None;
    canon_rec(up, &down, colors, &mut best);
    best.unwrap()
}

/// Order ideals D containing the bottom such that D ∩ ↓y has a maximum for all y.
fn ideals_with_max_condition(up: &[u16], down: &[u16]) -> Vec<u16> {
    let m = up.len();
    let full: u16 = if m == 16 { u16::MAX } else { (1u16 << m) - 1 };
    let bottom = (0..m).find(|&i| up[i] == full).expect("no bottom");
    let mut meet = vec![vec![0usize; m]; m];
    for a in 0..m { for b in 0..m {
        let common = down[a] & down[b];
        let c = bits(common).find(|&c| down[c] == common).expect("not a meet-semilattice");
        meet[a][b] = c;
    }}
    let elems: Vec<usize> = (0..m).filter(|&i| i != bottom).collect();
    let mut results = vec![1u16 << bottom];
    fn dfs(start: usize, chain: &mut Vec<usize>, dmask: u16, up: &[u16], down: &[u16], meet: &Vec<Vec<usize>>, elems: &[usize], m: usize, results: &mut Vec<u16>) {
        for idx in start..elems.len() {
            let a = elems[idx];
            // maximal elements of a join-closed down-set have no common upper bound pairwise
            if chain.iter().any(|&b| (up[b] & up[a]) != 0) { continue; }
            chain.push(a);
            let newmask = dmask | down[a];
            let mut ok = true;
            for y in 0..m {
                let ms: Vec<usize> = chain.iter().map(|&b| meet[b][y]).collect();
                let has_top = ms.iter().any(|&c| ms.iter().all(|&d| (up[d] >> c) & 1 == 1));
                if !has_top { ok = false; break; }
            }
            if ok { results.push(newmask); }
            dfs(idx + 1, chain, newmask, up, down, meet, elems, m, results);
            chain.pop();
        }
    }
    let mut chain = Vec::new();
    dfs(0, &mut chain, 1 << bottom, up, down, &meet, &elems, m, &mut results);
    results
}

fn extend(up: &[u16]) -> Vec<Up> {
    let m = up.len();
    let down = down_masks(up);
    ideals_with_max_condition(up, &down).into_iter().map(|d| {
        let mut new: Vec<u16> = up.to_vec();
        for e in bits(d) { new[e] |= 1 << m; }
        new.push(1 << m);
        new
    }).collect()
}

/// Flat storage of a level: all semilattices with `stride` elements, concatenated.
struct Level { stride: usize, data: Vec<u16> }
impl Level {
    fn len(&self) -> usize { if self.stride == 0 { 0 } else { self.data.len() / self.stride } }
    fn iter(&self) -> impl Iterator<Item = &[u16]> { self.data.chunks_exact(self.stride) }
    fn par_iter(&self) -> rayon::slice::ChunksExact<'_, u16> { self.data.par_chunks_exact(self.stride) }
}

/// Cheap isomorphism invariant of a child used to split the deduplication into passes.
fn bucket_key(up: &[u16]) -> u32 {
    let m = up.len();
    let down = down_masks(up);
    let maximal = (0..m).filter(|&i| up[i].count_ones() == 1).count() as u32;
    let atoms = (0..m).filter(|&i| down[i].count_ones() == 2).count() as u32;
    maximal * 32 + atoms
}

fn next_level(level: &Level, passes: usize) -> Level {
    let stride = level.stride + 1;
    // pass 0: count children per bucket key
    let counts: Vec<std::collections::HashMap<u32, u64>> = level.par_iter().fold(std::collections::HashMap::new, |mut acc, up| {
        for new in extend(up) { *acc.entry(bucket_key(&new)).or_insert(0) += 1; }
        acc
    }).collect();
    let mut total: std::collections::HashMap<u32, u64> = std::collections::HashMap::new();
    for c in counts { for (k, v) in c { *total.entry(k).or_insert(0) += v; } }
    let mut keys: Vec<(u32, u64)> = total.into_iter().collect();
    keys.sort();
    let grand: u64 = keys.iter().map(|x| x.1).sum();
    // group keys into `passes` contiguous groups of roughly equal raw size
    let mut groups: Vec<Vec<u32>> = Vec::new();
    let mut cur: Vec<u32> = Vec::new(); let mut cursum = 0u64;
    let target = grand / passes as u64 + 1;
    for (k, v) in keys { cur.push(k); cursum += v; if cursum >= target { groups.push(std::mem::take(&mut cur)); cursum = 0; } }
    if !cur.is_empty() { groups.push(cur); }
    let mut out: Vec<u16> = Vec::new();
    for group in &groups {
        let gset: HashSet<u32> = group.iter().cloned().collect();
        let chunks: Vec<HashSet<Up>> = level.par_iter().fold(HashSet::new, |mut set, up| {
            for new in extend(up) { if gset.contains(&bucket_key(&new)) { set.insert(canonical(&new)); } }
            set
        }).collect();
        let mut merged: Vec<Up> = chunks.into_iter().flat_map(|s| s.into_iter()).collect();
        merged.par_sort_unstable();
        merged.dedup();
        for u in merged { out.extend_from_slice(&u); }
        eprintln!("#   pass done: {} keys, cumulative {} lattices", group.len(), out.len() / stride);
    }
    Level { stride, data: out }
}

fn add_top(up: &[u16]) -> Up {
    let m = up.len();
    let mut v: Vec<u16> = up.iter().map(|&u| u | (1 << m)).collect();
    v.push(1 << m);
    v
}

// ---------------------------------------------------------------- Coxeter test (exact i64 with rationals avoided:
// zeta is unitriangular after a linear extension, so its inverse is integral (Moebius).)

fn zeta(up: &[u16]) -> Vec<Vec<i64>> {
    let n = up.len();
    (0..n).map(|i| (0..n).map(|j| ((up[i] >> j) & 1) as i64).collect()).collect()
}

fn moebius(up: &[u16]) -> Vec<Vec<i64>> {
    // inverse of zeta: mu(i,j) via recursion on the interval
    let n = up.len();
    let mut mu = vec![vec![0i64; n]; n];
    for i in 0..n {
        // process j in order of increasing interval size
        let mut js: Vec<usize> = bits(up[i]).collect();
        js.sort_by_key(|&j| (up[i] & down_mask_of(up, j)).count_ones());
        for j in js {
            if j == i { mu[i][j] = 1; continue; }
            let mut s = 0i64;
            for k in bits(up[i] & down_mask_of(up, j)) { if k != j { s += mu[i][k]; } }
            mu[i][j] = -s;
        }
    }
    mu
}

fn down_mask_of(up: &[u16], j: usize) -> u16 {
    let mut d = 0u16;
    for i in 0..up.len() { if (up[i] >> j) & 1 == 1 { d |= 1 << i; } }
    d
}

fn comb_serre_formal(up: &[u16]) -> Option<(Vec<usize>, Vec<usize>)> {
    let n = up.len();
    let om = zeta(up);
    let inv = moebius(up);
    // C = -om^T * inv
    let mut c = vec![vec![0i64; n]; n];
    for i in 0..n { for j in 0..n { let mut s = 0; for t in 0..n { s += om[t][i] * inv[t][j]; } c[i][j] = -s; } }
    let mut proj: Vec<(Vec<i64>, usize)> = Vec::new();
    for i in 0..n {
        let col: Vec<i64> = (0..n).map(|r| om[r][i]).collect();
        proj.push((col.iter().map(|x| -x).collect(), i));
        proj.push((col, i));
    }
    let mut ns = Vec::new(); let mut pi = Vec::new();
    for i in 0..n {
        let mut v: Vec<i64> = om[i].clone();
        let mut seen: HashSet<Vec<i64>> = HashSet::new();
        let mut k = 0usize;
        loop {
            let pos = v.iter().all(|&x| x >= 0); let neg = v.iter().all(|&x| x <= 0);
            if !(pos || neg) { return None; }
            if let Some((_, j)) = proj.iter().find(|(p, _)| *p == v) { ns.push(k); pi.push(*j); break; }
            if !seen.insert(v.clone()) || k > 5000 { return None; }
            let nv: Vec<i64> = (0..n).map(|r| (0..n).map(|t| c[r][t] * v[t]).sum()).collect();
            v = nv; k += 1;
        }
    }
    let mut sp = pi.clone(); sp.sort_unstable(); sp.dedup();
    if sp.len() != n { return None; }
    Some((ns, pi))
}

fn fmt_tuple<T: std::fmt::Display>(v: &[T]) -> String {
    format!("({})", v.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(", "))
}

fn save_level(level: &Level, path: &str) {
    use std::io::Write;
    let mut f = std::io::BufWriter::new(std::fs::File::create(path).unwrap());
    f.write_all(&(level.stride as u64).to_le_bytes()).unwrap();
    for &x in &level.data { f.write_all(&x.to_le_bytes()).unwrap(); }
}

fn load_level(path: &str) -> Level {
    let bytes = std::fs::read(path).unwrap();
    let stride = u64::from_le_bytes(bytes[0..8].try_into().unwrap()) as usize;
    let data: Vec<u16> = bytes[8..].chunks_exact(2).map(|c| u16::from_le_bytes([c[0], c[1]])).collect();
    Level { stride, data }
}

/// Raw scan of the children of the parents in `level[lo..hi]`; prints canonical hits.
fn scan_children(level: &Level, lo: usize, hi: usize, target: usize, t0: &std::time::Instant, label: &str) {
    let raw_total = std::sync::atomic::AtomicU64::new(0);
    let slice = &level.data[lo * level.stride..hi * level.stride];
    let hits: Vec<Up> = slice.par_chunks_exact(level.stride).flat_map_iter(|up| {
        let ch = extend(up);
        raw_total.fetch_add(ch.len() as u64, std::sync::atomic::Ordering::Relaxed);
        ch.into_iter().filter_map(|c| { let l = add_top(&c); if comb_serre_formal(&l).is_some() { Some(canonical(&l)) } else { None } }).collect::<Vec<_>>().into_iter()
    }).collect();
    let mut uniq: Vec<Up> = hits.into_iter().collect::<HashSet<_>>().into_iter().collect();
    uniq.sort();
    for l in &uniq {
        let (ns, pi) = comb_serre_formal(l).unwrap();
        println!("HIT {} {} {} {}", target, fmt_tuple(l), fmt_tuple(&ns), fmt_tuple(&pi));
    }
    println!("# scanraw n={} {}: {} combinatorially Serre formal lattices (deduplicated within this chunk) among {} raw (non-deduplicated) lattices with {} elements from parents [{}, {}); {:.1}s", target, label, uniq.len(), raw_total.load(std::sync::atomic::Ordering::Relaxed), target, lo, hi, t0.elapsed().as_secs_f64());
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args[1].as_str();
    let t0 = std::time::Instant::now();
    if mode == "scanfile" {
        // scanfile <levelfile> <chunk_index> <num_chunks>
        let level = load_level(&args[2]);
        let i: usize = args[3].parse().unwrap(); let k: usize = args[4].parse().unwrap();
        let n = level.len();
        let lo = i * n / k; let hi = (i + 1) * n / k;
        eprintln!("# loaded level stride={} count={} chunk {}/{} -> parents [{},{})", level.stride, n, i, k, lo, hi);
        scan_children(&level, lo, hi, level.stride + 2, &t0, &format!("chunk {}/{}", i, k));
        return;
    }
    let nmax: usize = args[2].parse().unwrap();
    let passes: usize = args.get(4).map(|s| s.parse().unwrap()).unwrap_or(1);
    let mut level = Level { stride: 1, data: vec![1u16] };
    for n in 2..=nmax {
        // level holds semilattices with n-1 elements after this step
        if n >= 3 { level = next_level(&level, if n - 1 >= 15 { passes } else { 1 }); }
        let count = level.len();
        eprintln!("# n={} lattices={} t={:.1}s", n, count, t0.elapsed().as_secs_f64());
        if mode == "scan" && n >= args.get(3).map(|s| s.parse().unwrap()).unwrap_or(1) {
            let hits: Vec<String> = level.par_iter().filter_map(|up| {
                let l = add_top(up);
                comb_serre_formal(&l).map(|(ns, pi)| format!("HIT {} {} {} {}", n, fmt_tuple(&l), fmt_tuple(&ns), fmt_tuple(&pi)))
            }).collect();
            for h in &hits { println!("{}", h); }
            println!("# scan n={}: {} combinatorially Serre formal lattices out of {}; {:.1}s", n, hits.len(), count, t0.elapsed().as_secs_f64());
        }
        if mode == "genlevel" && n == nmax {
            // save the semilattices with n-1 elements
            save_level(&level, &args[3]);
            eprintln!("# saved level stride={} count={} to {}", level.stride, level.len(), args[3]);
            break;
        }
        if mode == "scanraw" && n + 1 == args[3].parse::<usize>().unwrap() {
            // final level: children of `level` are all lattices with n+1 elements (with repetition);
            // test each without canonical dedupe and dedupe only the hits.
            let target = n + 1;
            let raw_total = std::sync::atomic::AtomicU64::new(0);
            let hits: Vec<Up> = level.par_iter().flat_map_iter(|up| {
                let ch = extend(up);
                raw_total.fetch_add(ch.len() as u64, std::sync::atomic::Ordering::Relaxed);
                ch.into_iter().filter_map(|c| { let l = add_top(&c); if comb_serre_formal(&l).is_some() { Some(canonical(&l)) } else { None } }).collect::<Vec<_>>().into_iter()
            }).collect();
            let mut uniq: Vec<Up> = hits.into_iter().collect::<HashSet<_>>().into_iter().collect();
            uniq.sort();
            for l in &uniq {
                let (ns, pi) = comb_serre_formal(l).unwrap();
                println!("HIT {} {} {} {}", target, fmt_tuple(l), fmt_tuple(&ns), fmt_tuple(&pi));
            }
            println!("# scanraw n={}: {} combinatorially Serre formal lattices among {} raw (non-deduplicated) lattices with {} elements; {:.1}s", target, uniq.len(), raw_total.load(std::sync::atomic::Ordering::Relaxed), target, t0.elapsed().as_secs_f64());
            break;
        }
        if n == MAXN { break; }
    }
}
