import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);
const lines=readFileSync(`/input/${id}.in`,'utf8').split('\n');
if(lines.at(-1)==='')lines.pop();
const seen=new Set(),out=[]; // header is lines[0]: kept once, data dupes dropped
for(const line of lines)if(!seen.has(line)){seen.add(line);out.push(line);}
mkdirSync('/output',{recursive:true});
writeFileSync(`/output/${id}.out`,out.join('\n')+(out.length?'\n':''));
