#!/usr/bin/env python3
"""Compile the read-only graph harness against one supplied S1 source file."""
import argparse, hashlib, json, pathlib, subprocess, sys
ap=argparse.ArgumentParser()
ap.add_argument('source',type=pathlib.Path)
ap.add_argument('--output-dir',required=True,type=pathlib.Path)
a=ap.parse_args()
source=a.source.resolve()
a.output_dir.mkdir(parents=True,exist_ok=True)
source_hash=hashlib.sha256(source.read_bytes()).hexdigest()
harness=pathlib.Path(__file__).with_name('graph_invariants.cpp').resolve()
binary=(a.output_dir/'graph_invariants').resolve()
command=['g++','-std=c++17','-O2','-Wall','-Wextra','-DMODEL_SOURCE='+json.dumps(str(source)),str(harness),'-o',str(binary)]
compiled=subprocess.run(command,capture_output=True,text=True)
(a.output_dir/'compile.stdout.txt').write_text(compiled.stdout)
(a.output_dir/'compile.stderr.txt').write_text(compiled.stderr)
receipt={'source':str(source),'source_sha256':source_hash,'harness_sha256':hashlib.sha256(harness.read_bytes()).hexdigest(),'compile_command':command,'compile_exit_code':compiled.returncode}
if compiled.returncode==0:
    result=subprocess.run([str(binary)],capture_output=True,text=True)
    (a.output_dir/'results.txt').write_text(result.stdout)
    (a.output_dir/'stderr.txt').write_text(result.stderr)
    receipt.update(exit_code=result.returncode,passed=result.returncode==0,summary=next((x for x in result.stdout.splitlines() if x.startswith('SUMMARY')),None))
    print(result.stdout,end='')
receipt['source_sha256_after']=hashlib.sha256(source.read_bytes()).hexdigest()
receipt['source_unchanged']=receipt['source_sha256_after']==source_hash
(a.output_dir/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
if not receipt['source_unchanged']: raise RuntimeError('Source bytes unexpectedly changed')
sys.exit(receipt.get('exit_code',compiled.returncode))
