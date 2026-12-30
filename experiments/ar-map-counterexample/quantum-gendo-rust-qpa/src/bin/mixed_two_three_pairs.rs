use std::collections::BTreeMap;
use std::env;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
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
    let mut output = PathBuf::from("quantum-gendo-mixed-two-three-pairs-gf.tsv");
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
        "# base=quantum-complete-intersection relations=x^2,y^2,xy-q*yx summands=one-two-dimensional-plus-one-three-dimensional-indec conversion_bound=6 resolution_bound=1 periodicity_bound=1 summand_class_bound=32"
    )
    .map_err(|error| error.to_string())?;
    writeln!(
        output,
        "prime\tq\ttwo_module\tthree_module\tend_vertices\trelation_search_bound\trelation_final_length\tstatus\tdetail\telapsed_ms"
    )
    .map_err(|error| error.to_string())?;

    let mut counts = BTreeMap::<String, usize>::new();
    let mut checked = 0_usize;
    for prime in [3_u32, 5, 7, 11] {
        for q in 1..i64::from(prime) {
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
            for (two_index, two_module) in two_dimensional.iter().enumerate() {
                for (three_index, three_module) in three_dimensional.iter().enumerate() {
                    let started = Instant::now();
                    let mut summands = projectives.clone();
                    summands.push(two_module.clone());
                    summands.push(three_module.clone());
                    let converted = end_of_basic_module_as_quiver_algebra_with_bound(&summands, 6)
                        .map_err(|error| error.to_string())?;
                    if converted.relations_may_be_incomplete() {
                        return Err(format!(
                            "field GF({prime}), q={q}, mixed pair={},{}: relation search incomplete",
                            two_index + 1,
                            three_index + 1
                        ));
                    }
                    let classification =
                        classify_with_summand_cycles(converted.algebra(), 1, 1, 32)?;
                    *counts.entry(classification.name().to_string()).or_default() += 1;
                    writeln!(
                        output,
                        "{prime}\t{q}\t{}\t{}\t{}\t{}\t{}\t{}\t{}\t{}",
                        two_index + 1,
                        three_index + 1,
                        converted.algebra().quiver().number_of_vertices(),
                        converted.search_bound(),
                        converted.final_search_length(),
                        classification.name(),
                        classification.detail(),
                        started.elapsed().as_millis()
                    )
                    .map_err(|error| error.to_string())?;
                    checked += 1;
                }
            }
            output.flush().map_err(|error| error.to_string())?;
            eprintln!("checked={checked}/400 field=GF({prime}) q={q} counts={counts:?}");
        }
    }
    if checked != 400 {
        return Err(format!("expected 400 cases, checked {checked}"));
    }
    writeln!(output, "# counts={counts:?}").map_err(|error| error.to_string())?;
    output.flush().map_err(|error| error.to_string())?;
    eprintln!("output={} counts={counts:?}", output_path.display());
    Ok(())
}
