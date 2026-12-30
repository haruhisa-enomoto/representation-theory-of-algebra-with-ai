use std::cmp::Reverse;
use std::collections::BTreeMap;
use std::env;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::thread;
use std::time::Instant;

use ar_map_qpa::classify_with_summand_cycles;
use ar_map_quantum_gendo::quantum_complete_intersection;
use qpa_core::api::coefficients::Integer;
use qpa_core::isomorphic_modules;
use qpa_gbnp::{
    all_indec_modules_of_length_at_most, end_of_basic_module_as_quiver_algebra_with_bound,
    indec_projective_modules,
};

fn options() -> Result<PathBuf, String> {
    let mut output = PathBuf::from("quantum-gendo-two-two-three-three-quadruples-gf.tsv");
    let mut arguments = env::args().skip(1);
    while let Some(argument) = arguments.next() {
        match argument.as_str() {
            "--output" => {
                output = PathBuf::from(
                    arguments
                        .next()
                        .ok_or_else(|| "missing value after --output".to_string())?,
                );
            }
            _ => return Err(format!("unknown argument {argument:?}")),
        }
    }
    Ok(output)
}

struct ParameterCases {
    order: usize,
    prime: u32,
    q: i64,
    cases: Vec<(String, String)>,
}

fn classify_parameter(order: usize, prime: u32, q: i64) -> Result<ParameterCases, String> {
    let base = quantum_complete_intersection(prime, q)?;
    let projectives = indec_projective_modules(&base).map_err(|error| error.to_string())?;
    let modules = all_indec_modules_of_length_at_most(&base, &Integer::from(3))
        .map_err(|error| error.to_string())?;
    let mut two_dimensional = Vec::new();
    let mut three_dimensional = Vec::new();
    for module in modules {
        let mut projective = false;
        for candidate in &projectives {
            if isomorphic_modules(candidate, &module).map_err(|error| error.to_string())? {
                projective = true;
                break;
            }
        }
        if projective {
            continue;
        }
        match module.dimension_vector()[0] {
            2 => two_dimensional.push(module),
            3 => three_dimensional.push(module),
            _ => {}
        }
    }
    let expected_two = usize::try_from(prime + 1).unwrap();
    if two_dimensional.len() != expected_two || three_dimensional.len() != 2 {
        return Err(format!(
            "field GF({prime}), q={q}: expected {expected_two} two-dimensional and 2 three-dimensional modules, found {} and {}",
            two_dimensional.len(),
            three_dimensional.len()
        ));
    }

    let mut cases = Vec::new();
    for first in 0..two_dimensional.len() {
        for second in first + 1..two_dimensional.len() {
            let started = Instant::now();
            let mut summands = projectives.clone();
            summands.push(two_dimensional[first].clone());
            summands.push(two_dimensional[second].clone());
            summands.extend(three_dimensional.iter().cloned());
            let mut converted = end_of_basic_module_as_quiver_algebra_with_bound(&summands, 6)
                .map_err(|error| error.to_string())?;
            if converted.relations_may_be_incomplete() {
                converted = end_of_basic_module_as_quiver_algebra_with_bound(&summands, 8)
                    .map_err(|error| error.to_string())?;
            }
            if converted.relations_may_be_incomplete() {
                return Err(format!(
                    "field GF({prime}), q={q}, two-dimensional pair={},{}: relation search incomplete at bound 8",
                    first + 1,
                    second + 1
                ));
            }
            let classification = classify_with_summand_cycles(converted.algebra(), 1, 1, 32)?;
            let status = classification.name().to_string();
            let line = format!(
                "{prime}\t{q}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}",
                first + 1,
                second + 1,
                converted.algebra().quiver().number_of_vertices(),
                converted.search_bound(),
                converted.final_search_length(),
                status,
                classification.detail(),
                started.elapsed().as_millis()
            );
            cases.push((status, line));
        }
    }
    let expected_cases = expected_two * (expected_two - 1) / 2;
    if cases.len() != expected_cases {
        return Err(format!(
            "field GF({prime}), q={q}: expected {expected_cases} quadruples, found {}",
            cases.len()
        ));
    }
    Ok(ParameterCases {
        order,
        prime,
        q,
        cases,
    })
}

