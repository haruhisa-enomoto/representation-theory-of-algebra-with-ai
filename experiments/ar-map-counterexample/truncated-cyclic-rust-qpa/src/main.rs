use std::collections::{BTreeMap, HashMap, HashSet};
use std::env;
use std::error::Error;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::time::Instant;

use ar_map_qpa::{Classification, classify};
use qpa_core::api::coefficients::{Q, RationalField, Z2, Zp};
use qpa_core::{
    ArrowSpec, PathAlgebra, PathAlgebraElement, QpaCoefficientField, Quiver, QuiverAlgebra,
    VertexIndex,
};
use qpa_gbnp::quotient_by_relations;
use rayon::prelude::*;

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
enum FieldChoice {
    Gf2,
    Gf3,
    Gf5,
    Rational,
}

impl FieldChoice {
    fn parse(value: &str) -> Result<Self, String> {
        match value {
            "gf2" => Ok(Self::Gf2),
            "gf3" => Ok(Self::Gf3),
            "gf5" => Ok(Self::Gf5),
            "q" => Ok(Self::Rational),
            _ => Err(format!(
                "unknown field {value:?}; expected gf2, gf3, gf5, or q"
            )),
        }
    }

    const fn name(self) -> &'static str {
        match self {
            Self::Gf2 => "GF(2)",
            Self::Gf3 => "GF(3)",
            Self::Gf5 => "GF(5)",
            Self::Rational => "Q",
        }
    }
}

#[derive(Clone, Debug)]
struct QuiverPath {
    source: usize,
    target: usize,
    arrows: Vec<usize>,
    vertices: Vec<usize>,
}

#[derive(Clone, Debug)]
struct Candidate {
    identifier: usize,
    vertex_count: usize,
    arrows: Vec<(usize, usize)>,
    first: Vec<usize>,
    second: Vec<usize>,
    truncation: usize,
}

fn permutations(size: usize) -> Vec<Vec<usize>> {
    fn visit(position: usize, values: &mut [usize], answer: &mut Vec<Vec<usize>>) {
        if position == values.len() {
            answer.push(values.to_vec());
            return;
        }
        for index in position..values.len() {
            values.swap(position, index);
            visit(position + 1, values, answer);
            values.swap(position, index);
        }
    }

    let mut values = (0..size).collect::<Vec<_>>();
    let mut answer = Vec::new();
    visit(0, &mut values, &mut answer);
    answer
}

fn edge_signature(size: usize, arrows: &[(usize, usize)], permutation: &[usize]) -> Vec<usize> {
    let mut answer = arrows
        .iter()
        .map(|&(source, target)| permutation[source] * size + permutation[target])
        .collect::<Vec<_>>();
    answer.sort_unstable();
    answer
}

fn canonical_edge_signature(
    size: usize,
    arrows: &[(usize, usize)],
    all_permutations: &[Vec<usize>],
) -> Vec<usize> {
    all_permutations
        .iter()
        .map(|permutation| edge_signature(size, arrows, permutation))
        .min()
        .expect("there is at least one permutation")
}

fn connected(size: usize, arrows: &[(usize, usize)]) -> bool {
    let mut seen = vec![false; size];
    let mut stack = vec![0];
    seen[0] = true;
    while let Some(vertex) = stack.pop() {
        for &(source, target) in arrows {
            let neighbor = if source == vertex {
                Some(target)
            } else if target == vertex {
                Some(source)
            } else {
                None
            };
            if let Some(neighbor) = neighbor
                && !seen[neighbor]
            {
                seen[neighbor] = true;
                stack.push(neighbor);
            }
        }
    }
    seen.into_iter().all(|value| value)
}

fn has_directed_cycle(size: usize, arrows: &[(usize, usize)]) -> bool {
    fn visit(vertex: usize, adjacency: &[Vec<usize>], state: &mut [u8]) -> bool {
        state[vertex] = 1;
        for &target in &adjacency[vertex] {
            if state[target] == 1 || (state[target] == 0 && visit(target, adjacency, state)) {
                return true;
            }
        }
        state[vertex] = 2;
        false
    }

    let mut adjacency = vec![Vec::new(); size];
    for &(source, target) in arrows {
        adjacency[source].push(target);
    }
    let mut state = vec![0; size];
    (0..size).any(|vertex| state[vertex] == 0 && visit(vertex, &adjacency, &mut state))
}

