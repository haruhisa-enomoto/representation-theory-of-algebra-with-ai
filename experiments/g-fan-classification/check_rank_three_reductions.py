"""Certify every ray reduction against all unmarked published rank-three fans."""

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))

import sympy
from lib.g_fan_geometry import transform
from lib.g_fan_reduction import ray_reduction, rebase, source_basis_images


def decode(row):
    return tuple(map(tuple,row["rays"])),tuple(map(tuple,row["maximal_cones"]))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("generate","verify"))
    parser.add_argument("certificate",type=Path)
    parser.add_argument("--completions",nargs="+",type=Path)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    source_path=Path("data/g-fan-classification/rank-four-products.json")
    sources=json.loads(source_path.read_text())["rank_three_fans"]
    images=source_basis_images(sources)
    source_fans={r["source_table_number"]:decode(r) for r in sources}
    if args.mode=="generate":
        if not args.completions:
            parser.error("Generation requires --completions")
        rows=[]
        for path in args.completions:
            data=json.loads(path.read_text())
            assert data["status"]=="complete"
            for case in data["cases"]:
                for index,completion in enumerate(case["completions"]):
                    fan=decode(completion)
                    reductions=[]
                    for ray in range(len(fan[0])):
                        reduced,basis=ray_reduction(fan,ray)
                        witness=images.get(reduced)
                        record={"ray":ray,"basis":basis,"source_match":witness}
                        if witness is None:
                            record.update(rays=reduced[0],maximal_cones=reduced[1])
                        reductions.append(record)
                    rows.append({"input":str(path),"atlas":case["atlas"],"completion":index,
                                 "excluded":any(r["source_match"] is None for r in reductions),"reductions":reductions})
        result={"date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
                "python":platform.python_version(),"sympy":sympy.__version__,"status":"verified-computationally",
                "scope":"All ray reductions of all emitted fans in the supplied closed strata, compared under GL(3,Z) with every published rank-three fan",
                "inputs":{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [source_path,*args.completions]},
                "source_basis_images":len(images),"fans_checked":len(rows),
                "reductions_checked":sum(len(r["reductions"]) for r in rows),
                "excluded_fans":sum(r["excluded"] for r in rows),"rows":rows}
        args.certificate.write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps({k:v for k,v in result.items() if k not in ("rows","inputs")},indent=2))
    else:
        result=json.loads(args.certificate.read_text())
        for p,digest in result["inputs"].items():
            assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==digest
        inputs={p:json.loads(Path(p).read_text()) for p in result["inputs"] if p!=str(source_path)}
        expected={(p,c["atlas"],i) for p,d in inputs.items() for c in d["cases"] for i in range(len(c["completions"]))}
        assert len(result["rows"])==len(expected)==result["fans_checked"]
        assert {(r["input"],r["atlas"],r["completion"]) for r in result["rows"]}==expected
        failures=[]
        count=0
        for row in result["rows"]:
            case=next(c for c in inputs[row["input"]]["cases"] if c["atlas"]==row["atlas"])
            fan=decode(case["completions"][row["completion"]])
            assert [r["ray"] for r in row["reductions"]]==list(range(len(fan[0])))
            bad=[]
            for r in row["reductions"]:
                reduced,_=ray_reduction(fan,r["ray"],r["basis"])
                witness=r["source_match"]
                if witness is None:
                    assert reduced==decode(r) and reduced not in images
                    bad.append(r["ray"])
                else:
                    source=source_fans[witness["source_table_number"]]
                    assert tuple(witness["basis"]) in source[1]
                    assert reduced==transform(rebase(source,witness["basis"]),witness["permutation"])
                count+=1
            assert row["excluded"]==bool(bad)
            if bad:
                failures.append({"atlas":row["atlas"],"completion":row["completion"],"failed_rays":bad})
        assert count==result["reductions_checked"] and len(failures)==result["excluded_fans"]
        verification={"date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
                      "python":platform.python_version(),"sympy":sympy.__version__,"status":"verified-computationally",
                      "certificate":str(args.certificate),"fans_checked":len(expected),"reductions_checked":count,
                      "excluded_fans":len(failures),"failures":failures}
        out=args.out or args.certificate.with_name(args.certificate.stem+"-verification.json")
        out.write_text(json.dumps(verification,indent=2)+"\n")
        print(json.dumps(verification,indent=2))


if __name__=="__main__":
    main()
