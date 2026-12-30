//! Exact target-clique decision for a DIMACS graph.

use std::env;
use std::fs;
use std::process;
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::{Duration, Instant};

#[derive(Clone)]
struct Bits {
    words: Vec<u64>,
}

impl Bits {
    fn empty(word_count: usize) -> Self {
        Self { words: vec![0; word_count] }
    }

    fn full(vertex_count: usize) -> Self {
        let word_count = vertex_count.div_ceil(64);
        let mut result = Self { words: vec![u64::MAX; word_count] };
        if vertex_count % 64 != 0 {
            result.words[word_count - 1] = (1_u64 << (vertex_count % 64)) - 1;
        }
        result
    }

    fn is_empty(&self) -> bool {
        self.words.iter().all(|word| *word == 0)
    }

    fn contains(&self, vertex: usize) -> bool {
        self.words[vertex / 64] & (1_u64 << (vertex % 64)) != 0
    }

    fn insert(&mut self, vertex: usize) {
        self.words[vertex / 64] |= 1_u64 << (vertex % 64);
    }

    fn remove(&mut self, vertex: usize) {
        self.words[vertex / 64] &= !(1_u64 << (vertex % 64));
    }

    fn count(&self) -> usize {
        self.words.iter().map(|word| word.count_ones() as usize).sum()
    }

    fn first(&self) -> Option<usize> {
        self.words.iter().enumerate().find_map(|(index, word)| {
            (*word != 0).then(|| index * 64 + word.trailing_zeros() as usize)
        })
    }

    fn intersection(&self, other: &Self) -> Self {
        Self {
            words: self.words.iter().zip(&other.words)
                .map(|(left, right)| left & right)
                .collect(),
        }
    }

    fn subtract_neighbors(&mut self, neighbors: &Self) {
        for (word, forbidden) in self.words.iter_mut().zip(&neighbors.words) {
            *word &= !forbidden;
        }
    }
}

struct Solver {
    adjacency: Vec<Bits>,
    target: usize,
    nodes: u64,
    started: Instant,
    last_report: Instant,
    abort: Arc<AtomicBool>,
}

impl Solver {
    fn color_sort(&self, candidates: &Bits) -> (Vec<usize>, Vec<usize>) {
        let mut order = Vec::with_capacity(candidates.count());
        let mut bounds = Vec::with_capacity(order.capacity());
        let mut uncolored = candidates.clone();
        let mut color = 0;
        while !uncolored.is_empty() {
            color += 1;
            let mut available = uncolored.clone();
            while let Some(vertex) = available.first() {
                order.push(vertex);
                bounds.push(color);
                uncolored.remove(vertex);
                available.remove(vertex);
                available.subtract_neighbors(&self.adjacency[vertex]);
            }
        }
        (order, bounds)
    }

    fn search(&mut self, clique: &mut Vec<usize>, mut candidates: Bits) -> bool {
        if self.abort.load(Ordering::Relaxed) {
            return false;
        }
        self.nodes += 1;
        if self.nodes % 10_000_000 == 0 && self.last_report.elapsed() >= Duration::from_secs(5) {
            eprintln!(
                "nodes={} elapsed={:.1}s depth={} candidates={}",
                self.nodes,
                self.started.elapsed().as_secs_f64(),
                clique.len(),
                candidates.count(),
            );
            self.last_report = Instant::now();
        }
        let (order, bounds) = self.color_sort(&candidates);
        for position in (0..order.len()).rev() {
            if clique.len() + bounds[position] < self.target {
                return false;
            }
            let vertex = order[position];
            if !candidates.contains(vertex) {
                continue;
            }
            clique.push(vertex);
            if clique.len() >= self.target {
                return true;
            }
            let next = candidates.intersection(&self.adjacency[vertex]);
            if clique.len() + next.count() >= self.target && self.search(clique, next) {
                return true;
            }
            clique.pop();
            candidates.remove(vertex);
        }
        false
    }
}

fn read_dimacs(path: &str) -> (usize, Vec<(usize, usize)>) {
    let content = fs::read_to_string(path).unwrap_or_else(|error| {
        eprintln!("cannot read {path}: {error}");
        process::exit(2);
    });
    let mut vertex_count = None;
    let mut expected_edges = None;
    let mut edges = Vec::new();
    for line in content.lines() {
        let fields: Vec<_> = line.split_whitespace().collect();
        match fields.as_slice() {
            ["p", "edge", vertices, count] => {
                vertex_count = Some(vertices.parse::<usize>().unwrap());
                expected_edges = Some(count.parse::<usize>().unwrap());
            }
            ["e", left, right] => {
                let left = left.parse::<usize>().unwrap() - 1;
                let right = right.parse::<usize>().unwrap() - 1;
                edges.push((left, right));
            }
            [] | ["c", ..] => {}
            _ => {
                eprintln!("unrecognized DIMACS line: {line}");
                process::exit(2);
            }
        }
    }
    let vertex_count = vertex_count.unwrap_or_else(|| {
        eprintln!("missing DIMACS problem line");
        process::exit(2);
    });
    if Some(edges.len()) != expected_edges {
        eprintln!("edge-count mismatch: parsed {}, expected {:?}", edges.len(), expected_edges);
        process::exit(2);
    }
    (vertex_count, edges)
}