fn paths_by_length(arrows: &[(usize, usize)], maximum_length: usize) -> Vec<Vec<QuiverPath>> {
    let mut answer = vec![Vec::new(); maximum_length + 1];
    answer[1] = arrows
        .iter()
        .enumerate()
        .map(|(index, &(source, target))| QuiverPath {
            source,
            target,
            arrows: vec![index],
            vertices: vec![source, target],
        })
        .collect();
    for length in 2..=maximum_length {
        let previous = answer[length - 1].clone();
        let mut paths = Vec::new();
        for path in previous {
            for (index, &(source, target)) in arrows.iter().enumerate() {
                if path.target == source {
                    let mut arrow_word = path.arrows.clone();
                    arrow_word.push(index);
                    let mut vertices = path.vertices.clone();
                    vertices.push(target);
                    paths.push(QuiverPath {
                        source: path.source,
                        target,
                        arrows: arrow_word,
                        vertices,
                    });
                }
            }
        }
        answer[length] = paths;
    }
    answer
}

fn relation_signature(
    first: &QuiverPath,
    second: &QuiverPath,
    automorphisms: &[Vec<usize>],
) -> Vec<usize> {
    automorphisms
        .iter()
        .map(|permutation| {
            let mut words = [
                first
                    .vertices
                    .iter()
                    .map(|&vertex| permutation[vertex])
                    .collect::<Vec<_>>(),
                second
                    .vertices
                    .iter()
                    .map(|&vertex| permutation[vertex])
                    .collect::<Vec<_>>(),
            ];
            words.sort();
            let mut signature = Vec::new();
            signature.push(words[0].len());
            signature.extend(&words[0]);
            signature.push(usize::MAX);
            signature.push(words[1].len());
            signature.extend(&words[1]);
            signature
        })
        .min()
        .expect("the identity is an automorphism")
}

fn generate_candidates(
    size: usize,
    truncation: usize,
    minimum_arrows: usize,
    maximum_arrows: usize,
) -> Result<Vec<Candidate>, String> {
    if !(2..=5).contains(&size) {
        return Err("the canonical generator supports two through five vertices".to_owned());
    }
    if truncation < 3 {
        return Err("truncation must be at least three".to_owned());
    }

    let possible_arrows = (0..size)
        .flat_map(|source| {
            (0..size)
                .filter(move |&target| target != source)
                .map(move |target| (source, target))
        })
        .collect::<Vec<_>>();
    let all_permutations = permutations(size);
    let mut quiver_representatives = HashMap::<Vec<usize>, Vec<(usize, usize)>>::new();
    for mask in 1_u64..(1_u64 << possible_arrows.len()) {
        let arrow_count = mask.count_ones() as usize;
        if !(minimum_arrows..=maximum_arrows).contains(&arrow_count) {
            continue;
        }
        let arrows = possible_arrows
            .iter()
            .enumerate()
            .filter_map(|(index, &arrow)| (mask & (1_u64 << index) != 0).then_some(arrow))
            .collect::<Vec<_>>();
        if !connected(size, &arrows) || !has_directed_cycle(size, &arrows) {
            continue;
        }
        let signature = canonical_edge_signature(size, &arrows, &all_permutations);
        quiver_representatives.entry(signature).or_insert(arrows);
    }

    let mut candidates = Vec::new();
    for arrows in quiver_representatives.values() {
        let identity = (0..size).collect::<Vec<_>>();
        let original_signature = edge_signature(size, arrows, &identity);
        let automorphisms = all_permutations
            .iter()
            .filter(|permutation| edge_signature(size, arrows, permutation) == original_signature)
            .cloned()
            .collect::<Vec<_>>();
        let paths = paths_by_length(arrows, truncation - 1)
            .into_iter()
            .skip(2)
            .flatten()
            .collect::<Vec<_>>();
        let mut seen_relations = HashSet::new();
        for first_index in 0..paths.len() {
            for second_index in (first_index + 1)..paths.len() {
                let first = &paths[first_index];
                let second = &paths[second_index];
                if (first.source, first.target) != (second.source, second.target) {
                    continue;
                }
                let signature = relation_signature(first, second, &automorphisms);
                if seen_relations.insert(signature) {
                    candidates.push(Candidate {
                        identifier: 0,
                        vertex_count: size,
                        arrows: arrows.clone(),
                        first: first.arrows.clone(),
                        second: second.arrows.clone(),
                        truncation,
                    });
                }
            }
        }
    }
    candidates.sort_by(|left, right| {
        (&left.arrows, &left.first, &left.second).cmp(&(&right.arrows, &right.first, &right.second))
    });
    for (index, candidate) in candidates.iter_mut().enumerate() {
        candidate.identifier = index + 1;
    }
    Ok(candidates)
}

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index + 1).expect("candidate vertices are one-based and nonzero")
}

