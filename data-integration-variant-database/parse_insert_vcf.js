const fs = require("fs");
const path = require("path");
const readline = require("readline");
const VCF = require("@gmod/vcf").default;
const Database = require("better-sqlite3");

// Parsing three fields using the format of SnpEff effect, impact, gene
function parseEff(eff) {
  if (!eff) return []; 

  const eff_section = Array.isArray(eff) ? eff.join(",") : String(eff); 
  return eff_section.split(",").map((eff_field) => {

    const effect = eff_field.slice(0, eff_field.indexOf("("));
    const inside = eff_field.slice(eff_field.indexOf("(") + 1, eff_field.lastIndexOf(")"));
    const info_fields = inside.split("|");
    return { effect: effect, impact: info_fields[0], gene: info_fields[5] }; // Returns object with effect, impact, gene
  });
}

const vcf_path = process.argv[2]; // input VCF path from terminal

const db = new Database("./tomato_variant_db.sqlite"); // open SQLİte DB

// Insert statements
const insert_sample = db.prepare("INSERT INTO samples(sample_name) VALUES (?)");
const getting_sample_id = db.prepare("SELECT sample_id FROM samples WHERE sample_name = ?");
const insert_variant = db.prepare("INSERT INTO variants(sample_id, chrom, pos) VALUES (?, ?, ?)");
const getting_variant_id = db.prepare("SELECT variant_id FROM variants WHERE sample_id=? AND chrom=? AND pos=?");
const insert_annotation = db.prepare("INSERT INTO annotations(variant_id, effect, impact, gene) VALUES (?, ?, ?, ?)");

// Getting the sample name from the VCF filepath and inserting into DB 
const sample_name = path.parse(vcf_path).name;
insert_sample.run(sample_name);
const sample_id = getting_sample_id.get(sample_name).sample_id;

// Reading line by line
const read_line = readline.createInterface({ input: fs.createReadStream(vcf_path) });

let parser = null; 

read_line.on("line", (line) => {
  if (line.startsWith("##")) return; // Skip ## lines

  if (line.startsWith("#CHROM")) {
    parser = new VCF({ header: line }); // let parser  = null starts from #CHROM row
    return;
  }
  const record = parser.parseLine(line);  // Single line of variant
  const effs = parseEff(record.INFO.EFF); // parseEff function called on EFF field

  insert_variant.run(sample_id, record.CHROM, record.POS); // Store variant
  const variant_id = getting_variant_id.get(sample_id, record.CHROM, record.POS).variant_id;
  for (const area of effs) {
    insert_annotation.run(variant_id, area.effect, area.impact, area.gene); // Store each annotation
  }
});

read_line.on("close", () => {
  db.close(); // close DB when finished
});
