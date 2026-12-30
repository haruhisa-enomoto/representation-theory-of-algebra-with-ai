use qpa_core::api::coefficients::{Integer, Q, RationalField, Ring, Zp};
use qpa_core::{
    ArrowSpec, PathAlgebra, PathAlgebraModule, Quiver, QuiverAlgebra, VertexIndex,
    cokernel_of_module_homomorphism, include_in_path_algebra, minimal_generating_set_of_module,
    subrepresentation_inclusion,
};
use qpa_gbnp::{indec_projective_modules, quotient_by_relations};

fn vertex(index: usize) -> VertexIndex {
    VertexIndex::new(index + 1).expect("zero-based index becomes positive")
}

/// Construct `GF(p)<x,y>/(x^2,y^2,xy-q*yx)`.
pub fn quantum_complete_intersection(prime: u32, q: i64) -> Result<QuiverAlgebra<Zp>, String> {
    let field = Zp::new(prime);
    let quiver = Quiver::from_indexed(
        1,
        vec![
            ArrowSpec::named(vertex(0), vertex(0), "x"),
            ArrowSpec::named(vertex(0), vertex(0), "y"),
        ],
    )
    .map_err(|error| error.to_string())?;
    let parent = PathAlgebra::new(field.clone(), quiver).map_err(|error| error.to_string())?;
    let generators = parent.generators();
    let x = &generators[1];
    let y = &generators[2];
    let xx = x.multiply(x).map_err(|error| error.to_string())?;
    let yy = y.multiply(y).map_err(|error| error.to_string())?;
    let xy = x.multiply(y).map_err(|error| error.to_string())?;
    let yx = y.multiply(x).map_err(|error| error.to_string())?;
    let minus_q = field.nth(Integer::from(-q));
    let commutator = xy
        .add(&yx.scale_left(&minus_q).map_err(|error| error.to_string())?)
        .map_err(|error| error.to_string())?;
    let quotient =
        quotient_by_relations(parent, &[xx, yy, commutator]).map_err(|error| error.to_string())?;
    Ok(QuiverAlgebra::Quotient(quotient))
}

/// Construct `Q<x,y>/(x^2,y^2,xy-q*yx)` for an integral rational parameter.
pub fn rational_quantum_complete_intersection(
    q: i64,
) -> Result<QuiverAlgebra<RationalField>, String> {
    let field = Q;
    let quiver = Quiver::from_indexed(
        1,
        vec![
            ArrowSpec::named(vertex(0), vertex(0), "x"),
            ArrowSpec::named(vertex(0), vertex(0), "y"),
        ],
    )
    .map_err(|error| error.to_string())?;
    let parent = PathAlgebra::new(field.clone(), quiver).map_err(|error| error.to_string())?;
    let generators = parent.generators();
    let x = &generators[1];
    let y = &generators[2];
    let xx = x.multiply(x).map_err(|error| error.to_string())?;
    let yy = y.multiply(y).map_err(|error| error.to_string())?;
    let xy = x.multiply(y).map_err(|error| error.to_string())?;
    let yx = y.multiply(x).map_err(|error| error.to_string())?;
    let minus_q = field.nth(Integer::from(-q));
    let commutator = xy
        .add(&yx.scale_left(&minus_q).map_err(|error| error.to_string())?)
        .map_err(|error| error.to_string())?;
    let quotient =
        quotient_by_relations(parent, &[xx, yy, commutator]).map_err(|error| error.to_string())?;
    Ok(QuiverAlgebra::Quotient(quotient))
}