fn path_element<F: QpaCoefficientField>(
    parent: &PathAlgebra<F>,
    vertex_count: usize,
    word: &[usize],
) -> Result<PathAlgebraElement<F>, String> {
    let (&first, rest) = word
        .split_first()
        .ok_or_else(|| "relation path must be nonempty".to_owned())?;
    let generators = parent.generators();
    let mut answer = generators[vertex_count + first].clone();
    for &arrow in rest {
        answer = answer
            .multiply(&generators[vertex_count + arrow])
            .map_err(|error| error.to_string())?;
    }
    Ok(answer)
}

fn candidate_algebra<F: QpaCoefficientField>(
    candidate: &Candidate,
    field: F,
) -> Result<QuiverAlgebra<F>, String> {
    let arrow_specs = candidate
        .arrows
        .iter()
        .enumerate()
        .map(|(index, &(source, target))| {
            ArrowSpec::named(vertex(source), vertex(target), format!("a{}", index + 1))
        })
        .collect::<Vec<_>>();
    let quiver = Quiver::from_indexed(candidate.vertex_count, arrow_specs)
        .map_err(|error| error.to_string())?;
    let parent = PathAlgebra::new(field, quiver).map_err(|error| error.to_string())?;
    let first = path_element(&parent, candidate.vertex_count, &candidate.first)?;
    let second = path_element(&parent, candidate.vertex_count, &candidate.second)?;
    let mut relations = vec![first.add(&second).map_err(|error| error.to_string())?];
    let truncation_paths = paths_by_length(&candidate.arrows, candidate.truncation)
        .pop()
        .expect("the requested truncation layer exists");
    for path in truncation_paths {
        relations.push(path_element(&parent, candidate.vertex_count, &path.arrows)?);
    }
    let quotient = quotient_by_relations(parent, &relations).map_err(|error| error.to_string())?;
    Ok(QuiverAlgebra::Quotient(quotient))
}

fn classify_candidate<F: QpaCoefficientField>(
    candidate: &Candidate,
    resolution_bound: usize,
    field: F,
) -> Result<Classification, String> {
    classify(&candidate_algebra(candidate, field)?, resolution_bound)
}

fn classify_in_field(
    candidate: &Candidate,
    resolution_bound: usize,
    field: FieldChoice,
) -> Result<Classification, String> {
    match field {
        FieldChoice::Gf2 => classify_candidate(candidate, resolution_bound, Z2),
        FieldChoice::Gf3 => classify_candidate(candidate, resolution_bound, Zp::new(3)),
        FieldChoice::Gf5 => classify_candidate(candidate, resolution_bound, Zp::new(5)),
        FieldChoice::Rational => {
            classify_candidate::<RationalField>(candidate, resolution_bound, Q)
        }
    }
}

fn calibration_for<F: QpaCoefficientField + Clone>(field: F) -> Result<(), String> {
    let diamond = Candidate {
        identifier: 0,
        vertex_count: 4,
        arrows: vec![(0, 1), (0, 2), (1, 3), (2, 3)],
        first: vec![0, 2],
        second: vec![1, 3],
        truncation: 3,
    };
    let pentagon = Candidate {
        identifier: 0,
        vertex_count: 5,
        arrows: vec![(0, 1), (0, 3), (1, 2), (2, 4), (3, 4)],
        first: vec![0, 2, 3],
        second: vec![1, 4],
        truncation: 4,
    };
    match classify_candidate(&diamond, 10, field.clone())? {
        Classification::AuslanderGorenstein { terminal } if terminal == vec![4, 3, 2, 1] => {}
        other => return Err(format!("diamond calibration failed: {other:?}")),
    }
    match classify_candidate(&pentagon, 12, field)? {
        Classification::Nonbijective { terminal } if terminal == vec![5, 5, 4, 2, 1] => {}
        other => return Err(format!("pentagon calibration failed: {other:?}")),
    }
    Ok(())
}

fn calibration(field: FieldChoice) -> Result<(), String> {
    match field {
        FieldChoice::Gf2 => calibration_for(Z2),
        FieldChoice::Gf3 => calibration_for(Zp::new(3)),
        FieldChoice::Gf5 => calibration_for(Zp::new(5)),
        FieldChoice::Rational => calibration_for::<RationalField>(Q),
    }?;
    println!(
        "CALIBRATION field={} passed diamond=AG pentagon=NONBIJECTIVE",
        field.name()
    );
    Ok(())
}

