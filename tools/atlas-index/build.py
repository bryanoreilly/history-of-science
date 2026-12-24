"""Rebuild a read-only Atlas snapshot from the repository's Markdown; never edit source."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit
import yaml

HERE = Path(__file__).resolve().parent
PREFIX = re.compile(r"^(?:\d\d-[^/]+/|README\.md$|CONTRIBUTING\.md$|GLOSSARY\.md$)")
FRONT = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", re.S)
IDENT = re.compile(r"^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d+$")
EDGE = re.compile(r"^\s*([A-Z][A-Z0-9-]*-\d+)\s*\|")
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\s]+)(?:\s+[\"'][^)]*[\"'])?\)")
EXPECTED = {"person":"PER", "discovery":"CON", "experiment":"EXP", "technology":"TEC",
            "mathematics":"MAT", "place":"PLC", "source":"SRC", "element":"ELM", "compound":"CMP", "mixture":"MIX", "connection-tree":"CT"}
STATUSES = {"stub","developing","reviewed","well-sourced"}

def dump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str)

def values(value):
    return value if isinstance(value,list) else [value] if value is not None else []

def year(value):
    s = str(value)
    m = re.fullmatch(r"(\d{1,4})(?:-\d\d-\d\d)?",s)
    return int(m[1]) if m else None

def coords(lat, lon):
    try:
        a,b=float(lat),float(lon)
        if -90 <= a <= 90 and -180 <= b <= 180: return a,b
    except (TypeError,ValueError): pass
    return None

EXTERNAL_PATTERNS = {
    "wikidata": r"Q[1-9][0-9]*", "doi": r"10\.\d{4,9}/\S+",
    "orcid": r"[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]",
    "pubchem_cid": r"[1-9][0-9]*", "cas": r"[0-9]{2,7}-[0-9]{2}-[0-9]",
    "geonames": r"[1-9][0-9]*", "youtube": r"[A-Za-z0-9_-]{11}",
}

def external_ids(meta):
    """Yield explicit identity claims without silently merging or guessing."""
    enrichment=meta.get("enrichment")
    if isinstance(enrichment,dict) and enrichment.get("wikidata_id"):
        yield "wikidata",enrichment["wikidata_id"],"enrichment.wikidata_id"
    external=meta.get("external_ids",{})
    if isinstance(external,dict):
        for key,value in external.items():
            yield key,value,"external_ids"

def normalize_external(namespace,value):
    if not isinstance(value,str) or namespace not in EXTERNAL_PATTERNS:
        return None
    value=value.strip()
    if namespace in ("wikidata","orcid"): value=value.upper()
    if namespace=="doi": value=re.sub(r"^https?://(?:dx\.)?doi\.org/","",value,flags=re.I).lower()
    return value if re.fullmatch(EXTERNAL_PATTERNS[namespace],value) else None

def build(root, destination, revision=None):
    root = root.resolve()
    errors, warnings = [], []
    def issue(bucket, path, message):
        bucket.append({"path":str(path),"message":message})
    paths = sorted(p for p in root.rglob("*.md") if PREFIX.match(p.relative_to(root).as_posix()))
    docs, by_path = {}, {}
    vocabulary = (root/"_schemas/connection-vocabulary.md").read_text(encoding="utf-8-sig")
    terms = sorted(set(re.findall(r"^- (?:`([a-z][a-z-]+)`(?::|$)|([a-z][a-z-]+)\s*$)", vocabulary,re.M)))
    terms = sorted({a or b for a,b in terms})
    for path in paths:
        rel = path.relative_to(root).as_posix()
        src = path.read_text(encoding="utf-8-sig")
        m=FRONT.match(src)
        if not m: continue # indexes and narrative documents without canonical IDs
        try: meta=yaml.safe_load(m[1])
        except yaml.YAMLError as e:
            issue(errors,rel,f"Invalid YAML: {e}");continue
        if not isinstance(meta,dict):
            issue(errors,rel,"Front matter is not a mapping");continue
        ident=meta.get("id"); name=meta.get("name") or meta.get("title"); typ=meta.get("type"); status=meta.get("status")
        if not all(isinstance(v,str) and v.strip() for v in (ident,name,typ,status)):
            issue(errors,rel,"Missing/invalid id, name/title, type or status");continue
        if not IDENT.fullmatch(ident):
            issue(errors,rel,f"Invalid ID {ident}");continue
        if ident in docs:
            issue(errors,rel,f"Duplicate ID {ident} ({docs[ident]['path']})");continue
        if typ in EXPECTED and not re.fullmatch(EXPECTED[typ]+r"-\d{4}",ident):
            issue(errors,rel,f"ID does not match type: {ident} / {typ}")
        if status not in STATUSES: issue(warnings,rel,f"Nonstandard status {status}")
        if typ=="element" and (not isinstance(meta.get("atomic_number"),int) or not 1<=meta["atomic_number"]<=118 or ident!=f"ELM-{meta['atomic_number']:04d}"):
            issue(errors,rel,"Element ID/atomic number mismatch")
        docs[ident]={"id":ident,"name":name,"type":typ,"status":status,"path":rel,"metadata":meta,"front":m[1],"body":src[m.end():],"line_offset":src[:m.end()].count("\n")}
        by_path[rel]=ident
    mixture_graph={}
    for ident,d in docs.items():
        m=d["metadata"]; rel=d["path"]; typ=d["type"]
        if typ not in ("compound","mixture"): continue
        folder="compounds" if typ=="compound" else "mixtures"
        if not rel.startswith(f"12-chemistry-and-elements/{folder}/"):
            issue(errors,rel,"Chemical record in wrong folder")
        if typ=="compound":
            if not all(isinstance(m.get(k),str) and m[k].strip() for k in ("formula","structure")):
                issue(errors,rel,"Compound requires formula and structure")
            els=m.get("element_ids")
            if not isinstance(els,list) or not els or any(not isinstance(x,str) or docs.get(x,{}).get("type")!="element" for x in els):
                issue(errors,rel,"Compound requires valid element IDs")
            elif len(els)!=len(set(els)):
                issue(errors,rel,"Duplicate constituent element")
        else:
            if any(k in m for k in ("formula","smiles","structure")):
                issue(errors,rel,"Mixture must not have a single molecular formula or structure")
            if not isinstance(m.get("composition_kind"),str) or not m["composition_kind"].strip():
                issue(errors,rel,"Mixture requires composition kind")
            parts=m.get("components"); mixture_graph[ident]=[]
            if not isinstance(parts,list):
                issue(errors,rel,"Mixture components must be a list");continue
            seen=set()
            for part in parts:
                if not isinstance(part,dict):
                    issue(errors,rel,"Invalid mixture component");continue
                target=part.get("id")
                if not isinstance(target,str) or target==ident or docs.get(target,{}).get("type") not in ("compound","mixture","element"):
                    issue(errors,rel,"Invalid mixture component ID");continue
                if target in seen: issue(errors,rel,"Duplicate mixture component")
                seen.add(target)
                if docs[target]["type"]=="mixture": mixture_graph[ident].append(target)
                if not isinstance(part.get("role"),str) or not part["role"].strip():
                    issue(errors,rel,"Mixture component requires role")
                numeric=[part[k] for k in ("minimum","maximum","nominal") if k in part]
                if numeric:
                    if part.get("basis") not in ("volume_percent","mass_percent","mole_percent") or any(type(v) not in (int,float) or not 0<=v<=100 for v in numeric):
                        issue(errors,rel,"Invalid mixture composition basis or bounds")
                    elif part.get("minimum",0)>part.get("maximum",100) or not part.get("minimum",0)<=part.get("nominal",part.get("minimum",0))<=part.get("maximum",100):
                        issue(errors,rel,"Inconsistent mixture composition bounds")
    def check_cycle(node,active,done):
        if node in active:
            issue(errors,docs[node]["path"],"Mixture composition cycle");return
        if node in done:return
        for child in mixture_graph.get(node,[]):check_cycle(child,active|{node},done)
        done.add(node)
    done=set()
    for node in mixture_graph:check_cycle(node,set(),done)
    destination.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination) as td:
        stage=Path(td); db=sqlite3.connect(stage/"history-of-science.sqlite")
        db.row_factory=sqlite3.Row
        db.executescript((HERE/"schema.sql").read_text())
        db.executemany("INSERT INTO relationship_types VALUES (?)",[(t,) for t in terms])
        for ident,d in docs.items():
            m=d["metadata"]; rel=d["path"]
            db.execute("INSERT INTO entities VALUES (?,?,?,?,?,?,?,?)",(ident,d["type"],d["name"],rel,d["status"],dump(m),d["front"],d["body"]))
            if "external_ids" in m and not isinstance(m["external_ids"],dict):
                issue(warnings,rel,"external_ids must be a mapping")
            for namespace,value,origin in external_ids(m):
                normalized=normalize_external(namespace,value)
                if normalized is None:
                    issue(warnings,rel,f"Invalid or unsupported external ID: {namespace} ({origin})")
                    continue
                db.execute("INSERT OR IGNORE INTO external_identifiers VALUES (?,?,?,?)",
                           (ident,namespace,normalized,origin))
            for namespace, in db.execute("SELECT namespace FROM external_identifiers WHERE entity_id=? GROUP BY namespace HAVING count(DISTINCT value)>1",(ident,)):
                issue(warnings,rel,f"Conflicting external identity claims: {namespace}")
            labels = sorted({(k,str(v)) for k in ("aliases","fields","tags","roles","symbol","classification","formula","composition_kind") for v in values(m.get(k)) if v not in (None,"")})
            db.executemany("INSERT INTO entity_labels VALUES (?,?,?)",[(ident,k,v) for k,v in labels])
            db.execute("INSERT INTO entity_search VALUES (?,?,?,?)",(ident,d["name"]," ".join(v for k,v in labels),d["body"]))
            for k in ("date","born","died","discovery_year","published"):
                v=m.get(k)
                if isinstance(v,(str,int)) or (v is not None and hasattr(v,"isoformat")):
                    db.execute("INSERT INTO dates VALUES (?,?,?,?)",(ident,k,str(v),year(v)))
            def add_location(kind,name,lat,lon,source,url):
                pair=coords(lat,lon)
                if pair is None:
                    if lat is not None or lon is not None: issue(warnings,rel,f"Invalid coordinates: {name}")
                    return
                if not source: issue(warnings,rel,f"Missing coordinate source: {name}");return
                db.execute("INSERT OR IGNORE INTO locations VALUES (?,?,?,?,?,?,?)",(ident,kind,str(name),*pair,str(source),url))
            if "latitude" in m or "longitude" in m:
                add_location("place",d["name"],m.get("latitude"),m.get("longitude"),m.get("coordinate_source"),m.get("google_maps"))
            enrichment=m.get("enrichment") or {}
            if isinstance(enrichment,dict):
                for place in values(enrichment.get("birthplaces")):
                    if isinstance(place,dict):
                        add_location("birthplace",place.get("name") or place.get("id") or "Unknown",place.get("latitude"),place.get("longitude"),place.get("coordinate_source") or place.get("source"),place.get("maps_url"))
                for media in values(enrichment.get("media")):
                    if not isinstance(media,dict):continue
                    if not all(media.get(k) for k in ("file","source_url","license")):
                        issue(warnings,rel,"Incomplete media attribution");continue
                    db.execute("INSERT OR IGNORE INTO media VALUES (?,?,?,?,?,?,?,?,?)",(ident,*[media.get(k) for k in ("file","source_url","original_url","license","license_url","credit","caption","kind")]))
        # Only explicit five-column relationship rows become semantic edges.
        # Ordinary Markdown hyperlinks are separate cross references, not claims.
        for ident,d in docs.items():
            rel=d["path"]
            for n,line in enumerate(d["body"].splitlines(),d["line_offset"]+1):
                if d["type"]=="connection-tree" and EDGE.match(line):
                    parts=[v.strip() for v in line.split("|",4)]
                    if len(parts)!=5 or not all(parts): issue(errors,rel,f"Malformed relationship at line {n}");continue
                    a,p,b,evidence,citation=parts
                    if a not in docs or b not in docs or p not in terms:
                        issue(errors,rel,f"Unresolved relationship at line {n}: {a} {p} {b}");continue
                    citation_id=citation if citation in docs else None
                    if IDENT.fullmatch(citation) and citation_id is None: issue(warnings,rel,f"Unresolved source ID {citation}")
                    key="edge-"+hashlib.sha256(dump(parts).encode()).hexdigest()
                    db.execute("INSERT OR IGNORE INTO relationships VALUES (?,?,?,?,?,?,?)",(key,a,p,b,evidence,citation,citation_id))
                    db.execute("INSERT OR IGNORE INTO relationship_origins VALUES (?,?,?)",(key,rel,n))
                for href in LINK.findall(line):
                    u=urlsplit(href)
                    if u.scheme or u.netloc or not u.path: continue
                    target=(root/rel).parent.joinpath(unquote(u.path)).resolve()
                    try: target_rel=target.relative_to(root).as_posix()
                    except ValueError: issue(warnings,rel,f"Link escapes repository: {href}");continue
                    if target_rel in by_path:
                        db.execute("INSERT OR IGNORE INTO cross_references VALUES (?,?,?,?)",(ident,by_path[target_rel],href,n))
                    elif not target.exists() and target.suffix.lower()==".md":
                        issue(warnings,rel,f"Unresolved Markdown path: {href}")
        for namespace,value,ids in db.execute("SELECT namespace,value,group_concat(DISTINCT entity_id) FROM external_identifiers GROUP BY namespace,value HAVING count(DISTINCT entity_id)>1 ORDER BY namespace,value"):
            issue(warnings,"external_identifiers",f"Shared identity {namespace}:{value} — review {ids}; not automatically merged")
        db.commit()
        integrity=db.execute("PRAGMA integrity_check").fetchone()[0]
        foreign_errors=[list(row) for row in db.execute("PRAGMA foreign_key_check")]
        if integrity!="ok" or foreign_errors: issue(errors,"database","SQLite integrity or foreign-key check failed")
        counts={table:db.execute(f"SELECT count(*) FROM {table}").fetchone()[0] for table in ("entities","relationships","relationship_origins","cross_references","entity_labels","dates","locations","media","relationship_types","external_identifiers")}
        manifest={"schema_version":2,"source_commit":revision,"markdown_files_scanned":len(paths),"counts":counts,
                  "types":dict(db.execute("SELECT type,count(*) FROM entities GROUP BY type")),"integrity":integrity,
                  "foreign_key_errors":foreign_errors,"errors":errors,"warnings":warnings,
                  "scope":"Numbered directories and root Markdown; templates and schemas excluded from entities. Explicit connection-tree rows only; hyperlinks are separate; anchors not validated."}
        payload={"manifest":manifest}
        for table in ("entities","relationship_details","cross_references","dates","locations","media","entity_labels","external_identifiers"):
            columns="id,type,name,path,status,metadata_json" if table=="entities" else "*"
            payload[table]=[dict(row) for row in db.execute(f"SELECT {columns} FROM {table} ORDER BY 1,2")]
        for record in payload["entities"]: record["metadata"]=json.loads(record.pop("metadata_json"))
        db.close()
        (stage/"manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
        (stage/"atlas-index.json").write_text(json.dumps(payload,ensure_ascii=False,separators=(",",":"))+"\n")
        if errors:
            # Do not replace a previous good database or publishable index.
            (destination/"validation-failed.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
        else:
            for fn in ("history-of-science.sqlite","manifest.json","atlas-index.json"):
                (stage/fn).replace(destination/fn)
            (destination/"validation-failed.json").unlink(missing_ok=True)
    return manifest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=HERE.parents[1])
    p.add_argument("--output",type=Path)
    args=p.parse_args(); root=args.root.resolve()
    try: revision=subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True,stderr=subprocess.DEVNULL).strip()
    except (OSError,subprocess.CalledProcessError): revision=None
    report=build(root,args.output or root/"build/atlas",revision)
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 1 if report["errors"] else 0
if __name__=="__main__": raise SystemExit(main())
