//! Shared Rust-QPA classifier for the Auslander--Reiten-map campaign.
//!
//! Callers own candidate generation and bound-quiver construction. This crate
//! performs the actual algebra/module computations through the source-faithful
//! QPA crates.

use qpa_core::api::coefficients::Integer;
use qpa_core::{
    PathAlgebraModule, QpaCoefficientField, QuiverAlgebra, decompose_module_with_multiplicities,
    isomorphic_modules, top_of_module,
};
use qpa_gbnp::{
    dual_of_module, first_syzygy, indec_injective_modules, indec_projective_modules,
    inj_dimension_of_module, is_injective_module, is_projective_module, proj_dimension_of_module,
    projective_cover, projective_resolution,
};

/// Certified behavior of a minimal projective resolution.
#[derive(Clone, Debug, Eq, PartialEq)]
pub enum ProjectiveResolutionBehavior {
    /// A projective syzygy occurs in the stated degree.
    Finite { degree: usize },
    /// The nonprojective syzygies enter a cycle.
    EventuallyPeriodic { preperiod: usize, period: usize },
    /// No projective syzygy or cycle was found through the stated degree.
    Unresolved { checked_through: usize },
}

/// Certified behavior obtained from the graph of indecomposable syzygy
/// summands.
#[derive(Clone, Debug, Eq, PartialEq)]
pub enum SummandResolutionBehavior {
    /// Every reachable summand reaches a projective module.
    Finite { degree: usize },
    /// The finite explored summand graph contains a directed cycle.
    InfiniteByCycle { explored_classes: usize },
    /// The graph exceeded the allowed number of isomorphism classes.
    Unresolved { explored_classes: usize },
}

/// Exhaustive outcome of the bounded homological classifier.
#[derive(Clone, Debug, Eq, PartialEq)]
pub enum Classification {
    /// The degree-zero Auslander bound fails.
    NotOneGorenstein,
    /// A projective or injective dimension was not found within the cutoff.
    ResolutionBound {
        /// Either `"projective"` or `"injective"`.
        kind: &'static str,
        /// One-based vertex/module index.
        module: usize,
    },
    /// An indecomposable injective has certified infinite projective dimension.
    InfiniteProjectiveDimension {
        /// One-based indecomposable-injective index.
        injective: usize,
        /// Number of syzygies before the periodic tail.
        preperiod: usize,
        /// Length of the periodic tail.
        period: usize,
    },
    /// An injective has infinite projective dimension because its syzygy
    /// summand graph contains a directed cycle.
    InfiniteProjectiveDimensionBySummandCycle {
        /// One-based indecomposable-injective index.
        injective: usize,
        /// Number of nonprojective isomorphism classes in the certificate.
        explored_classes: usize,
    },
    /// One terminal projective-resolution term is not indecomposable.
    NotWellDefined {
        /// One-based indecomposable-injective index.
        injective: usize,
        /// Projective dimension of that injective.
        degree: usize,
        /// Multiplicities of indecomposable projectives in the terminal term.
        multiplicities: Vec<usize>,
    },
    /// The terminal assignment is well-defined but not a permutation.
    Nonbijective {
        /// One-based terminal-projective vertex for each injective.
        terminal: Vec<usize>,
    },
    /// The terminal map is bijective and every Auslander bound passes.
    AuslanderGorenstein {
        /// One-based terminal-projective vertex for each injective.
        terminal: Vec<usize>,
    },
    /// The terminal map is bijective but an explicit Auslander bound fails.
    Counterexample {
        /// One-based terminal-projective vertex for each injective.
        terminal: Vec<usize>,
        /// One-based injective whose resolution contains the offending term.
        injective: usize,
        /// Degree of the offending projective-resolution term.
        degree: usize,
        /// One-based offending indecomposable-projective index.
        projective: usize,
        /// Injective dimension of the offending projective.
        projective_injective_dimension: usize,
        /// Full projective multiplicity vector in the offending term.
        multiplicities: Vec<usize>,
    },
    /// The terminal map is bijective but one relevant projective has certified
    /// infinite injective dimension.
    CounterexampleInfiniteInjectiveDimension {
        /// One-based terminal-projective vertex for each injective.
        terminal: Vec<usize>,
        /// One-based injective whose terminal term is the offending projective.
        injective: usize,
        /// Degree of that terminal term.
        degree: usize,
        /// One-based offending indecomposable-projective index.
        projective: usize,
        /// Number of cosyzygies before the periodic tail.
        preperiod: usize,
        /// Length of the periodic tail.
        period: usize,
    },
    /// The terminal map is bijective but a relevant projective has infinite
    /// injective dimension by a syzygy-summand cycle after duality.
    CounterexampleInfiniteInjectiveDimensionBySummandCycle {
        /// One-based terminal-projective vertex for each injective.
        terminal: Vec<usize>,
        /// One-based injective whose terminal term is the offending projective.
        injective: usize,
        /// Degree of that terminal term.
        degree: usize,
        /// One-based offending indecomposable-projective index.
        projective: usize,
        /// Number of nonprojective isomorphism classes in the certificate.
        explored_classes: usize,
    },
}

