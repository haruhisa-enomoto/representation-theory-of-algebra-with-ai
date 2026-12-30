use std::collections::BTreeMap;
use std::env;
use std::fs::File;
use std::io::{BufWriter, Write};
use std::path::PathBuf;
use std::time::Instant;

use ar_map_qpa::classify_with_summand_cycles;
use ar_map_quantum_gendo::{liu_schulz_algebra, liu_schulz_module};
use qpa_core::AlgebraDimension;
use qpa_gbnp::{end_of_basic_module_as_quiver_algebra_with_bound, indec_projective_modules};

fn options() -> Result<PathBuf, String> {
    let mut output = PathBuf::from("liu-schulz-singletons-small-primes.tsv");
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

fn multiplicative_order(prime: u32, residue: u32) -> usize {
    let mut power = 1_u32;
    for order in 1..usize::try_from(prime).expect("u32 fits usize") {
        power = (power * residue) % prime;
        if power == 1 {
            return order;
        }
    }
    unreachable!("nonzero prime-field element has finite multiplicative order")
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
    writeln!(output, "# parameters=all nonzero r; c=1").map_err(|error| error.to_string())?;
    writeln!(output, "# engine=Rust QPA stable API").map_err(|error| error.to_string())?;
    writeln!(output, "# module_side=right").map_err(|error| error.to_string())?;
    writeln!(
        output,
        "# base=Liu-Schulz relations=x^2,y^2,z^2,yx+rxy,zy+ryz,xz+rzx module=M_c=A/(x+c*y)A conversion_bound=8 resolution_bound=1 periodicity_bound=1 summand_class_bound=64"
    )
    .map_err(|error| error.to_string())?;
    writeln!(
        output,
        "prime\tr\tr_order\tc\tmodule_dimension\tend_vertices\tend_dimension\trelation_search_bound\trelation_final_length\tstatus\tdetail\telapsed_ms"
    )
    .map_err(|error| error.to_string())?;

    let mut counts = BTreeMap::<String, usize>::new();
    let mut checked = 0_usize;
    for prime in [3_u32, 5, 7, 11] {
        for r in 1..prime {
            let started = Instant::now();
            let base = liu_schulz_algebra(prime, i64::from(r))?;
            let module = liu_schulz_module(&base, 1)?;
            if module.dimension() != 4 {
                return Err(format!(
                    "field GF({prime}), r={r}: expected M_1 to have dimension four, got {}",
                    module.dimension()
                ));
            }
            let mut summands =
                indec_projective_modules(&base).map_err(|error| error.to_string())?;
            summands.push(module.clone());
            let converted = end_of_basic_module_as_quiver_algebra_with_bound(&summands, 8)
                .map_err(|error| error.to_string())?;
            if converted.relations_may_be_incomplete() {
                return Err(format!(
                    "field GF({prime}), r={r}: relation search incomplete"
                ));
            }
            let classification = classify_with_summand_cycles(converted.algebra(), 1, 1, 64)?;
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
            writeln!(
                output,
                "{prime}\t{r}\t{}\t1\t{}\t{}\t{end_dimension}\t{}\t{}\t{}\t{}\t{}",
                multiplicative_order(prime, r),
                module.dimension(),
                converted.algebra().quiver().number_of_vertices(),
                converted.search_bound(),
                converted.final_search_length(),
                classification.name(),
                classification.detail(),
                started.elapsed().as_millis()
            )
            .map_err(|error| error.to_string())?;
            output.flush().map_err(|error| error.to_string())?;
            checked += 1;
            eprintln!(
                "checked={checked}/22 field=GF({prime}) r={r} order={} counts={counts:?}",
                multiplicative_order(prime, r)
            );
        }
    }
    writeln!(output, "# counts={counts:?}").map_err(|error| error.to_string())?;
    output.flush().map_err(|error| error.to_string())?;
    eprintln!("output={} counts={counts:?}", output_path.display());
    Ok(())
}
