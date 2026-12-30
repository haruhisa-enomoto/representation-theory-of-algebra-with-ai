"""Exhaust geometric completions for a specified finite corner-atlas stratum.

The interior-ray interval selects whole atlases, not a truncation of any
completion search. Every selected atlas is run to UNSAT after all its
completions have been emitted. Algebraic realization is a separate question.
"""

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))

import sympy
import z3
from lib.g_fan_completion import build_completion_problem
from lib.g_fan_geometry import check_geometry, coordinate_subfan


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlases",type=Path,default=Path("data/g-fan-classification/rank-four-corner-atlases.json"))
    parser.add_argument("--universe",type=Path,default=Path("data/g-fan-classification/rank-four-corner-bound.json"))
    parser.add_argument("--arrow-obstructions",type=Path,help="Optional certified algebraic exclusions, applied to whole atlases")
    parser.add_argument("--sign-coherent-wall-normals",action="store_true",help="Require every wall normal to be nonnegative up to sign, as in a g-fan")
    parser.add_argument("--min-interior-rays",type=int,default=0)
    parser.add_argument("--max-interior-rays",type=int,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    if not 0<=args.min_interior_rays<=args.max_interior_rays:
        parser.error("Invalid atlas-selection interval")
    # Digests protect checkpoint reuse against changes to these large ignored inputs.
    input_paths=[args.atlases,args.universe]
    if args.arrow_obstructions:
        input_paths.append(args.arrow_obstructions)
    inputs={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in input_paths}
    source=json.loads(args.atlases.read_text())
    universe=json.loads(args.universe.read_text())["necessary_rays"]
    fans=[(tuple(map(tuple,f["rays"])),tuple(map(tuple,f["maximal_cones"]))) for f in source["fans"]]
    selected=[r for r in source["orbits"] if r["normal_obstruction"] is None and r["block_sizes"]==[4]
              and args.min_interior_rays<=r["full_support_candidates"]<=args.max_interior_rays]
    selection={"connected":True,"min_interior_rays":args.min_interior_rays,"max_interior_rays":args.max_interior_rays}
    if args.sign_coherent_wall_normals:
        selection["sign_coherent_wall_normals"]=True
    unfiltered_count=len(selected)
    if args.arrow_obstructions:
        arrow_data=json.loads(args.arrow_obstructions.read_text())
        rows={r["atlas"]:r for r in arrow_data["rows"]}
        expected={r["index"] for r in source["orbits"] if r["normal_obstruction"] is None}
        if set(rows)!=expected or any(r["corners"]!=source["orbits"][i]["corners"] for i,r in rows.items()):
            raise RuntimeError("Arrow-obstruction data do not cover the same corner atlas")
        selected=[r for r in selected if not rows[r["index"]]["algebraic_obstruction"]]
        selection["arrow_obstructions"]=str(args.arrow_obstructions)
    if args.out.exists():
        result=json.loads(args.out.read_text())
        if result["inputs"]!=inputs or result["selection"]!=selection:
            raise RuntimeError("Checkpoint inputs or exact stratum differ; use a distinct output path")
    else:
        result={"date":datetime.now().astimezone().isoformat(),"command":[sys.executable,*sys.argv],
                "python":platform.python_version(),"sympy":sympy.__version__,"z3":z3.get_version_string(),
                "scope":"All convex, flag, positive-mutation, unimodular sign-coherent fan completions for the selected corner atlases, with any additional conditions stated in selection; no algebraic realization assertion",
                "construction":"Mutation-connected candidate cones; lazy exact rational separation and flag cuts",
                "inputs":inputs,"selection":selection,"selected_atlases":len(selected),
                "excluded_by_arrow_filter":unfiltered_count-len(selected),"cases":[]}
    def checkpoint():
        result["updated"]=datetime.now().astimezone().isoformat()
        args.out.parent.mkdir(parents=True,exist_ok=True)
        temporary=args.out.with_suffix(args.out.suffix+".tmp")
        temporary.write_text(json.dumps(result,indent=2)+"\n")
        temporary.replace(args.out)
    completed={r["atlas"] for r in result["cases"]}
    try:
        for row in selected:
            if row["index"] in completed:
                continue
            result.update(status="running",current_atlas=row["index"])
            checkpoint()
            corners=tuple(fans[i] for i in row["corners"])
            start=time.monotonic()
            problem=build_completion_problem(corners,universe,sign_coherent_normals=args.sign_coherent_wall_normals)
            completions=[]
            for fan in problem.fans():
                check_geometry(fan)
                actual=tuple(coordinate_subfan(fan,[i for i in range(4) if i!=j]) for j in range(4))
                if actual!=corners:
                    raise AssertionError("Emitted completion has different corners")
                completions.append({"rays":fan[0],"maximal_cones":fan[1]})
            if not problem.exhausted:
                raise AssertionError("Completion search did not exhaust")
            result["cases"].append({"atlas":row["index"],"corners":row["corners"],
                "candidate_rays":len(problem.rays),"candidate_cones":len(problem.cones),
                "completion_count":len(completions),"exhausted":True,"flag_cuts":problem.flag_cuts,
                "intersection_cuts":problem.intersection_cuts,
                "elapsed_seconds":time.monotonic()-start,"completions":completions})
            checkpoint()
            print(json.dumps({"completed":len(result["cases"]),"total":len(selected),"atlas":row["index"],
                              "completions":len(completions),"seconds":result["cases"][-1]["elapsed_seconds"]}),flush=True)
    except Exception as error:
        result.update(status="failed",error=f"{type(error).__name__}: {error}")
        checkpoint()
        raise
    result.update(status="complete",current_atlas=None)
    result.pop("error",None)
    result["total_completions"]=sum(r["completion_count"] for r in result["cases"])
    checkpoint()
    print(json.dumps({k:v for k,v in result.items() if k!="cases"},indent=2),flush=True)


if __name__=="__main__":
    main()
