import json, re
from pathlib import Path
def parse_md(t, s="ERR_06"):
    r={"code":s,"title":s,"level":0,"content":[],"children":[]}; st=[r]
    for raw in t.splitlines():
        m=re.match(r"(#{1,6})\s+(.+?)\s*$", raw.rstrip())
        if m:
            l,ti=len(m.group(1)),m.group(2); n={"code":ti.split(":",1)[0].strip(),"title":ti,"level":l,"content":[],"children":[]}
            while len(st)>1 and st[-1]["level"]>=l: st.pop()
            st[-1]["children"].append(n); st.append(n)
        elif raw.strip(): st[-1]["content"].append(raw.strip())
    return r
def warns(d):
    o=list(d["content"]) if "경고" in d["title"] else []
    for c in d["children"]: o.extend(warns(c))
    return o
if __name__=="__main__":
    b=Path(__file__).resolve().parent.parent; d=parse_md((b/"tests/fixtures/ERR_06.md").read_text(encoding="utf-8"))
    qa=json.loads((b/"tests/fixtures/qa_pairs.json").read_text(encoding="utf-8")); w="\n".join(warns(d))
    for k in ("P0101","C0031"): print(k, d["code"]==qa[k]["source_section"] and all(x in w for x in qa[k]["safety_keywords"]))