fn arrows_text(arrows: &[(usize, usize)]) -> String {
    arrows
        .iter()
        .map(|&(source, target)| format!("{source}-{target}"))
        .collect::<Vec<_>>()
        .join(",")
}

fn word_text(word: &[usize]) -> String {
    word.iter()
        .map(usize::to_string)
        .collect::<Vec<_>>()
        .join(",")
}

#[derive(Debug)]
struct Arguments {
    field: FieldChoice,
    vertices: usize,
    truncation: usize,
    minimum_arrows: usize,
    maximum_arrows: usize,
    start: usize,
    stop: Option<usize>,
    threads: usize,
    batch_size: usize,
    resolution_bound: Option<usize>,
    calibration_only: bool,
    record_survivors_only: bool,
    output: Option<PathBuf>,
}

fn arguments() -> Result<Arguments, String> {
    let mut answer = Arguments {
        field: FieldChoice::Gf2,
        vertices: 4,
        truncation: 3,
        minimum_arrows: 0,
        maximum_arrows: usize::MAX,
        start: 1,
        stop: None,
        threads: std::thread::available_parallelism().map_or(1, usize::from),
        batch_size: 500,
        resolution_bound: None,
        calibration_only: false,
        record_survivors_only: false,
        output: None,
    };
    let values = env::args().skip(1).collect::<Vec<_>>();
    let mut position = 0;
    while position < values.len() {
        let flag = &values[position];
        if flag == "--calibration-only" {
            answer.calibration_only = true;
            position += 1;
            continue;
        }
        if flag == "--record-survivors-only" {
            answer.record_survivors_only = true;
            position += 1;
            continue;
        }
        let value = values
            .get(position + 1)
            .ok_or_else(|| format!("missing value after {flag}"))?;
        if flag == "--output" {
            answer.output = Some(PathBuf::from(value));
            position += 2;
            continue;
        }
        if flag == "--field" {
            answer.field = FieldChoice::parse(value)?;
            position += 2;
            continue;
        }
        let parsed = value
            .parse::<usize>()
            .map_err(|_| format!("invalid integer for {flag}: {value}"))?;
        match flag.as_str() {
            "--vertices" => answer.vertices = parsed,
            "--truncation" => answer.truncation = parsed,
            "--min-arrows" => answer.minimum_arrows = parsed,
            "--max-arrows" => answer.maximum_arrows = parsed,
            "--start" => answer.start = parsed,
            "--stop" => answer.stop = Some(parsed),
            "--threads" => answer.threads = parsed,
            "--batch-size" => answer.batch_size = parsed,
            "--resolution-bound" => answer.resolution_bound = Some(parsed),
            _ => return Err(format!("unknown argument: {flag}")),
        }
        position += 2;
    }
    if answer.threads == 0 || answer.batch_size == 0 {
        return Err("threads and batch size must be positive".to_owned());
    }
    if answer.minimum_arrows > answer.maximum_arrows {
        return Err("minimum arrows cannot exceed maximum arrows".to_owned());
    }
    if answer.truncation < 3 {
        return Err("truncation must be at least three".to_owned());
    }
    Ok(answer)
}

