"""Classify convex rank-four acyclic monomial g-fans over GF(5).

Necessary Schurian and degree restrictions reduce the presentations to 53
orbits. QPA performs all algebra/module computations. The unique affine
radical-square-zero case is excluded by its published Dynkin criterion.
"""

import argparse
from collections import Counter
from datetime import datetime
from importlib.metadata import version
from itertools import combinations, permutations, product
import json
from pathlib import Path
import platform
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))

import qpa
from sympy import Matrix
from lib.finite_type_g_fan_certificate import encode_g_fan, verify_g_fan
from lib.finite_type_g_fan_qpa import finite_type_g_fan
from lib.g_fan_geometry import block_sizes, canonical, check_geometry, coordinate_subfan, transform
from lib.g_fan_source import PAIRS, labelled_data_from_fans, read_numerical_table


def presentations():
    result=set()
    edges=list(combinations(range(4),2))
    for bits in product((0,1),repeat=6):
        arrows=tuple(e for e,b in zip(edges,bits) if b)
        if any(sum(i==v for i,j in arrows)>2 or sum(j==v for i,j in arrows)>2 for v in range(4)):
            continue
        paths=[p for length in (3,4) for p in combinations(range(4),length) if all(e in arrows for e in zip(p,p[1:]))]
        for chosen in product((0,1),repeat=len(paths)):
            relations=tuple(p for p,b in zip(paths,chosen) if b)
            if any(len(r)<len(s) and any(s[i:i+len(r)]==r for i in range(len(s)-len(r)+1)) for r in relations for s in relations):
                continue
            images=[]
            for perm in permutations(range(4)):
                for opposite in (False,True):
                    def change(path):
                        image=tuple(perm[i] for i in path)
                        return image[::-1] if opposite else image
                    images.append((tuple(sorted(map(change,arrows))),tuple(sorted(map(change,relations)))))
            result.add(min(images))
    return sorted(result)


def algebra(arrows,relations):
    named=[(i,j,f"a{i}{j}") for i,j in arrows]
    p=qpa.PathAlgebra(qpa.Field.prime(5),qpa.Quiver([str(i) for i in range(4)],[(str(i),str(j),a) for i,j,a in named]))
    rels=[]
    for path in relations:
        value=p.generator(f"a{path[0]}{path[1]}")
        for i,j in zip(path[1:],path[2:]):
            value=value*p.generator(f"a{i}{j}")
        rels.append(value)
    return p.quotient(rels),named


def affine_square(arrows,relations):
    if relations or len(arrows)!=4:
        return False
    sources={i for i,j in arrows}
    targets={j for i,j in arrows}
    return len(sources)==len(targets)==2 and not sources&targets and set(arrows)==set(product(sources,targets))


def nonconvex_witness(fan):
    rays,cones=fan
    for c in cones:
        normal=tuple(map(int,Matrix([rays[i] for i in c]).inv()*Matrix.ones(4,1)))
        for i,v in enumerate(rays):
            value=sum(a*b for a,b in zip(normal,v))
            if value>1:
                return {"cone":c,"normal":normal,"violating_ray":i,"value":value}
    return None


def is_string_presentation(arrows,relations):
    arrows=list(map(tuple,arrows))
    quadratic=set(tuple(r) for r in relations if len(r)==3)
    allowed={(a,b) for a in arrows for b in arrows if a[1]==b[0] and (a[0],a[1],b[1]) not in quadratic}
    return all(sum(x==a for x,y in allowed)<=1 and sum(y==a for x,y in allowed)<=1 for a in arrows)