impl Classification {
    /// Stable machine-readable status name.
    #[must_use]
    pub const fn name(&self) -> &'static str {
        match self {
            Self::NotOneGorenstein => "NOT_ONE_GORENSTEIN",
            Self::ResolutionBound { .. } => "RESOLUTION_BOUND",
            Self::InfiniteProjectiveDimension { .. } => "INFINITE_PROJECTIVE_DIMENSION",
            Self::InfiniteProjectiveDimensionBySummandCycle { .. } => {
                "INFINITE_PROJECTIVE_DIMENSION"
            }
            Self::NotWellDefined { .. } => "NOT_WELL_DEFINED",
            Self::Nonbijective { .. } => "NONBIJECTIVE",
            Self::AuslanderGorenstein { .. } => "AUSLANDER_GORENSTEIN",
            Self::Counterexample { .. } => "COUNTEREXAMPLE",
            Self::CounterexampleInfiniteInjectiveDimension { .. } => "COUNTEREXAMPLE",
            Self::CounterexampleInfiniteInjectiveDimensionBySummandCycle { .. } => "COUNTEREXAMPLE",
        }
    }

    /// Stable human- and machine-readable witness detail.
    #[must_use]
    pub fn detail(&self) -> String {
        match self {
            Self::NotOneGorenstein => String::new(),
            Self::ResolutionBound { kind, module } => {
                format!("kind={kind} module={module}")
            }
            Self::InfiniteProjectiveDimension {
                injective,
                preperiod,
                period,
            } => format!(
                "injective={injective} projective_dimension=infinity \
                 syzygy_preperiod={preperiod} syzygy_period={period}"
            ),
            Self::InfiniteProjectiveDimensionBySummandCycle {
                injective,
                explored_classes,
            } => format!(
                "injective={injective} projective_dimension=infinity \
                 syzygy_summand_cycle=true explored_classes={explored_classes}"
            ),
            Self::NotWellDefined {
                injective,
                degree,
                multiplicities,
            } => format!("injective={injective} degree={degree} multiplicities={multiplicities:?}"),
            Self::Nonbijective { terminal } | Self::AuslanderGorenstein { terminal } => {
                format!("terminal={terminal:?}")
            }
            Self::Counterexample {
                terminal,
                injective,
                degree,
                projective,
                projective_injective_dimension,
                multiplicities,
            } => format!(
                "terminal={terminal:?} injective={injective} degree={degree} \
                 projective={projective} projective_idim={projective_injective_dimension} \
                multiplicities={multiplicities:?}"
            ),
            Self::CounterexampleInfiniteInjectiveDimension {
                terminal,
                injective,
                degree,
                projective,
                preperiod,
                period,
            } => format!(
                "terminal={terminal:?} injective={injective} degree={degree} \
                 projective={projective} projective_idim=infinity \
                 cosyzygy_preperiod={preperiod} cosyzygy_period={period}"
            ),
            Self::CounterexampleInfiniteInjectiveDimensionBySummandCycle {
                terminal,
                injective,
                degree,
                projective,
                explored_classes,
            } => format!(
                "terminal={terminal:?} injective={injective} degree={degree} \
                 projective={projective} projective_idim=infinity \
                 cosyzygy_summand_cycle=true explored_classes={explored_classes}"
            ),
        }
    }
}