fn main() -> Result<(), Box<dyn Error>> {
    let arguments = arguments()?;
    calibration(arguments.field)?;
    if arguments.calibration_only {
        return Ok(());
    }

    let generated_at = Instant::now();
    let candidates = generate_candidates(
        arguments.vertices,
        arguments.truncation,
        arguments.minimum_arrows,
        arguments.maximum_arrows,
    )?;
    let mut arrow_counts = BTreeMap::<usize, usize>::new();
    for candidate in &candidates {
        *arrow_counts.entry(candidate.arrows.len()).or_default() += 1;
    }
    let stop = arguments.stop.unwrap_or(candidates.len());
    if arguments.start == 0 || stop < arguments.start || stop > candidates.len() {
        return Err(format!(
            "range must satisfy 1 <= start <= stop <= {}",
            candidates.len()
        )
        .into());
    }
    let selected = &candidates[arguments.start - 1..stop];
    let resolution_bound = arguments
        .resolution_bound
        .unwrap_or(2 * arguments.vertices * arguments.truncation + 2);
    println!(
        "GENERATED field={} vertices={} truncation={} all={} selected={}-{} seconds={:.3}",
        arguments.field.name(),
        arguments.vertices,
        arguments.truncation,
        candidates.len(),
        arguments.start,
        stop,
        generated_at.elapsed().as_secs_f64()
    );
    println!("ARROW_COUNTS {arrow_counts:?}");

    let pool = rayon::ThreadPoolBuilder::new()
        .num_threads(arguments.threads)
        .build()?;
    let mut output = arguments
        .output
        .as_ref()
        .map(File::create)
        .transpose()?
        .map(BufWriter::new);
    if let Some(writer) = output.as_mut() {
        writeln!(writer, "# ar-map-truncated-cyclic-one-binomial-v1")?;
        writeln!(writer, "# vertices={}", arguments.vertices)?;
        writeln!(writer, "# truncation=J^{}", arguments.truncation)?;
        writeln!(
            writer,
            "# arrow_range={}-{}",
            arguments.minimum_arrows, arguments.maximum_arrows
        )?;
        writeln!(writer, "# range={}-{}", arguments.start, stop)?;
        writeln!(writer, "# field={}", arguments.field.name())?;
        writeln!(writer, "# module_side=right")?;
        writeln!(writer, "# qpa_engine=source-faithful-rust-port")?;
        writeln!(writer, "# qpa_crate_api=0.1.0")?;
        writeln!(writer, "# resolution_bound={resolution_bound}")?;
        writeln!(writer, "# encoding=zero-based vertices and arrow indices")?;
        writeln!(
            writer,
            "# recording={}",
            if arguments.record_survivors_only {
                "non-NOT_ONE_GORENSTEIN rows only"
            } else {
                "all rows"
            }
        )?;
        writeln!(
            writer,
            "id\tarrows\tfirst_path\tsecond_path\tstatus\tdetail"
        )?;
    }

    let started = Instant::now();
    let mut counts = BTreeMap::<&'static str, usize>::new();
    let mut checked = 0;
    for batch in selected.chunks(arguments.batch_size) {
        let results = pool.install(|| {
            batch
                .par_iter()
                .map(|candidate| {
                    (
                        candidate,
                        classify_in_field(candidate, resolution_bound, arguments.field),
                    )
                })
                .collect::<Vec<_>>()
        });
        for (candidate, result) in results {
            let status = result
                .map_err(|error| format!("candidate {} failed: {error}", candidate.identifier))?;
            *counts.entry(status.name()).or_default() += 1;
            if let Some(writer) = output.as_mut()
                && (!arguments.record_survivors_only
                    || !matches!(status, Classification::NotOneGorenstein))
            {
                writeln!(
                    writer,
                    "{}\t{}\t{}\t{}\t{}\t{}",
                    candidate.identifier,
                    arrows_text(&candidate.arrows),
                    word_text(&candidate.first),
                    word_text(&candidate.second),
                    status.name(),
                    status.detail()
                )?;
            }
            if matches!(status, Classification::Counterexample { .. }) {
                println!(
                    "COUNTEREXAMPLE id={} arrows={} relation={}+{} {}",
                    candidate.identifier,
                    arrows_text(&candidate.arrows),
                    word_text(&candidate.first),
                    word_text(&candidate.second),
                    status.detail()
                );
            }
        }
        checked += batch.len();
        println!(
            "BATCH checked={checked}/{} counts={counts:?} seconds={:.3}",
            selected.len(),
            started.elapsed().as_secs_f64()
        );
    }
    println!(
        "SUMMARY field={} vertices={} truncation={} range={}-{} total={} counts={counts:?} seconds={:.3}",
        arguments.field.name(),
        arguments.vertices,
        arguments.truncation,
        arguments.start,
        stop,
        selected.len(),
        started.elapsed().as_secs_f64()
    );
    if let Some(writer) = output.as_mut() {
        writeln!(writer, "# counts={counts:?}")?;
        writer.flush()?;
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::{FieldChoice, calibration, generate_candidates, has_directed_cycle};

    #[test]
    fn quotient_builder_matches_reference_cases() {
        calibration(FieldChoice::Gf2).unwrap();
    }

    #[test]
    fn generator_keeps_only_cyclic_quivers() {
        assert!(generate_candidates(2, 3, 0, usize::MAX).unwrap().is_empty());
        let candidates = generate_candidates(3, 3, 0, usize::MAX).unwrap();
        assert_eq!(candidates.len(), 3);
        assert!(
            candidates
                .iter()
                .all(|candidate| has_directed_cycle(3, &candidate.arrows))
        );
        assert_eq!(generate_candidates(3, 4, 0, usize::MAX).unwrap().len(), 34);
        assert_eq!(generate_candidates(4, 3, 0, usize::MAX).unwrap().len(), 281);
        assert_eq!(
            generate_candidates(4, 4, 0, usize::MAX).unwrap().len(),
            4_130
        );
    }
}