def transfer_premises(certificate):
    """Check string cases and the two remaining characteristic-free corner obstructions."""
    root=Path("data/g-fan-classification")
    atlas_data=json.loads((root/"rank-four-corner-atlases.json").read_text())
    products=json.loads((root/"rank-four-products.json").read_text())
    byfan=labelled_data_from_fans(products["rank_three_fans"],read_numerical_table("references/items/arxiv/2508.18678v1/source"))
    bydata={d:f for f,d in byfan.items()}
    fans=[(tuple(map(tuple,r["rays"])),tuple(map(tuple,r["maximal_cones"]))) for r in atlas_data["fans"]]
    fan_index={f:i for i,f in enumerate(fans)}
    no_completions=json.loads((root/"rank-four-corner-completions-6-10.json").read_text())
    assert no_completions["status"]=="complete"
    rows=[]
    for row in certificate["cases"]:
        record={"case":row["index"],"status_over_GF5":row["status"]}
        if row["status"]=="excluded-non-Schurian":
            record["method"]="monomial path-basis dimensions are independent of the field"
        elif row["status"]=="excluded-tau-infinite":
            assert affine_square(list(map(tuple,row["arrows"])),row["relations"])
            record["method"]="arbitrary-field radical-square-zero Dynkin criterion"
        elif is_string_presentation(row["arrows"],row["relations"]):
            record["method"]="field independence of a representation-finite string g-fan"
        else:
            assert row["status"]=="excluded-nonconvex"
            a,_=algebra(row["arrows"],row["relations"])
            arrows=list(map(tuple,row["arrows"]))
            surviving={}
            for length in range(2,5):
                for path in permutations(range(4),length):
                    if not all(e in arrows for e in zip(path,path[1:])):
                        continue
                    value=a.generator(f"a{path[0]}{path[1]}")
                    for i,j in zip(path[1:],path[2:]):
                        value=value*a.generator(f"a{i}{j}")
                    if not value.is_zero:
                        assert (path[0],path[-1]) not in surviving
                        surviving[path[0],path[-1]]=path
            dims=[m.dimension_vector for m in a.indecomposable_projectives()]
            assert all(dims[i][j]==int(i==j or (i,j) in surviving) for i in range(4) for j in range(4))
            corners=[]
            corner_data=[]
            for omitted in range(4):
                keep=[i for i in range(4) if i!=omitted]
                codes=[]
                for ii,jj in PAIRS:
                    path=surviving.get((keep[ii],keep[jj]))
                    codes.append("000" if path is None else "110" if any(k in keep for k in path[1:-1]) else "111")
                corner_data.append(codes)
                corners.append(fan_index[bydata[tuple(codes)]])
            images=[]
            for p in permutations(range(4)):
                for sign in (-1,1):
                    image=[]
                    for j in range(4):
                        old=[i for i in range(4) if i!=p[j]]
                        q=tuple(old.index(p[k]) for k in range(4) if k!=j)
                        image.append(fan_index[transform(fans[corners[p[j]]],q,sign)])
                    images.append((tuple(image),p,sign))
            canonical_atlas,permutation,sign=min(images)
            atlas=next(r for r in atlas_data["orbits"] if tuple(r["corners"])==canonical_atlas)
            completed=next(r for r in no_completions["cases"] if r["atlas"]==atlas["index"])
            assert completed["exhausted"] is True and completed["completion_count"]==0
            record.update(method="characteristic-free corner data with no geometric completion",
                          nonzero_paths=list(surviving.values()),corner_data=corner_data,
                          atlas=atlas["index"],atlas_coordinates=canonical_atlas,
                          permutation=permutation,sign=sign,
                          completion_certificate="data/g-fan-classification/rank-four-corner-completions-6-10.json")
        rows.append(record)
    assert sum(r["method"]=="field independence of a representation-finite string g-fan" for r in rows)==28
    assert {r["atlas"] for r in rows if "atlas" in r}=={11963,12370}
    return rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("generate","verify","field-transfer","verify-transfer"))
    parser.add_argument("certificate",type=Path)
    args=parser.parse_args()
    if args.mode in ("field-transfer","verify-transfer"):
        if args.mode=="field-transfer":
            source_path=args.certificate
            source=json.loads(source_path.read_text())
            rows=transfer_premises(source)
            result={"date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
                    "python":platform.python_version(),"engine":"qpa-rust","engine_version":version("qpa-rust"),
                    "status":"verified-computationally","scope":"Finite premises for the arbitrary-field acyclic monomial classification; the field-transfer implication is proved in the accompanying note",
                    "source_GF5_certificate":str(source_path),"cases":rows,
                    "transfer_methods":dict(Counter(r["method"] for r in rows))}
            out=source_path.with_name(source_path.stem+"-field-transfer.json")
        else:
            result=json.loads(args.certificate.read_text())
            source=json.loads(Path(result["source_GF5_certificate"]).read_text())
            assert json.loads(json.dumps(transfer_premises(source)))==result["cases"]
            result={"date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
                    "python":platform.python_version(),"engine_version":version("qpa-rust"),
                    "status":"verified-computationally","verified_transfer_cases":53,"certificate":str(args.certificate)}
            out=args.certificate.with_name(args.certificate.stem+"-verification.json")
        out.write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps({k:v for k,v in result.items() if k!="cases"},indent=2))
        return
    scope=presentations()
    assert len(scope)==53
    start=time.monotonic()
    if args.mode=="generate":
        rows=[]
        classes={}
        for index,(arrows,relations) in enumerate(scope):
            a,named=algebra(arrows,relations)
            dims=[m.dimension_vector for m in a.indecomposable_projectives()]
            row={"index":index,"arrows":arrows,"relations":relations,"algebra_dimension":int(a.dimension()),"projective_dimension_vectors":dims}
            if any(x>1 for v in dims for x in v):
                row["status"]="excluded-non-Schurian"
            elif affine_square(arrows,relations):
                row.update(status="excluded-tau-infinite",literature="Aoki arXiv:1803.03795v2, arxiv-source.tex:2110-2142; the sign quiver is affine A3")
            else:
                result=finite_type_g_fan(a)
                row.update(encode_g_fan(result,named))
                witness=nonconvex_witness(result.fan)
                if witness:
                    row.update(status="excluded-nonconvex",nonconvex_witness=witness)
                else:
                    row.update(status="convex",mutation_coefficients=check_geometry(result.fan),block_sizes=block_sizes(result.fan))
                    key=canonical(result.fan)
                    if key not in classes:
                        classes[key]=len(classes)+1
                    row["fan_class"]=classes[key]
            rows.append(row)
            print(json.dumps({"case":index,"status":row["status"],"modules":len(row.get("modules",[]))}),flush=True)
        result={"date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
                "python":platform.python_version(),"engine":"qpa-rust","engine_version":version("qpa-rust"),
                "field":"GF(5)","side":"right","path_product":"left to right",
                "relation_encoding":"zero-based vertex sequences; adjacent vertices name the corresponding arrow",
                "scope":"All rank-four acyclic monomial algebras over GF(5), using the proved Schurian and degree reductions; no field-independence assertion",
                "presentation_orbits":len(scope),"status_counts":dict(Counter(r["status"] for r in rows)),
                "convex_fan_classes":len(classes),"convex_block_counts":{str(k):v for k,v in Counter(tuple(r["block_sizes"]) for r in rows if r["status"]=="convex").items()},
                "elapsed_seconds":time.monotonic()-start,"cases":rows}
        assert result["convex_fan_classes"]==21
        args.certificate.write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps({k:v for k,v in result.items() if k!="cases"},indent=2))
    else:
        result=json.loads(args.certificate.read_text())
        assert result["field"]=="GF(5)" and result["side"]=="right"
        assert [(tuple(map(tuple,r["arrows"])),tuple(map(tuple,r["relations"]))) for r in result["cases"]]==scope
        distinct={}
        for index,row in enumerate(result["cases"]):
            assert row["index"]==index
            a,_=algebra(row["arrows"],row["relations"])
            dims=[m.dimension_vector for m in a.indecomposable_projectives()]
            assert int(a.dimension())==row["algebra_dimension"] and dims==row["projective_dimension_vectors"]
            if row["status"]=="excluded-non-Schurian":
                assert any(x>1 for v in dims for x in v)
            elif row["status"]=="excluded-tau-infinite":
                assert affine_square(list(map(tuple,row["arrows"])),row["relations"])
            else:
                assert all(x<=1 for v in dims for x in v)
                fan=verify_g_fan(a,row)
                if row["status"]=="convex":
                    assert check_geometry(fan)==row["mutation_coefficients"]
                    assert list(block_sizes(fan))==row["block_sizes"]
                    distinct.setdefault(canonical(fan),row["fan_class"])
                    assert distinct[canonical(fan)]==row["fan_class"]
                else:
                    assert row["status"]=="excluded-nonconvex"
                    w=row["nonconvex_witness"]
                    assert tuple(w["cone"]) in fan[1]
                    assert all(sum(x*y for x,y in zip(w["normal"],fan[0][i]))==1 for i in w["cone"])
                    assert sum(x*y for x,y in zip(w["normal"],fan[0][w["violating_ray"]]))==w["value"]>1
        assert len(distinct)==21 and set(distinct.values())==set(range(1,22))
        verification={"date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
                      "python":platform.python_version(),"engine":"qpa-rust","engine_version":version("qpa-rust"),
                      "field":"GF(5)","side":"right","status":"verified-computationally",
                      "presentation_orbits":len(scope),"convex_classes":len(distinct),
                      "closed_AR_catalogs":sum("modules" in r for r in result["cases"]),"elapsed_seconds":time.monotonic()-start}
        args.certificate.with_name(args.certificate.stem+"-verification.json").write_text(json.dumps(verification,indent=2)+"\n")
        print(json.dumps(verification,indent=2))


if __name__=="__main__":
    main()