/// Construct the eight-dimensional Liu--Schulz algebra
/// `GF(p)<x,y,z>/(x^2,y^2,z^2,yx+rxy,zy+ryz,xz+rzx)`.
pub fn liu_schulz_algebra(prime: u32, r: i64) -> Result<QuiverAlgebra<Zp>, String> {
    let field = Zp::new(prime);
    let quiver = Quiver::from_indexed(
        1,
        vec![
            ArrowSpec::named(vertex(0), vertex(0), "x"),
            ArrowSpec::named(vertex(0), vertex(0), "y"),
            ArrowSpec::named(vertex(0), vertex(0), "z"),
        ],
    )
    .map_err(|error| error.to_string())?;
    let parent = PathAlgebra::new(field.clone(), quiver).map_err(|error| error.to_string())?;
    let generators = parent.generators();
    let x = &generators[1];
    let y = &generators[2];
    let z = &generators[3];
    let r = field.nth(Integer::from(r));
    let square_x = x.multiply(x).map_err(|error| error.to_string())?;
    let square_y = y.multiply(y).map_err(|error| error.to_string())?;
    let square_z = z.multiply(z).map_err(|error| error.to_string())?;
    let yx_plus_rxy = y
        .multiply(x)
        .map_err(|error| error.to_string())?
        .add(
            &x.multiply(y)
                .map_err(|error| error.to_string())?
                .scale_left(&r)
                .map_err(|error| error.to_string())?,
        )
        .map_err(|error| error.to_string())?;
    let zy_plus_ryz = z
        .multiply(y)
        .map_err(|error| error.to_string())?
        .add(
            &y.multiply(z)
                .map_err(|error| error.to_string())?
                .scale_left(&r)
                .map_err(|error| error.to_string())?,
        )
        .map_err(|error| error.to_string())?;
    let xz_plus_rzx = x
        .multiply(z)
        .map_err(|error| error.to_string())?
        .add(
            &z.multiply(x)
                .map_err(|error| error.to_string())?
                .scale_left(&r)
                .map_err(|error| error.to_string())?,
        )
        .map_err(|error| error.to_string())?;
    let quotient = quotient_by_relations(
        parent,
        &[
            square_x,
            square_y,
            square_z,
            yx_plus_rxy,
            zy_plus_ryz,
            xz_plus_rzx,
        ],
    )
    .map_err(|error| error.to_string())?;
    Ok(QuiverAlgebra::Quotient(quotient))
}

/// Construct the right Liu--Schulz module `M_c=A/(x+c*y)A` through QPA's
/// subrepresentation and cokernel operations.
pub fn liu_schulz_module(
    algebra: &QuiverAlgebra<Zp>,
    c: i64,
) -> Result<PathAlgebraModule<Zp>, String> {
    let projective = indec_projective_modules(algebra)
        .map_err(|error| error.to_string())?
        .into_iter()
        .next()
        .ok_or_else(|| "Liu--Schulz algebra has no indecomposable projective".to_string())?;
    let generator = minimal_generating_set_of_module(projective.clone())
        .map_err(|error| error.to_string())?
        .into_iter()
        .next()
        .ok_or_else(|| "regular Liu--Schulz module has no generator".to_string())?;
    let mut arrows = algebra.quiver().arrows();
    let x_path = arrows
        .next()
        .ok_or_else(|| "Liu--Schulz quiver has no x arrow".to_string())?
        .path()
        .clone();
    let y_path = arrows
        .next()
        .ok_or_else(|| "Liu--Schulz quiver has no y arrow".to_string())?
        .path()
        .clone();
    let x = include_in_path_algebra(&x_path, algebra).map_err(|error| error.to_string())?;
    let y = include_in_path_algebra(&y_path, algebra).map_err(|error| error.to_string())?;
    let c = algebra.field().nth(Integer::from(c));
    let relation = x
        .add(&y.scale_left(&c).map_err(|error| error.to_string())?)
        .map_err(|error| error.to_string())?;
    let ideal_generator = generator
        .act(&relation)
        .map_err(|error| error.to_string())?;
    let inclusion = subrepresentation_inclusion(projective, &[ideal_generator])
        .map_err(|error| error.to_string())?;
    cokernel_of_module_homomorphism(&inclusion).map_err(|error| error.to_string())
}