fn main() -> Result<(), String> {
    let output_path = options()?;
    if let Some(parent) = output_path.parent()
        && !parent.as_os_str().is_empty()
    {
        std::fs::create_dir_all(parent).map_err(|error| error.to_string())?;
    }
    let mut output = BufWriter::new(
        File::create(&output_path)
            .map_err(|error| format!("could not create {}: {error}", output_path.display()))?,
    );
    writeln!(output, "# field_families=GF(3),GF(5),GF(7),GF(11)")
        .map_err(|error| error.to_string())?;
    writeln!(output, "# parameters=all nonzero q in each prime field")
        .map_err(|error| error.to_string())?;
    writeln!(output, "# engine=Rust QPA stable API").map_err(|error| error.to_string())?;
    writeln!(output, "# module_side=right").map_err(|error| error.to_string())?;
    writeln!(
        output,
        "# base=quantum-complete-intersection relations=x^2,y^2,xy-q*yx summands=two-distinct-two-dimensional-plus-both-three-dimensional-indecs conversion_bound=6 retry_bound=8 resolution_bound=1 periodicity_bound=1 summand_class_bound=32"
    )
    .map_err(|error| error.to_string())?;
    writeln!(
        output,
        "prime\tq\tfirst_two_module\tsecond_two_module\tend_vertices\trelation_search_bound\trelation_final_length\tstatus\tdetail\telapsed_ms"
    )
    .map_err(|error| error.to_string())?;

    let mut jobs = Vec::new();
    let mut order = 0_usize;
    for prime in [3_u32, 5, 7, 11] {
        for q in 1..i64::from(prime) {
            let two_count = usize::try_from(prime + 1).unwrap();
            let case_count = two_count * (two_count - 1) / 2;
            jobs.push((order, prime, q, case_count));
            order += 1;
        }
    }
    jobs.sort_by_key(|job| Reverse(job.3));
    let worker_count = 4_usize;
    let mut buckets: Vec<Vec<(usize, u32, i64, usize)>> =
        (0..worker_count).map(|_| Vec::new()).collect();
    for (index, job) in jobs.into_iter().enumerate() {
        buckets[index % worker_count].push(job);
    }

    let handles: Vec<_> = buckets
        .into_iter()
        .map(|bucket| {
            thread::spawn(move || -> Result<Vec<ParameterCases>, String> {
                let mut results = Vec::new();
                for (order, prime, q, _) in bucket {
                    let parameter = classify_parameter(order, prime, q)?;
                    eprintln!(
                        "finished field=GF({prime}) q={q} cases={}",
                        parameter.cases.len()
                    );
                    results.push(parameter);
                }
                Ok(results)
            })
        })
        .collect();

    let mut parameters = Vec::new();
    for handle in handles {
        parameters.extend(
            handle
                .join()
                .map_err(|_| "repair-boundary worker panicked".to_string())??,
        );
    }
    parameters.sort_by_key(|parameter| parameter.order);

    let mut counts = BTreeMap::<String, usize>::new();
    let mut checked = 0_usize;
    for parameter in parameters {
        for (status, line) in parameter.cases {
            *counts.entry(status).or_default() += 1;
            writeln!(output, "{line}").map_err(|error| error.to_string())?;
            checked += 1;
        }
        eprintln!(
            "checked={checked}/900 field=GF({}) q={} counts={counts:?}",
            parameter.prime, parameter.q
        );
    }
    if checked != 900 {
        return Err(format!("expected 900 cases, checked {checked}"));
    }
    writeln!(output, "# counts={counts:?}").map_err(|error| error.to_string())?;
    output.flush().map_err(|error| error.to_string())?;
    eprintln!("output={} counts={counts:?}", output_path.display());
    Ok(())
}
