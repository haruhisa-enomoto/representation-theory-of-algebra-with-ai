"""Check three rational presentations built from the two swapped Kronecker points."""
import argparse
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
from string import ascii_letters

import qpa


# The endpoints are in arrow order a, b, ..., z, A, B, ... . Each
# comma ends a relation. Concatenation means path multiplication.
EDGES_85 = '0>2 0>3 1>3 1>2 0>0 0>1 1>1 1>0 2>2 2>3 3>3 3>2 4>4 5>6 5>6 6>5 6>5 7>5 4>1 5>0 5>1 5>2 6>0 7>0'
RELATIONS_85 = '''
ai 1/3*bl -2/3*ea, aj 3*bk -2*eb, ee, aj 1/3*bk -2/3*fc, ai 3*bl -2*fd, ef fg, fh,
ck 1/3*dj -2/3*gc, cl 3*di -2*gd, gg, cl 1/3*di -2/3*ha, ck 3*dj -2*hb, gh he, hf,
ii, ij jk, jl, kk, kl li, lj, mm, np, nw, nq -1/2*op, oq, pn, pt, pu, pv,
po -1/2*qn, qo, rn -ro, sc, sd, ms -sg, ow -te, tf ug, ow uh, ta -1/3*ud -4/3*vi,
tb -3*uc 4*vj, qv -162*wa, qt -162*we, qu -162*wf, rv -162*xa, rt -162*xe,
ru -162*xf, nqt, nqu, nqv, pow, rnq, owb -1/2*taj -3/2*tbk, tai 1/3*tbl, taj uck,
tai ucl, tai -1/3*udi, owb -1/2*taj 3/2*udj, qtb -1/3*quc -216*wbk,
qta -3*qud 648*wbl, rtb -1/3*ruc -216*xbk, rta -3*rud 648*xbl, taij,
'''
MARK_85 = [1, 1, 0, 0, 1, 0, 0, 1]
ACTIONS_85 = ['h', 's', 'x']

