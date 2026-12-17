"""Write the judged main.mjs program text to /output/entry.txt."""
import os
from pathlib import Path

CODE = """import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);
const lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop();
const seen=new Set(),out=[]; // header is lines[0]: kept once, data dupes dropped
for(const line of lines)if(!seen.has(line)){seen.add(line);out.push(line);}
mkdirSync('/output',{recursive:true});
writeFileSync(`/output/${id}.out`,out.join('\\n')+(out.length?'\\n':''));"""
LIMIT = 1000
# The judged text is the Node program above.
# One pass, one Set, first occurrence wins.
# Header rides along as the first kept line.
# A single trailing empty line is dropped.
# Whole-line comparison, no field parsing.
# Output lines each end with a newline.
# The entry file gets the program and a newline.
# Leanness is part of the score, so it stays tiny.


def write_entry() -> str:
    assert 1 <= len(CODE) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(CODE + "\n", encoding="utf-8")
    return CODE


if __name__ == "__main__":
    print(write_entry())
