# Tomato Variant Database and REST API

Integrates VCF variant calls (annotated with SnpEff) into a relational SQLite database and exposes them through a small Express API.

- `schema.sql`: tables `samples`, `variants`, `annotations`
- `parse_insert_vcf.js`: parses VCF files and inserts into the database
- `server.js`, `router.js`: API under `/tomato` (datasets, total variants, per-sample variants, genes in a region, samples by gene)
- `docs/`: report, ER diagram, flowchart, user manual

```bash
npm install
sqlite3 tomato_variant_db.sqlite < schema.sql
node parse_insert_vcf.js <annotated.vcf>
node server.js   # http://localhost:3000/tomato
```
The database file and VCF inputs are not included.