/// Certify finite or eventually periodic projective-resolution behavior.
///
/// Every syzygy and projectivity test is delegated to Rust QPA. Brent's cycle
/// algorithm keeps only two modules and makes linearly many isomorphism tests.
/// An eventually periodic nonprojective syzygy sequence certifies infinite
/// projective dimension.
///
/// # Errors
///
/// Returns the source-faithful QPA error text if a module operation fails.
pub fn projective_resolution_behavior<F: QpaCoefficientField>(
    module: &PathAlgebraModule<F>,
    max_degree: usize,
) -> Result<ProjectiveResolutionBehavior, String> {
    if is_projective_module(module).map_err(|error| error.to_string())? {
        return Ok(ProjectiveResolutionBehavior::Finite { degree: 0 });
    }
    if max_degree == 0 {
        return Ok(ProjectiveResolutionBehavior::Unresolved { checked_through: 0 });
    }

    let mut power = 1_usize;
    let mut period = 1_usize;
    let mut tortoise = module.clone();
    let mut hare = first_syzygy(module).map_err(|error| error.to_string())?;
    let mut degree = 1_usize;
    if is_projective_module(&hare).map_err(|error| error.to_string())? {
        return Ok(ProjectiveResolutionBehavior::Finite { degree });
    }

    while !isomorphic_modules(&tortoise, &hare).map_err(|error| error.to_string())? {
        if degree >= max_degree {
            return Ok(ProjectiveResolutionBehavior::Unresolved {
                checked_through: degree,
            });
        }
        if power == period {
            tortoise = hare.clone();
            power = power.saturating_mul(2);
            period = 0;
        }
        hare = first_syzygy(&hare).map_err(|error| error.to_string())?;
        degree += 1;
        if is_projective_module(&hare).map_err(|error| error.to_string())? {
            return Ok(ProjectiveResolutionBehavior::Finite { degree });
        }
        period += 1;
    }

    let mut leading = module.clone();
    let mut trailing = module.clone();
    for _ in 0..period {
        trailing = first_syzygy(&trailing).map_err(|error| error.to_string())?;
    }
    let mut preperiod = 0_usize;
    while !isomorphic_modules(&leading, &trailing).map_err(|error| error.to_string())? {
        leading = first_syzygy(&leading).map_err(|error| error.to_string())?;
        trailing = first_syzygy(&trailing).map_err(|error| error.to_string())?;
        preperiod += 1;
    }

    Ok(ProjectiveResolutionBehavior::EventuallyPeriodic { preperiod, period })
}

/// Certify injective-resolution behavior by applying QPA duality and then the
/// projective-resolution classifier over the opposite algebra.
///
/// # Errors
///
/// Returns the source-faithful QPA error text if a module operation fails.
pub fn injective_resolution_behavior<F: QpaCoefficientField>(
    module: &PathAlgebraModule<F>,
    max_degree: usize,
) -> Result<ProjectiveResolutionBehavior, String> {
    let dual = dual_of_module(module).map_err(|error| error.to_string())?;
    projective_resolution_behavior(&dual, max_degree)
}

fn existing_class<F: QpaCoefficientField>(
    classes: &[PathAlgebraModule<F>],
    candidate: &PathAlgebraModule<F>,
) -> Result<Option<usize>, String> {
    for (index, class) in classes.iter().enumerate() {
        if class.dimension_vector() == candidate.dimension_vector()
            && isomorphic_modules(class, candidate).map_err(|error| error.to_string())?
        {
            return Ok(Some(index));
        }
    }
    Ok(None)
}