EDGES_139 = '0>4 0>6 1>5 1>7 2>6 2>4 3>7 3>5 0>1 0>3 1>0 1>2 2>3 2>1 3>2 3>0 4>5 4>7 5>4 5>6 6>7 6>5 7>6 7>4 8>9 9>8 10>11 10>11 11>10 11>10 12>10 8>0 9>1 9>3 9>6 10>1 10>3 10>4 11>0 12>0'
RELATIONS_139 = '''
aq 1/3*bv -2/3*ic, ar 3*bu -2*id, ik, ar 1/3*bu -2/3*jg, aq 3*bv -2*jh, il jo, jp,
cs 1/3*dx -2/3*ka, ct 3*dw -2*kb, ki, ct 1/3*dw -2/3*le, cs 3*dx -2*lf, kj lm, ln,
eu 1/3*fr -2/3*mg, ev 3*fq -2*mh, mo, ev 1/3*fq -2/3*nc, eu 3*fr -2*nd, mp nk, nl,
gw 1/3*ht -2/3*oe, gx 3*hs -2*of, om, gx 1/3*hs -2/3*pa, gw 3*ht -2*pb, on pi, pj,
qs, qt rw, rx, sq, sr tu, tv, uw, ux vs, vt, wu, wv xq, xr, yz, zy, AC, AM,
AD -1/2*BC, BD, CA, CJ, CK, CL, CB -1/2*DA, DB, EA -EB, yI -128*Fb, yG -128*Fi,
yH -128*Fj, zF -Gk, Gl Ho, zF Hp, Gd -1/3*Hg -4/3*Iu, Gc -3*Hh 4*Iv, BM -Jk, Jl Ko,
BM Kp, Jc -1/3*Kh -4/3*Lq, Jd -3*Kg 4*Lr, DL -128*Ma, DJ -128*Mi, DK -128*Mj,
EL -128*Na, EJ -128*Ni, EK -128*Nj, ADJ, ADK, ADL, CBM, EAD,
yGc -1/3*yHh -512/3*Faq, yGd -3*yHg 512*Far, Gct 3*Gdw, zFa -3/2*Gcs -1/2*Gdx,
Gct Hgw, Gcs Hgx, zFa -3/2*Gcs 1/2*Hhs, Gct -3*Hht, BMb -1/2*Jct -3/2*Jdw,
Jcs 1/3*Jdx, Jct Kgw, Jcs Kgx, Jcs -1/3*Khs, BMb -1/2*Jct 3/2*Kht,
DJd -1/3*DKg -512/3*Mbu, DJc -3*DKh 512*Mbv, EJd -1/3*EKg -512/3*Nbu,
EJc -3*EKh 512*Nbv, Gcsr, Jcsr,
'''
MARK_139 = [1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
ACTIONS_139 = ['k', 'F', 'N']

EDGES_165 = '0>2 0>3 1>3 1>2 0>0 0>1 1>1 1>0 2>2 2>3 3>3 3>2 4>4 5>6 5>6 6>5 6>5 7>5 4>1 5>0 5>0 5>1 5>1 5>2 5>2 5>3 6>0 6>0 6>1 6>2 6>3 7>0'
RELATIONS_165 = '''
ai 1/3*bl -2/3*ea, aj 3*bk -2*eb, ee, aj 1/3*bk -2/3*fc, ai 3*bl -2*fd, ef fg, fh,
ck 1/3*dj -2/3*gc, cl 3*di -2*gd, gg, cl 1/3*di -2/3*ha, ck 3*dj -2*hb, gh he, hf,
ii, ij jk, jl, kk, kl li, lj, mm, np, nA, nB, nC, nq 1/2*op, oq, pn, pt, pu, pv,
pw, px, po 1/2*qn, qo, rn -ro, sc, sd, ms -sg, oA -te, tf vg, oA vh, nE -ub -wc,
nD -ua -wd, oC -uf -wg, oB -ue -wh, ta -1/3*vd -4/3*xi, tb -3*vc 4*xj,
nE 1/4*oE -2*ub 1/4*yj 1/4*zk, nD -1/4*oD -2*ua -1/4*yi -1/4*zl, qx -162*Aa,
qt -162*Ae, qv -162*Af, pz -Bb -Cc, py -Ba -Cd, qw -Bf -Cg, qu -Be -Ch,
pz 1/4*qz -2*Bb 1/4*Dj 1/4*Ek, py -1/4*qy -2*Ba -1/4*Di -1/4*El, nqt, nqu, nqv,
nqw, nqx, poA, poB, poC, rnq, rt -162*Fe -162*rue, rv -162*Ff -1458*ruf,
rx -162*Fa -486*rnD 486*rua 324*ryi, oAb -1/2*taj -3/2*tbk, tai 1/3*tbl,
nqz -2*nDj 2*oBb 2*uaj -2*ubk, nqy 2/3*nDi 2/3*oBa -2/3*uai 2/3*ubl, oBf -uef,
taj vck, tai vcl, tai -1/3*vdi, oAb -1/2*taj 3/2*vdj, nDj -1/4*oDj -2*uaj -1/4*yij,
qtb -1/3*qvc -216*Abk, qta -3*qvd 648*Abl, poE -2*pyj 2*qub 2*Baj -2*Bbk,
poD 2/3*pyi 2/3*qua -2/3*Bai 2/3*Bbl, quf -Bef, pyj -1/4*qyj -2*Baj -1/4*Dij,
rtf -162*Fef, rta -1/9*rvd -234*Fai -54*Fbl -162*rnDi,
rtb -1/9*rvc -54*Faj -234*Fbk 162*rnDj, rta -1/27*rvd -240*Fai -72*Fbl -216*ruai,
rtb -1/3*rvc -216*Fbk 648*ruaj, taij, nqyj 2*oBaj -2*uaij, poDj 2*quaj -2*Baij,
rtaj -243*Faij, rtai 81*Fbkl,
'''
MARK_165 = [1, 1, 0, 0, 1, 0, 0, 1]
ACTIONS_165 = ['h', 's', 'F']

MODELS = {
    85: (EDGES_85, RELATIONS_85, MARK_85, ACTIONS_85, 2),
    139: (EDGES_139, RELATIONS_139, MARK_139, ACTIONS_139, 3),
    165: (EDGES_165, RELATIONS_165, MARK_165, ACTIONS_165, 2),
}


def decode_relation(path, text):
    result = path.zero()
    for term in text.split():
        if "*" in term:
            factor, word = term.split("*")
            scalar = Fraction(factor)
        else:
            scalar = -1 if term.startswith("-") else 1
            word = term.lstrip("-")
        value = path.generator(word[0])
        for arrow in word[1:]:
            value *= path.generator(arrow)
        coefficient = path.field.element(scalar.numerator) / path.field.element(scalar.denominator)
        result += value.scale_left(coefficient)
    return result


def verify(size):
    endpoints, relations, dimensions, nonzero, expected_end = MODELS[size]
    field = qpa.Field.rational()
    vertices = [f"v{i}" for i in range(len(dimensions))]
    arrows = []
    for name, specification in zip(ascii_letters, endpoints.split(), strict=False):
        source, target = map(int, specification.split(">"))
        arrows.append((vertices[source], vertices[target], name))
    path = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    ring = path.quotient([decode_relation(path, text) for text in relations.split(",") if text.strip()])
    assert ring.is_admissible and int(ring.dimension()) == size
    mark = ring.module_from_integer_matrices(dimensions, [(name, [[1]]) for name in nonzero])
    witness = mark.nth_syzygy(2)
    projectives = list(ring.indecomposable_projectives())
    samples = {}
    for label, module in [("mark", mark), ("second_syzygy", witness)]:
        syzygy = module
        rows = []
        for degree in range(1, 5):
            row = list(syzygy.ext1_dimensions([module, *projectives]))
            assert row[0] == int(label == "second_syzygy" and degree == 1)
            if label == "second_syzygy" or degree > 2:
                assert not any(row[1:])
            rows.append({"degree": degree, "self_ext": row[0], "regular_projectives": row[1:]})
            syzygy = syzygy.first_syzygy()
        samples[label] = {"dimension_vector": list(module.dimension_vector), "extensions": rows}
    stable_end = witness.hom_dimension_to(witness) - len(witness.hom_factoring_through_projectives_to(witness))
    assert stable_end == expected_end
    return {"algebra_dimension": size, "stable_end_second_syzygy": stable_end, **samples}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = {"field": "Q", "engine": f"qpa-rust {version('qpa-rust')}",
              "convention": "right modules, paths in traversal order",
              "checks": [verify(size) for size in MODELS]}
    if args.output:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    for row in record["checks"]:
        print(row["algebra_dimension"], row["second_syzygy"]["dimension_vector"],
              row["stable_end_second_syzygy"])


if __name__ == "__main__":
    main()
