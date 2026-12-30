"""Compile and replay the accompanying modules against the pinned Mathlib."""
from pathlib import Path
import argparse, os, re, hashlib, subprocess, tempfile
if not __debug__:
    raise SystemExit("Enable assertions.")
base = Path(__file__).resolve().parents[1]
cli=argparse.ArgumentParser()
cli.add_argument("--mathlib",type=Path,required=True)
cli.add_argument("--prefix",type=Path,help="Lean 4.34.1 installation")
args=cli.parse_args()
lib=args.mathlib.resolve()
revision="d13f23b723b8a846827a245b89c10fc7d3f11612"
head=(lib/".git"/"HEAD")
if head.is_file() and head.read_text().strip()==revision:
    actual=revision
else:
    actual=subprocess.check_output(["git","rev-parse","HEAD"],text=True,cwd=lib).strip()
assert actual==revision
prefix=args.prefix or Path(subprocess.check_output(["lean","--print-prefix"],text=True,cwd=lib).strip())
prefix=prefix.resolve()
suf=".exe" if os.name=="nt" else ""
lean=prefix/"bin"/("lean"+suf)
checker=prefix/"bin"/("leanchecker"+suf)
tmp=base/"tmp"
tmp.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=tmp) as path:
    path=Path(path)
    src=path/"CubeReview"
    src.mkdir()
    roots=[path,lib/".lake/build/lib/lean",prefix/"lib/lean"]
    roots+=sorted((lib/".lake/packages").glob("*/.lake/build/lib/lean"))
    env=dict(os.environ,LEAN_PATH=os.pathsep.join(map(str,roots)),LEAN_NUM_THREADS="3")
    def run(*cmd):
        p=subprocess.run(cmd,cwd=path,capture_output=True,encoding="utf-8",env=env)
        if p.returncode:
            raise RuntimeError(p.stdout+p.stderr)
        return p.stdout+p.stderr
    version=run(lean,"--version")
    assert "version 4.34.1" in version
    log=version+"Mathlib "+revision+"\n"
    names=['TripleFrequency']
    for name in names:
        code=(base/"lean"/(name+".lean")).read_bytes()
        assert not re.search(rb"\b(sorry|axiom|admit|unsafe|native_decide|sorryAx)\b",code)
        f=src/(name+".lean")
        f.write_bytes(code)
        text=run(lean,"-j3","-DwarningAsError=true","-o",f.with_suffix(".olean"),f.relative_to(path))
        entries=[l for l in text.splitlines() if "depends on axioms:" in l or "does not depend on any axioms" in l]
        assert len(entries)==code.count(b"#print axioms")>0
        assert "sorryAx" not in text
        for line in entries:
            if "depends on axioms:" in line:
                assert set(line.split("[")[1].split("]")[0].split(", ")) <= {"propext","Classical.choice","Quot.sound"}
        log+=hashlib.sha256(code).hexdigest()+"  "+name+".lean\n"+text+"\n"
        print(name,len(entries),flush=True)
    check=run(checker,"--verbose","CubeReview")
    assert sorted(re.findall(r"^replaying (CubeReview\.\w+)$",check,re.M))==sorted("CubeReview."+x for x in names)
    print("Kernel replay passed",len(names),"modules")
    (base/"evidence"/"lean.txt").write_text(log+check+"Exit status 0\n",encoding="utf-8")