/// Certify projective dimension from the graph of indecomposable summands of
/// successive syzygies.
///
/// QPA performs every syzygy, decomposition, projectivity, and isomorphism
/// computation. If the explored graph closes and contains a directed cycle,
/// additivity of minimal projective covers proves infinite projective
/// dimension. If it is acyclic, its longest path gives the exact finite
/// projective dimension.
///
/// # Errors
///
/// Returns the source-faithful QPA error text if a module operation fails.
pub fn projective_resolution_via_summands<F: QpaCoefficientField>(
    module: &PathAlgebraModule<F>,
    max_classes: usize,
) -> Result<SummandResolutionBehavior, String> {
    if is_projective_module(module).map_err(|error| error.to_string())? {
        return Ok(SummandResolutionBehavior::Finite { degree: 0 });
    }

    let decomposition = decompose_module_with_multiplicities(module)
        .map_err(|error| error.to_string())?
        .ok_or_else(|| "QPA returned no decomposition for a nonprojective module".to_string())?;
    let mut classes = Vec::<PathAlgebraModule<F>>::new();
    let mut roots = Vec::<usize>::new();
    for summand in decomposition.basic_summands() {
        if !is_projective_module(summand).map_err(|error| error.to_string())? {
            roots.push(classes.len());
            classes.push(summand.clone());
        }
    }
    if classes.is_empty() {
        return Ok(SummandResolutionBehavior::Finite { degree: 0 });
    }
    if classes.len() > max_classes {
        return Ok(SummandResolutionBehavior::Unresolved {
            explored_classes: classes.len(),
        });
    }

    let mut edges = vec![Vec::<usize>::new(); classes.len()];
    let mut cursor = 0_usize;
    while cursor < classes.len() {
        let syzygy = first_syzygy(&classes[cursor]).map_err(|error| error.to_string())?;
        let decomposition =
            decompose_module_with_multiplicities(&syzygy).map_err(|error| error.to_string())?;
        if let Some(decomposition) = decomposition {
            for summand in decomposition.basic_summands() {
                if is_projective_module(summand).map_err(|error| error.to_string())? {
                    continue;
                }
                let target = if let Some(index) = existing_class(&classes, summand)? {
                    index
                } else {
                    if classes.len() >= max_classes {
                        return Ok(SummandResolutionBehavior::Unresolved {
                            explored_classes: classes.len(),
                        });
                    }
                    let index = classes.len();
                    classes.push(summand.clone());
                    edges.push(Vec::new());
                    index
                };
                edges[cursor].push(target);
            }
        }
        cursor += 1;
    }

    let mut indegrees = vec![0_usize; classes.len()];
    for targets in &edges {
        for &target in targets {
            indegrees[target] += 1;
        }
    }
    let mut queue = std::collections::VecDeque::new();
    for (index, &indegree) in indegrees.iter().enumerate() {
        if indegree == 0 {
            queue.push_back(index);
        }
    }
    let mut order = Vec::with_capacity(classes.len());
    while let Some(source) = queue.pop_front() {
        order.push(source);
        for &target in &edges[source] {
            indegrees[target] -= 1;
            if indegrees[target] == 0 {
                queue.push_back(target);
            }
        }
    }
    if order.len() != classes.len() {
        return Ok(SummandResolutionBehavior::InfiniteByCycle {
            explored_classes: classes.len(),
        });
    }

    let mut dimensions = vec![0_usize; classes.len()];
    for &source in order.iter().rev() {
        dimensions[source] = 1 + edges[source]
            .iter()
            .map(|&target| dimensions[target])
            .max()
            .unwrap_or(0);
    }
    Ok(SummandResolutionBehavior::Finite {
        degree: roots
            .iter()
            .map(|&root| dimensions[root])
            .max()
            .unwrap_or(0),
    })
}

/// Apply [`projective_resolution_via_summands`] to the QPA dual module.
///
/// # Errors
///
/// Returns the source-faithful QPA error text if a module operation fails.
pub fn injective_resolution_via_summands<F: QpaCoefficientField>(
    module: &PathAlgebraModule<F>,
    max_classes: usize,
) -> Result<SummandResolutionBehavior, String> {
    let dual = dual_of_module(module).map_err(|error| error.to_string())?;
    projective_resolution_via_summands(&dual, max_classes)
}

/// Classify one finite-dimensional basic quiver algebra using right modules.
///
/// The terminal term of every indecomposable injective's minimal projective
/// resolution is read through its top. Once those terms form a permutation,
/// the classifier checks the Auslander condition by dualizing the minimal
/// projective resolution of the sum of the indecomposable injectives: if
/// `P(j)` occurs in degree `d`, its right injective dimension must be at most
/// `d`. A failure returns a finite witness.
///
/// `resolution_bound` applies to both projective dimensions of injectives and
/// injective dimensions of projectives. A cutoff is reported explicitly and
/// is never interpreted as a mathematical classification.
///
/// # Errors
///
/// Returns the source-faithful QPA error text if an algebra or module operation
/// fails.
pub fn classify<F: QpaCoefficientField>(
    algebra: &QuiverAlgebra<F>,
    resolution_bound: usize,
) -> Result<Classification, String> {
    classify_impl(algebra, resolution_bound, None, None)
}

