PRAGMA foreign_keys = ON;
CREATE TABLE entities (
  id TEXT PRIMARY KEY, type TEXT NOT NULL, name TEXT NOT NULL,
  path TEXT NOT NULL UNIQUE, status TEXT NOT NULL,
  metadata_json TEXT NOT NULL, front_matter TEXT NOT NULL, body TEXT NOT NULL
);
CREATE INDEX entities_type ON entities(type);
CREATE TABLE entity_labels (
  entity_id TEXT NOT NULL REFERENCES entities(id), kind TEXT NOT NULL,
  label TEXT NOT NULL, PRIMARY KEY(entity_id, kind, label)
);
CREATE INDEX labels_lookup ON entity_labels(label COLLATE NOCASE);
CREATE TABLE external_identifiers (
  entity_id TEXT NOT NULL REFERENCES entities(id),
  namespace TEXT NOT NULL, value TEXT NOT NULL, origin TEXT NOT NULL,
  PRIMARY KEY(entity_id, namespace, value, origin)
);
CREATE INDEX external_id_lookup ON external_identifiers(namespace,value);
CREATE TABLE relationship_types (predicate TEXT PRIMARY KEY);
CREATE TABLE relationships (
  edge_key TEXT PRIMARY KEY,
  source_id TEXT NOT NULL REFERENCES entities(id),
  predicate TEXT NOT NULL REFERENCES relationship_types(predicate),
  target_id TEXT NOT NULL REFERENCES entities(id),
  evidence TEXT NOT NULL, citation TEXT NOT NULL,
  citation_id TEXT REFERENCES entities(id)
);
CREATE INDEX relationships_out ON relationships(source_id, predicate);
CREATE INDEX relationships_in ON relationships(target_id, predicate);
CREATE TABLE relationship_origins (
  edge_key TEXT NOT NULL REFERENCES relationships(edge_key),
  path TEXT NOT NULL, line INTEGER NOT NULL,
  PRIMARY KEY(edge_key,path,line)
);
CREATE TABLE cross_references (
  source_id TEXT NOT NULL REFERENCES entities(id),
  target_id TEXT NOT NULL REFERENCES entities(id),
  link TEXT NOT NULL, line INTEGER NOT NULL,
  PRIMARY KEY (source_id,target_id,link,line)
);
CREATE INDEX cross_references_in ON cross_references(target_id);
CREATE TABLE dates (
  entity_id TEXT NOT NULL REFERENCES entities(id),
  kind TEXT NOT NULL, value TEXT NOT NULL, year INTEGER,
  PRIMARY KEY(entity_id,kind,value)
);
CREATE INDEX dates_year ON dates(year);
CREATE TABLE locations (
  entity_id TEXT NOT NULL REFERENCES entities(id),
  kind TEXT NOT NULL, name TEXT NOT NULL, latitude REAL NOT NULL CHECK(latitude BETWEEN -90 AND 90),
  longitude REAL NOT NULL CHECK(longitude BETWEEN -180 AND 180),
  source TEXT NOT NULL, maps_url TEXT, PRIMARY KEY(entity_id,kind,name,latitude,longitude)
);
CREATE TABLE media (
  entity_id TEXT NOT NULL REFERENCES entities(id), file TEXT NOT NULL,
  source_url TEXT NOT NULL, original_url TEXT, license TEXT NOT NULL,
  license_url TEXT, credit TEXT, caption TEXT, kind TEXT, PRIMARY KEY(entity_id,file)
);
CREATE VIRTUAL TABLE entity_search USING fts5(id UNINDEXED,name,labels,body);
CREATE VIEW relationship_details AS
SELECT r.edge_key,r.source_id,a.name AS source_name,r.predicate,r.target_id,
       b.name AS target_name,r.evidence,r.citation,r.citation_id
FROM relationships r JOIN entities a ON a.id=r.source_id JOIN entities b ON b.id=r.target_id;
CREATE VIEW people AS SELECT id,name,path,status,metadata_json FROM entities WHERE type='person';
CREATE VIEW elements AS SELECT id,name,path,status,json_extract(metadata_json,'$.symbol') AS symbol,
  json_extract(metadata_json,'$.atomic_number') AS atomic_number FROM entities WHERE type='element';
CREATE VIEW learning_paths AS SELECT id,name,path,status,metadata_json FROM entities WHERE type='learning-path-entry';
