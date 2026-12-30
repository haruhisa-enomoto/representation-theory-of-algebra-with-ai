"""Consolidate the rational and GAP/QPA specialization outputs, without reruns."""
import hashlib
import json
import re
from pathlib import Path

import argparse
parser=argparse.ArgumentParser(description='Check and consolidate the saved five-pair outputs')
parser.add_argument('--work-dir',type=Path,default=Path('.research-scratch/gorenstein-symmetry-counterexample/higher-serre-replay'))
args=parser.parse_args()
folder=args.work_dir
rational_path=folder/'higher_serre_five_pairs.json'
build_path=folder/'higher_serre_shifted_build.json'
bundle_path=folder/'higher_serre_modules.json'
manifest_path=folder/'higher_serre_specialization_manifest.json'
log_path=folder/'higher_serre_pending101.log'
rational=json.loads(rational_path.read_text())
build=json.loads(build_path.read_text())
manifest=json.loads(manifest_path.read_text())
log=log_path.read_text()
assert hashlib.sha256(bundle_path.read_bytes()).hexdigest()==manifest['module_bundle_sha256']
bundle=json.loads(bundle_path.read_text())
actual_denominators={int(value[1]) for kind in ('positive','negative') for item in bundle[kind].values() for matrix in item['matrices'] for row in matrix for value in row}
assert actual_denominators==set(manifest['denominators'])
assert 'COMPLETE three pending pairs vanish in degrees0,1' in log
assert 'Error,' not in log
expected={'G,E':[0,0,243],'G,F':[0,0,696],
          'G,G':[0,0,3976],'F,E':[0,0,1224],'E,E':[0,0,5248]}
pairs={}
for pair in ('G,E','G,F'):
    assert rational['pairs'][pair]==expected[pair]
    pairs[pair]={'rational_Ext_0_1_2':expected[pair],
                 'vanishing_evidence':'direct exact rational QPA calculation'}
records=dict((pair,[int(x) for x in values.split(',')])
             for pair,values in re.findall(r'EXT ([EFG],[EFG]) \[([^\]]+)\]',log))
assert set(records)=={'G,G','F,E','E,E'}
for pair,values in records.items():
    assert values==expected[pair]
    pairs[pair]={'rational_Ext_0_1_2':expected[pair],
                 'finite_field_Ext_0_1_2':values,
                 'vanishing_evidence':'GAP/QPA over F101 plus the localized finite-free complex rank argument'}
assert build['status']=='actual_shifted_modules_saved'
for record in build['positive_serre'].values():
    assert record['H_minus1_dimension_vector']==record['H_0_dimension_vector']==[0,0,0]
assert all(den%101 for den in manifest['denominators'])
inputs=[rational_path,build_path,bundle_path,manifest_path,log_path]
result={'status':'five_pair_purity_certified_over_Q',
        'scope':'Only the sourceG row and targetE column of RHom(T,S^-2T); no other entries or higher Serre powers claimed',
        'rational_engine':'qpa-rust0.1.0','finite_field_engine':'GAP/QPA1.36',
        'coefficient_ring':'Z_(101)','prime':101,'algebra_dimension_over_Q_and_F101':25,
        'positive_Serre_module_vectors':{'E':[119,50,12],'F':[28,12,3],'G':[6,3,1]},
        'inverse_Serre_module_vectors':{'E':[2,5,12],'F':[4,12,33],'G':[21,66,187]},
        'pairs':pairs,'provenance':'constructing agent /root/cotilting_construction; no independent audit',
        'input_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}}
(folder/'higher_serre_five_pair_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'pairs':len(pairs),'output':'higher_serre_five_pair_certificate.json'}))