/// Classify one algebra and use periodic syzygies to resolve infinite
/// dimensions that the ordinary numerical cutoff cannot decide.
///
/// `periodicity_bound` is raised to `resolution_bound` when necessary. A
/// finite dimension or eventually periodic tail found within that search is
/// certified; all remaining cutoffs stay explicit.
///
/// # Errors
///
/// Returns the source-faithful QPA error text if an algebra or module operation
/// fails.
pub fn classify_with_periodicity<F: QpaCoefficientField>(
    algebra: &QuiverAlgebra<F>,
    resolution_bound: usize,
    periodicity_bound: usize,
) -> Result<Classification, String> {
    classify_impl(
        algebra,
        resolution_bound,
        Some(periodicity_bound.max(resolution_bound)),
        None,
    )
}

/// Classify one algebra using both whole-syzygy periodicity and cycles in the
/// graph of indecomposable syzygy summands.
///
/// # Errors
///
/// Returns the source-faithful QPA error text if an algebra or module operation
/// fails.
pub fn classify_with_summand_cycles<F: QpaCoefficientField>(
    algebra: &QuiverAlgebra<F>,
    resolution_bound: usize,
    periodicity_bound: usize,
    summand_class_bound: usize,
) -> Result<Classification, String> {
    classify_impl(
        algebra,
        resolution_bound,
        Some(periodicity_bound.max(resolution_bound)),
        Some(summand_class_bound),
    )
}