fn split_search_tree(
    solver: &Solver,
    clique: &mut Vec<usize>,
    mut candidates: Bits,
    remaining_depth: usize,
    tasks: &mut Vec<(Vec<usize>, Bits)>,
) -> Option<Vec<usize>> {
    if clique.len() >= solver.target {
        return Some(clique.clone());
    }
    if remaining_depth == 0 {
        tasks.push((clique.clone(), candidates));
        return None;
    }
    let (order, bounds) = solver.color_sort(&candidates);
    for position in (0..order.len()).rev() {
        if clique.len() + bounds[position] < solver.target {
            return None;
        }
        let vertex = order[position];
        if !candidates.contains(vertex) {
            continue;
        }
        clique.push(vertex);
        let next = candidates.intersection(&solver.adjacency[vertex]);
        if clique.len() >= solver.target {
            return Some(clique.clone());
        }
        if clique.len() + next.count() >= solver.target {
            if let Some(answer) = split_search_tree(
                solver,
                clique,
                next,
                remaining_depth - 1,
                tasks,
            ) {
                return Some(answer);
            }
        }
        clique.pop();
        candidates.remove(vertex);
    }
    None
}

fn main() {
    let arguments: Vec<String> = env::args().collect();
    if !(3..=5).contains(&arguments.len()) {
        eprintln!("usage: max_clique GRAPH.clq TARGET [THREADS] [SPLIT_DEPTH]");
        process::exit(2);
    }
    let target = arguments[2].parse::<usize>().unwrap_or_else(|_| {
        eprintln!("invalid target: {}", arguments[2]);
        process::exit(2);
    });
    let thread_count = arguments.get(3).map_or(1, |value| {
        value.parse::<usize>().unwrap_or_else(|_| {
            eprintln!("invalid thread count: {value}");
            process::exit(2);
        })
    });
    if thread_count == 0 {
        eprintln!("thread count must be positive");
        process::exit(2);
    }
    let split_depth = arguments.get(4).map_or(1, |value| {
        value.parse::<usize>().unwrap_or_else(|_| {
            eprintln!("invalid split depth: {value}");
            process::exit(2);
        })
    });
    let (vertex_count, edges) = read_dimacs(&arguments[1]);
    let word_count = vertex_count.div_ceil(64);
    let mut old_adjacency = vec![Bits::empty(word_count); vertex_count];
    for &(left, right) in &edges {
        if left >= vertex_count || right >= vertex_count || left == right {
            eprintln!("invalid edge: {} {}", left + 1, right + 1);
            process::exit(2);
        }
        old_adjacency[left].insert(right);
        old_adjacency[right].insert(left);
    }

    // Relabel by nondecreasing degree.  The coloring routine selects low bits
    // first and the recursive loop explores its order in reverse, so this puts
    // high-degree vertices first in the search.
    let mut new_to_old: Vec<usize> = (0..vertex_count).collect();
    new_to_old.sort_by_key(|vertex| old_adjacency[*vertex].count());
    let mut old_to_new = vec![0; vertex_count];
    for (new, old) in new_to_old.iter().enumerate() {
        old_to_new[*old] = new;
    }
    let mut adjacency = vec![Bits::empty(word_count); vertex_count];
    for &(left, right) in &edges {
        let left = old_to_new[left];
        let right = old_to_new[right];
        adjacency[left].insert(right);
        adjacency[right].insert(left);
    }

    let started = Instant::now();
    let abort = Arc::new(AtomicBool::new(false));
    let root_solver = Solver {
        adjacency: adjacency.clone(),
        target,
        nodes: 0,
        started,
        last_report: started,
        abort: abort.clone(),
    };
    let mut tasks = Vec::new();
    let mut prefix = Vec::new();
    let immediate_answer = split_search_tree(
        &root_solver,
        &mut prefix,
        Bits::full(vertex_count),
        split_depth,
        &mut tasks,
    );
    if immediate_answer.is_some() {
        abort.store(true, Ordering::Relaxed);
    }
    tasks.reverse();
    eprintln!("tasks={} threads={} split_depth={}", tasks.len(), thread_count, split_depth);
    let tasks = Arc::new(Mutex::new(tasks));
    let answer = Arc::new(Mutex::new(immediate_answer));
    let mut handles = Vec::new();
    for _ in 0..thread_count {
        let adjacency = adjacency.clone();
        let tasks = tasks.clone();
        let answer = answer.clone();
        let abort = abort.clone();
        handles.push(thread::spawn(move || {
            let mut solver = Solver {
                adjacency,
                target,
                nodes: 0,
                started,
                last_report: started,
                abort: abort.clone(),
            };
            loop {
                if abort.load(Ordering::Relaxed) {
                    break;
                }
                let task = tasks.lock().unwrap().pop();
                let Some((mut clique, next)) = task else { break };
                let found = clique.len() >= target || solver.search(&mut clique, next);
                if found {
                    let mut stored = answer.lock().unwrap();
                    if stored.is_none() {
                        *stored = Some(clique);
                    }
                    abort.store(true, Ordering::Relaxed);
                    break;
                }
            }
            solver.nodes
        }));
    }
    let nodes: u64 = handles.into_iter().map(|handle| handle.join().unwrap()).sum();
    let clique = answer.lock().unwrap().clone().unwrap_or_default();
    let found = target == 0 || !clique.is_empty();
    let old_vertices: Vec<usize> = clique.iter().map(|new| new_to_old[*new] + 1).collect();
    println!(
        "found={} target={} vertices={} edges={} nodes={} seconds={:.6}",
        found,
        target,
        vertex_count,
        edges.len(),
        nodes,
        started.elapsed().as_secs_f64(),
    );
    if found {
        println!("clique={:?}", old_vertices);
    }
}
