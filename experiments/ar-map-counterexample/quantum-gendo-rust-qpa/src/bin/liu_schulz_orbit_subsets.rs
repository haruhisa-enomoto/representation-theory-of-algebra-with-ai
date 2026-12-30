use std::collections::{BTreeMap, BTreeSet};
use std::env;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::time::Instant;

use ar_map_qpa::classify_with_summand_cycles;
use ar_map_quantum_gendo::{liu_schulz_algebra, liu_schulz_module};
use qpa_core::{AlgebraDimension, isomorphic_modules};
use qpa_gbnp::{end_of_basic_module_as_quiver_algebra_with_bound, indec_projective_modules};

fn options() -> Result<(u32, u32, usize, PathBuf), String> {
    let mut prime = None;
    let mut r = None;
    let mut class_bound = 64_usize;
    let mut output = PathBuf::from("liu-schulz-orbit-subsets.tsv");
    let mut arguments = env::args().skip(1);
    while let Some(argument) = arguments.next() {
        match argument.as_str() {
            "--prime" => {
                prime = Some(
                    arguments
                        .next()
                        .ok_or_else(|| "missing value after --prime".to_string())?
                        .parse()
                        .map_err(|_| "invalid --prime".to_string())?,
                );
            }
            "--r" => {
                r = Some(
                    arguments
                        .next()
                        .ok_or_else(|| "missing value after --r".to_string())?
                        .parse()
                        .map_err(|_| "invalid --r".to_string())?,
                );
            }
            "--class-bound" => {
                class_bound = arguments
                    .next()
                    .ok_or_else(|| "missing value after --class-bound".to_string())?
                    .parse()
                    .map_err(|_| "invalid --class-bound".to_string())?;
            }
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
    Ok((
        prime.ok_or_else(|| "missing --prime".to_string())?,
        r.ok_or_else(|| "missing --r".to_string())?,
        class_bound,
        output,
    ))
}

fn orbit(prime: u32, r: u32) -> Result<Vec<u32>, String> {
    if r == 0 || r >= prime {
        return Err("r must be a nonzero prime-field residue".to_string());
    }
    let mut result = vec![1_u32];
    let mut current = r;
    while current != 1 {
        if result.len() >= usize::try_from(prime).expect("u32 fits usize") {
            return Err("multiplicative orbit failed to close".to_string());
        }
        result.push(current);
        current = (current * r) % prime;
    }
    Ok(result)
}

fn omega2_stable(prime: u32, r: u32, parameters: &[u32]) -> bool {
    let set = parameters.iter().copied().collect::<BTreeSet<_>>();
    let r_squared = (r * r) % prime;
    set.iter()
        .all(|parameter| set.contains(&((parameter * r_squared) % prime)))
}

fn main() -> Result<(), String> {
    let (prime, r, class_bound, output_path) = options()?;
    let parameters = orbit(prime, r)?;
    if parameters.len() >= usize::BITS as usize {
        return Err("orbit is too long for subset masks".to_string());
    }
    if let Some(parent) = output_path.parent()
        && !parent.as_os_str().is_empty()
    {
        std::fs::create_dir_all(parent).map_err(|error| error.to_string())?;
    }
    let base = liu_schulz_algebra(prime, i64::from(r))?;
    let mut orbit_modules = Vec::new();
    for &parameter in &parameters {
        let module = liu_schulz_module(&base, i64::from(parameter))?;
        if module.dimension() != 4 {
            return Err(format!("M_{parameter} does not have dimension four"));
        }
        for earlier in &orbit_modules {
            if isomorphic_modules(earlier, &module).map_err(|error| error.to_string())? {
                return Err(format!("M_{parameter} duplicates an earlier orbit module"));
            }
        }
        orbit_modules.push(module);
    }
    let projectives = indec_projective_modules(&base).map_err(|error| error.to_string())?;
    let mut output = BufWriter::new(
        File::create(&output_path)
            .map_err(|error| format!("could not create {}: {error}", output_path.display()))?,
    );
    writeln!(output, "# field=GF({prime})").map_err(|error| error.to_string())?;
    writeln!(output, "# r={r}").map_err(|error| error.to_string())?;
    writeln!(output, "# orbit={parameters:?}").map_err(|error| error.to_string())?;
    writeln!(output, "# engine=Rust QPA stable API").map_err(|error| error.to_string())?;
    writeln!(output, "# module_side=right").map_err(|error| error.to_string())?;
    writeln!(
        output,
        "# conversion_bound=8 resolution_bound=1 periodicity_bound=1 summand_class_bound={class_bound}"
    )
    .map_err(|error| error.to_string())?;
    writeln!(
        output,
        "mask\tparameters\tomega2_stable\tend_vertices\tend_dimension\trelation_search_bound\trelation_final_length\tstatus\tdetail\telapsed_ms"
    )
    .map_err(|error| error.to_string())?;

    let total = (1_usize << parameters.len()) - 1;
    let mut counts = BTreeMap::<String, usize>::new();
    for mask in 1..=total {
        let started = Instant::now();
        let selected_parameters = parameters
            .iter()
            .enumerate()
            .filter_map(|(index, &parameter)| ((mask >> index) & 1 == 1).then_some(parameter))
            .collect::<Vec<_>>();
        let mut summands = projectives.clone();
        summands.extend(
            orbit_modules
                .iter()
                .enumerate()
                .filter(|(index, _)| (mask >> index) & 1 == 1)
                .map(|(_, module)| module.clone()),
        );
        eprintln!(
            "checked={}/{} field=GF({prime}) r={r} mask={mask} parameters={selected_parameters:?} stage=endomorphism counts={counts:?}",
            mask - 1,
            total
        );
        let converted = end_of_basic_module_as_quiver_algebra_with_bound(&summands, 8)
            .map_err(|error| error.to_string())?;
        if converted.relations_may_be_incomplete() {
            return Err(format!("mask {mask}: relation search incomplete"));
        }
        let classification = classify_with_summand_cycles(converted.algebra(), 1, 1, class_bound)?;
        *counts.entry(classification.name().to_string()).or_default() += 1;
        let end_dimension = converted
            .algebra()
            .as_quotient()
            .ok_or_else(|| "endomorphism conversion did not return a quotient".to_string())?
            .dimension()
            .map_err(|error| error.to_string())?;
        let AlgebraDimension::Finite(end_dimension) = end_dimension else {
            return Err("endomorphism conversion returned infinite dimension".to_string());
        };
        let parameter_text = selected_parameters
            .iter()
            .map(u32::to_string)
            .collect::<Vec<_>>()
            .join(",");
        writeln!(
            output,
            "{mask}\t{parameter_text}\t{}\t{}\t{end_dimension}\t{}\t{}\t{}\t{}\t{}",
            omega2_stable(prime, r, &selected_parameters),
            converted.algebra().quiver().number_of_vertices(),
            converted.search_bound(),
            converted.final_search_length(),
            classification.name(),
            classification.detail(),
            started.elapsed().as_millis()
        )
        .map_err(|error| error.to_string())?;
        output.flush().map_err(|error| error.to_string())?;
    }
    writeln!(output, "# counts={counts:?}").map_err(|error| error.to_string())?;
    output.flush().map_err(|error| error.to_string())?;
    eprintln!("output={} counts={counts:?}", output_path.display());
    Ok(())
}