fn classify_impl<F: QpaCoefficientField>(
    algebra: &QuiverAlgebra<F>,
    resolution_bound: usize,
    periodicity_bound: Option<usize>,
    summand_class_bound: Option<usize>,
) -> Result<Classification, String> {
    let injectives = indec_injective_modules(algebra).map_err(|error| error.to_string())?;

    for injective in &injectives {
        let cover = projective_cover(injective).map_err(|error| error.to_string())?;
        if !is_injective_module(cover.source()).map_err(|error| error.to_string())? {
            return Ok(Classification::NotOneGorenstein);
        }
    }

    let bound = Integer::from(resolution_bound);
    let mut projective_dimensions = Vec::with_capacity(injectives.len());
    let mut terminal = Vec::with_capacity(injectives.len());
    for (injective_index, injective) in injectives.iter().enumerate() {
        let degree = match proj_dimension_of_module(injective, &bound)
            .map_err(|error| error.to_string())?
        {
            Some(degree) => degree,
            None => match periodicity_bound {
                Some(periodicity_bound) => {
                    match projective_resolution_behavior(injective, periodicity_bound)? {
                        ProjectiveResolutionBehavior::Finite { degree } => degree,
                        ProjectiveResolutionBehavior::EventuallyPeriodic { preperiod, period } => {
                            return Ok(Classification::InfiniteProjectiveDimension {
                                injective: injective_index + 1,
                                preperiod,
                                period,
                            });
                        }
                        ProjectiveResolutionBehavior::Unresolved { .. } => {
                            match summand_class_bound {
                                Some(summand_class_bound) => {
                                    match projective_resolution_via_summands(
                                        injective,
                                        summand_class_bound,
                                    )? {
                                        SummandResolutionBehavior::Finite { degree } => degree,
                                        SummandResolutionBehavior::InfiniteByCycle {
                                            explored_classes,
                                        } => {
                                            return Ok(Classification::
                                                InfiniteProjectiveDimensionBySummandCycle {
                                                    injective: injective_index + 1,
                                                    explored_classes,
                                                });
                                        }
                                        SummandResolutionBehavior::Unresolved { .. } => {
                                            return Ok(Classification::ResolutionBound {
                                                kind: "projective",
                                                module: injective_index + 1,
                                            });
                                        }
                                    }
                                }
                                None => {
                                    return Ok(Classification::ResolutionBound {
                                        kind: "projective",
                                        module: injective_index + 1,
                                    });
                                }
                            }
                        }
                    }
                }
                None => {
                    return Ok(Classification::ResolutionBound {
                        kind: "projective",
                        module: injective_index + 1,
                    });
                }
            },
        };
        let resolution = projective_resolution(injective).map_err(|error| error.to_string())?;
        let term = resolution
            .object(&Integer::from(degree))
            .map_err(|error| error.to_string())?;
        let multiplicities = top_of_module(term)
            .map_err(|error| error.to_string())?
            .dimension_vector()
            .to_vec();
        if multiplicities.iter().sum::<usize>() != 1 {
            return Ok(Classification::NotWellDefined {
                injective: injective_index + 1,
                degree,
                multiplicities,
            });
        }
        projective_dimensions.push(degree);
        terminal.push(
            multiplicities
                .iter()
                .position(|&multiplicity| multiplicity == 1)
                .expect("sum one gives a unique nonzero position")
                + 1,
        );
    }

    let vertex_count = algebra.quiver().number_of_vertices();
    let mut sorted_terminal = terminal.clone();
    sorted_terminal.sort_unstable();
    if sorted_terminal != (1..=vertex_count).collect::<Vec<_>>() {
        return Ok(Classification::Nonbijective { terminal });
    }

    let projectives = indec_projective_modules(algebra).map_err(|error| error.to_string())?;
    let mut injective_dimensions = Vec::with_capacity(projectives.len());
    for (projective_index, projective) in projectives.iter().enumerate() {
        let degree = match inj_dimension_of_module(projective, &bound)
            .map_err(|error| error.to_string())?
        {
            Some(degree) => degree,
            None => match periodicity_bound {
                Some(periodicity_bound) => {
                    match injective_resolution_behavior(projective, periodicity_bound)? {
                        ProjectiveResolutionBehavior::Finite { degree } => degree,
                        ProjectiveResolutionBehavior::EventuallyPeriodic { preperiod, period } => {
                            let injective_index = terminal
                                .iter()
                                .position(|&terminal_projective| {
                                    terminal_projective == projective_index + 1
                                })
                                .expect("a bijective terminal map contains every projective");
                            return Ok(Classification::CounterexampleInfiniteInjectiveDimension {
                                terminal,
                                injective: injective_index + 1,
                                degree: projective_dimensions[injective_index],
                                projective: projective_index + 1,
                                preperiod,
                                period,
                            });
                        }
                        ProjectiveResolutionBehavior::Unresolved { .. } => {
                            match summand_class_bound {
                                Some(summand_class_bound) => {
                                    match injective_resolution_via_summands(
                                        projective,
                                        summand_class_bound,
                                    )? {
                                        SummandResolutionBehavior::Finite { degree } => degree,
                                        SummandResolutionBehavior::InfiniteByCycle {
                                            explored_classes,
                                        } => {
                                            let injective_index = terminal
                                                .iter()
                                                .position(|&terminal_projective| {
                                                    terminal_projective == projective_index + 1
                                                })
                                                .expect(
                                                    "a bijective terminal map contains every projective",
                                                );
                                            return Ok(Classification::
                                                CounterexampleInfiniteInjectiveDimensionBySummandCycle {
                                                    terminal,
                                                    injective: injective_index + 1,
                                                    degree: projective_dimensions[injective_index],
                                                    projective: projective_index + 1,
                                                    explored_classes,
                                                });
                                        }
                                        SummandResolutionBehavior::Unresolved { .. } => {
                                            return Ok(Classification::ResolutionBound {
                                                kind: "injective",
                                                module: projective_index + 1,
                                            });
                                        }
                                    }
                                }
                                None => {
                                    return Ok(Classification::ResolutionBound {
                                        kind: "injective",
                                        module: projective_index + 1,
                                    });
                                }
                            }
                        }
                    }
                }
                None => {
                    return Ok(Classification::ResolutionBound {
                        kind: "injective",
                        module: projective_index + 1,
                    });
                }
            },
        };
        injective_dimensions.push(degree);
    }

    for (injective_index, (injective, &projective_dimension)) in
        injectives.iter().zip(&projective_dimensions).enumerate()
    {
        let resolution = projective_resolution(injective).map_err(|error| error.to_string())?;
        for degree in 0..=projective_dimension {
            let term = resolution
                .object(&Integer::from(degree))
                .map_err(|error| error.to_string())?;
            let multiplicities = top_of_module(term)
                .map_err(|error| error.to_string())?
                .dimension_vector()
                .to_vec();
            for (projective_index, (&multiplicity, &injective_dimension)) in
                multiplicities.iter().zip(&injective_dimensions).enumerate()
            {
                if multiplicity > 0 && injective_dimension > degree {
                    return Ok(Classification::Counterexample {
                        terminal,
                        injective: injective_index + 1,
                        degree,
                        projective: projective_index + 1,
                        projective_injective_dimension: injective_dimension,
                        multiplicities,
                    });
                }
            }
        }
    }

    Ok(Classification::AuslanderGorenstein { terminal })
}

