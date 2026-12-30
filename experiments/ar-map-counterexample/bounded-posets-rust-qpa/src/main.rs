use std::collections::{BTreeMap, HashSet};
use std::env;
use std::error::Error;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::time::Instant;

use ar_map_qpa::{Classification as Status, classify as classify_algebra};
use qpa_core::Poset;
use qpa_core::api::coefficients::Z2;
use qpa_gbnp::poset_algebra;
use rayon::prelude::*;

#[derive(Clone, Debug)]
struct Candidate {
    identifier: usize,
    size: usize,
    core_mask: u64,
    relations: Vec<(usize, usize)>,
}

fn classify(candidate: &Candidate) -> Result<Status, String> {
    let rows = candidate
        .relations
        .iter()
        .map(|&(source, target)| vec![source, target])
        .collect::<Vec<_>>();
    let poset =
        Poset::new((1..=candidate.size).collect(), &rows).map_err(|error| error.to_string())?;
    let wrapper = poset_algebra(Z2, &poset).map_err(|error| error.to_string())?;
    classify_algebra(wrapper.algebra(), 2 * candidate.size + 2)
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

fn has_relation(mask: u64, size: usize, source: usize, target: usize) -> bool {
    mask & (1_u64 << (source * size + target)) != 0
}

fn canonical(mask: u64, size: usize, all_permutations: &[Vec<usize>]) -> u64 {
    all_permutations
        .iter()
        .map(|permutation| {
            let mut answer = 0_u64;
            for source in 0..size {
                for target in 0..size {
                    if has_relation(mask, size, source, target) {
                        answer |= 1_u64 << (permutation[source] * size + permutation[target]);
                    }
                }
            }
            answer
        })
        .min()
        .expect("there is at least one permutation")
}

fn extend_by_maximal(old_mask: u64, old_size: usize, downset: usize) -> u64 {
    let size = old_size + 1;
    let mut answer = 0_u64;
    for source in 0..old_size {
        for target in 0..old_size {
            if has_relation(old_mask, old_size, source, target) {
                answer |= 1_u64 << (source * size + target);
            }
        }
        if downset & (1_usize << source) != 0 {
            answer |= 1_u64 << (source * size + old_size);
        }
    }
    answer
}

fn is_downset(mask: u64, size: usize, subset: usize) -> bool {
    for upper in 0..size {
        if subset & (1_usize << upper) == 0 {
            continue;
        }
        for lower in 0..size {
            if has_relation(mask, size, lower, upper) && subset & (1_usize << lower) == 0 {
                return false;
            }
        }
    }
    true
}

fn bounded_candidates(size: usize) -> Vec<Candidate> {
    let core_size = size
        .checked_sub(2)
        .expect("bounded posets need two endpoints");
    let mut posets = HashSet::from([0_u64]);
    for new_size in 2..=core_size {
        let old_size = new_size - 1;
        let all_permutations = permutations(new_size);
        let mut next = HashSet::new();
        for &old_mask in &posets {
            for downset in 0..(1_usize << old_size) {
                if is_downset(old_mask, old_size, downset) {
                    next.insert(canonical(
                        extend_by_maximal(old_mask, old_size, downset),
                        new_size,
                        &all_permutations,
                    ));
                }
            }
        }
        posets = next;
    }

    let mut masks = posets.into_iter().collect::<Vec<_>>();
    masks.sort_unstable();
    masks
        .into_iter()
        .enumerate()
        .map(|(index, mask)| {
            let mut relations = Vec::new();
            for target in 2..=size {
                relations.push((1, target));
            }
            for source in 0..core_size {
                for target in 0..core_size {
                    if has_relation(mask, core_size, source, target) {
                        relations.push((source + 2, target + 2));
                    }
                }
                relations.push((source + 2, size));
            }
            Candidate {
                identifier: index + 1,
                size,
                core_mask: mask,
                relations,
            }
        })
        .collect()
}

fn calibration() -> Result<(), String> {
    let diamond = Candidate {
        identifier: 0,
        size: 4,
        core_mask: 0,
        relations: vec![(1, 2), (1, 3), (2, 4), (3, 4)],
    };
    let pentagon = Candidate {
        identifier: 0,
        size: 5,
        core_mask: 0,
        relations: vec![(1, 2), (2, 3), (3, 5), (1, 4), (4, 5)],
    };
    let diamond_status = classify(&diamond)?;
    let pentagon_status = classify(&pentagon)?;
    match diamond_status {
        Status::AuslanderGorenstein { terminal } if terminal == vec![4, 3, 2, 1] => {}
        other => return Err(format!("diamond calibration failed: {other:?}")),
    }
    match pentagon_status {
        Status::Nonbijective { terminal } if terminal == vec![5, 5, 4, 2, 1] => {}
        other => return Err(format!("pentagon calibration failed: {other:?}")),
    }
    println!("CALIBRATION passed diamond=AG pentagon=NONBIJECTIVE");
    Ok(())
}

#[derive(Debug)]
struct Arguments {
    size: usize,
    start: usize,
    stop: Option<usize>,
    threads: usize,
    batch_size: usize,
    calibration_only: bool,
    output: Option<PathBuf>,
    engine_revision: Option<String>,
}

fn arguments() -> Result<Arguments, String> {
    let mut answer = Arguments {
        size: 8,
        start: 1,
        stop: None,
        threads: std::thread::available_parallelism().map_or(1, usize::from),
        batch_size: 100,
        calibration_only: false,
        output: None,
        engine_revision: None,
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
        let value = values
            .get(position + 1)
            .ok_or_else(|| format!("missing value after {flag}"))?;
        if flag == "--output" {
            answer.output = Some(PathBuf::from(value));
            position += 2;
            continue;
        }
        if flag == "--engine-revision" {
            answer.engine_revision = Some(value.clone());
            position += 2;
            continue;
        }
        let parsed = value
            .parse::<usize>()
            .map_err(|_| format!("invalid integer for {flag}: {value}"))?;
        match flag.as_str() {
            "--size" => answer.size = parsed,
            "--start" => answer.start = parsed,
            "--stop" => answer.stop = Some(parsed),
            "--threads" => answer.threads = parsed,
            "--batch-size" => answer.batch_size = parsed,
            _ => return Err(format!("unknown argument: {flag}")),
        }
        position += 2;
    }
    if answer.threads == 0 || answer.batch_size == 0 {
        return Err("threads and batch size must be positive".to_owned());
    }
    Ok(answer)
}

fn main() -> Result<(), Box<dyn Error>> {
    let arguments = arguments()?;
    calibration()?;
    if arguments.calibration_only {
        return Ok(());
    }

    let generated_at = Instant::now();
    let all_candidates = bounded_candidates(arguments.size);
    let stop = arguments.stop.unwrap_or(all_candidates.len());
    if arguments.start == 0 || stop < arguments.start || stop > all_candidates.len() {
        return Err(format!(
            "range must satisfy 1 <= start <= stop <= {}",
            all_candidates.len()
        )
        .into());
    }
    let candidates = &all_candidates[arguments.start - 1..stop];
    println!(
        "GENERATED size={} bounded={} selected={}-{} seconds={:.3}",
        arguments.size,
        all_candidates.len(),
        arguments.start,
        stop,
        generated_at.elapsed().as_secs_f64()
    );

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
        writeln!(writer, "# ar-map-bounded-posets-v1")?;
        writeln!(writer, "# size={}", arguments.size)?;
        writeln!(writer, "# range={}-{}", arguments.start, stop)?;
        writeln!(writer, "# field=GF(2)")?;
        writeln!(writer, "# module_side=right")?;
        writeln!(writer, "# qpa_engine=source-faithful-rust-port")?;
        writeln!(
            writer,
            "# qpa_rust_revision={}",
            arguments.engine_revision.as_deref().unwrap_or("unrecorded")
        )?;
        writeln!(writer, "id\tcore_mask_hex\tstatus\tdetail")?;
    }
    let started = Instant::now();
    let mut counts = BTreeMap::<&'static str, usize>::new();
    let mut checked = 0;
    for batch in candidates.chunks(arguments.batch_size) {
        let results = pool.install(|| {
            batch
                .par_iter()
                .map(|candidate| (candidate, classify(candidate)))
                .collect::<Vec<_>>()
        });
        for (candidate, result) in results {
            let status = result
                .map_err(|error| format!("candidate {} failed: {error}", candidate.identifier))?;
            *counts.entry(status.name()).or_default() += 1;
            if let Some(writer) = output.as_mut() {
                writeln!(
                    writer,
                    "{}\t{:016x}\t{}\t{}",
                    candidate.identifier,
                    candidate.core_mask,
                    status.name(),
                    status.detail()
                )?;
            }
            if matches!(status, Status::Counterexample { .. }) {
                println!(
                    "COUNTEREXAMPLE id={} relations={:?} {}",
                    candidate.identifier,
                    candidate.relations,
                    status.detail()
                );
            }
        }
        checked += batch.len();
        println!(
            "BATCH checked={checked}/{} counts={counts:?} seconds={:.3}",
            candidates.len(),
            started.elapsed().as_secs_f64()
        );
    }
    println!(
        "SUMMARY size={} range={}-{} total={} counts={counts:?} seconds={:.3}",
        arguments.size,
        arguments.start,
        stop,
        candidates.len(),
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
    use super::{bounded_candidates, calibration};

    #[test]
    fn calibration_matches_reference_qpa_cases() {
        calibration().unwrap();
    }

    #[test]
    fn bounded_generator_matches_unlabeled_core_counts() {
        assert_eq!(bounded_candidates(8).len(), 318);
        assert_eq!(bounded_candidates(9).len(), 2_045);
    }
}
