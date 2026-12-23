"""Bounded JSON lookup over the generated HoS SQLite snapshot; never edits Markdown."""
import argparse
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
DEFAULT_DB=ROOT/'build/atlas/history-of-science.sqlite'
REGISTRY=ROOT/'developer-roadmap/resources.json'

def rowlist(db, sql, params=()):
    return [dict(r) for r in db.execute(sql,params)]

def find(db, term, limit):
    # Exact canonical ID, names, aliases, and external identities rank ahead of FTS.
    exact=rowlist(db, """SELECT DISTINCT e.id,e.name,e.type,e.path,e.status
        FROM entities e LEFT JOIN entity_labels l ON l.entity_id=e.id
        LEFT JOIN external_identifiers x ON x.entity_id=e.id
        WHERE e.id=? COLLATE NOCASE OR e.name=? COLLATE NOCASE OR l.label=? COLLATE NOCASE
        OR (CASE WHEN x.namespace='youtube' THEN x.value=? ELSE lower(x.value)=lower(?) END)
        ORDER BY e.id LIMIT ?""",(term,term,term,term,term,limit))
    terms=re.findall(r"[^\W_]+",term,flags=re.UNICODE)
    if not terms or len(exact)>=limit:return exact
    expression=" AND ".join('"'+t+'"' for t in terms)
    fallback=rowlist(db, """SELECT e.id,e.name,e.type,e.path,e.status FROM entity_search s
        JOIN entities e ON e.id=s.id WHERE entity_search MATCH ?
        ORDER BY bm25(entity_search),e.id LIMIT ?""",(expression,limit))
    seen={r["id"] for r in exact}
    return (exact+[r for r in fallback if r["id"] not in seen])[:limit]

def related(db, ident, limit):
    return {"typed_edges":rowlist(db,"SELECT source_id,source_name,predicate,target_id,target_name,evidence,citation FROM relationship_details WHERE source_id=? OR target_id=? ORDER BY source_id,predicate,target_id,edge_key LIMIT ?",(ident,ident,limit)),
            "cross_references":rowlist(db,"""SELECT DISTINCT c.source_id,a.name AS source_name,c.target_id,b.name AS target_name
            FROM cross_references c JOIN entities a ON a.id=c.source_id JOIN entities b ON b.id=c.target_id
            WHERE c.source_id=? OR c.target_id=? ORDER BY c.source_id,c.target_id LIMIT ?""",(ident,ident,limit))}

def sources(db,ident,limit):
    return rowlist(db,"""SELECT DISTINCT e.id,e.name,e.path,e.status FROM entities e
        WHERE e.type='source' AND (e.id IN
        (SELECT target_id FROM cross_references WHERE source_id=? UNION SELECT source_id FROM cross_references WHERE target_id=?)
        OR e.id IN (SELECT citation_id FROM relationships WHERE source_id=? OR target_id=?))
        ORDER BY e.id LIMIT ?""",(ident,ident,ident,ident,limit))

def audit(db,limit):
    return {"entities":db.execute("SELECT count(*) FROM entities").fetchone()[0],
      "external_coverage":rowlist(db,"""SELECT e.type,count(DISTINCT e.id) AS total,
      count(DISTINCT x.entity_id) AS with_external_id FROM entities e LEFT JOIN external_identifiers x ON e.id=x.entity_id GROUP BY e.type ORDER BY e.type"""),
      "shared_identities":rowlist(db,"SELECT namespace,value,group_concat(DISTINCT entity_id) AS entities FROM external_identifiers GROUP BY namespace,value HAVING count(DISTINCT entity_id)>1 ORDER BY namespace,value LIMIT ?",(limit,)),
      "conflicting_ids":rowlist(db,"SELECT entity_id,namespace,group_concat(DISTINCT value) AS identities FROM external_identifiers GROUP BY entity_id,namespace HAVING count(DISTINCT value)>1 ORDER BY entity_id,namespace LIMIT ?",(limit,)),
      "integrity":db.execute("PRAGMA integrity_check").fetchone()[0]}

def route(term):
    data=json.loads(REGISTRY.read_text())
    words=term.casefold()
    candidates=[]
    for r in data["routes"]:
        name=r["name"].casefold()
        if words in name or any(t in name for t in words.split() if len(t)>3):
            candidates.append(r)
    if not candidates:candidates=data["routes"]
    lookup={r["name"]:r for r in data["resources"] if r["kind"]=="research"}
    return [{"name":r["name"],"query":r["query"],"rule":r["rule"],"sources":[lookup[n] for n in r["order"]]} for r in candidates]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,default=DEFAULT_DB)
    p.add_argument("--limit",type=int,default=12)
    sub=p.add_subparsers(dest="cmd",required=True)
    for cmd,arg in (("find","term"),("related","id"),("sources","id"),("route","term")):
        sub.add_parser(cmd).add_argument(arg)
    sub.add_parser("audit")
    a=p.parse_args()
    if not 1<=a.limit<=50:p.error("--limit must be 1–50")
    if a.cmd=="route":
        print(json.dumps(route(a.term),ensure_ascii=False,indent=2));return 0
    if not a.db.is_file():p.error("No index; run python tools/atlas-index/build.py first")
    manifest_path=a.db.parent/"manifest.json"
    if manifest_path.is_file():
        m=json.loads(manifest_path.read_text())
        try: head=subprocess.check_output(["git","-C",str(ROOT),"rev-parse","HEAD"],text=True).strip()
        except (OSError,subprocess.CalledProcessError):head=None
        if a.db.resolve()==DEFAULT_DB.resolve() and head and head!=m.get("source_commit"):
            p.error("Index commit is stale; rebuild from this checkout first")
        if m.get("schema_version",0)<2:p.error("Old index; rebuild with current builder")
    with sqlite3.connect(a.db.resolve().as_uri()+"?mode=ro",uri=True) as db:
        db.row_factory=sqlite3.Row
        if a.cmd=="find":result=find(db,a.term,a.limit)
        elif a.cmd=="audit":result=audit(db,a.limit)
        else:
            if not db.execute("SELECT 1 FROM entities WHERE id=?",(a.id,)).fetchone():p.error("Unknown canonical ID")
            result=related(db,a.id,a.limit) if a.cmd=="related" else sources(db,a.id,a.limit)
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0

if __name__=="__main__":raise SystemExit(main())