#[cfg(test)]
mod tests {
    use qpa_core::api::coefficients::Z2;
    use qpa_core::{ArrowSpec, PathAlgebra, Poset, Quiver, QuiverAlgebra, VertexIndex};
    use qpa_gbnp::{poset_algebra, quotient_by_relations, simple_modules};

    use super::{
        Classification, ProjectiveResolutionBehavior, SummandResolutionBehavior, classify,
        projective_resolution_behavior, projective_resolution_via_summands,
    };

    fn vertex(index: usize) -> VertexIndex {
        VertexIndex::new(index).unwrap()
    }

    fn classify_poset(size: usize, relations: &[(usize, usize)]) -> Classification {
        let rows = relations
            .iter()
            .map(|&(source, target)| vec![source, target])
            .collect::<Vec<_>>();
        let poset = Poset::new((1..=size).collect(), &rows).unwrap();
        let wrapper = poset_algebra(Z2, &poset).unwrap();
        classify(wrapper.algebra(), 2 * size + 2).unwrap()
    }

    #[test]
    fn diamond_matches_reference_qpa_terminal_permutation() {
        assert_eq!(
            classify_poset(4, &[(1, 2), (1, 3), (2, 4), (3, 4)]),
            Classification::AuslanderGorenstein {
                terminal: vec![4, 3, 2, 1]
            }
        );
    }

    #[test]
    fn pentagon_matches_reference_qpa_nonbijection() {
        assert_eq!(
            classify_poset(5, &[(1, 2), (2, 3), (3, 5), (1, 4), (4, 5)]),
            Classification::Nonbijective {
                terminal: vec![5, 5, 4, 2, 1]
            }
        );
    }

    #[test]
    fn dual_number_simple_has_period_one() {
        let parent = PathAlgebra::new(
            Z2,
            Quiver::from_indexed(1, vec![ArrowSpec::named(vertex(1), vertex(1), "x")]).unwrap(),
        )
        .unwrap();
        let x = parent.generators()[1].clone();
        let algebra =
            QuiverAlgebra::Quotient(quotient_by_relations(parent, &[x.pow(2).unwrap()]).unwrap());
        let simple = simple_modules(&algebra).unwrap().remove(0);

        assert_eq!(
            projective_resolution_behavior(&simple, 4).unwrap(),
            ProjectiveResolutionBehavior::EventuallyPeriodic {
                preperiod: 0,
                period: 1,
            }
        );
        assert_eq!(
            projective_resolution_via_summands(&simple, 4).unwrap(),
            SummandResolutionBehavior::InfiniteByCycle {
                explored_classes: 1,
            }
        );
    }

    #[test]
    fn path_algebra_a2_simples_have_finite_resolutions() {
        let algebra = QuiverAlgebra::Path(
            PathAlgebra::new(
                Z2,
                Quiver::from_indexed(2, vec![ArrowSpec::named(vertex(1), vertex(2), "a")]).unwrap(),
            )
            .unwrap(),
        );
        let mut degrees = simple_modules(&algebra)
            .unwrap()
            .iter()
            .map(
                |simple| match projective_resolution_behavior(simple, 4).unwrap() {
                    ProjectiveResolutionBehavior::Finite { degree } => degree,
                    behavior => panic!("unexpected resolution behavior: {behavior:?}"),
                },
            )
            .collect::<Vec<_>>();
        degrees.sort_unstable();

        assert_eq!(degrees, vec![0, 1]);

        let mut summand_degrees = simple_modules(&algebra)
            .unwrap()
            .iter()
            .map(
                |simple| match projective_resolution_via_summands(simple, 4).unwrap() {
                    SummandResolutionBehavior::Finite { degree } => degree,
                    behavior => panic!("unexpected summand behavior: {behavior:?}"),
                },
            )
            .collect::<Vec<_>>();
        summand_degrees.sort_unstable();
        assert_eq!(summand_degrees, vec![0, 1]);
    }
}
