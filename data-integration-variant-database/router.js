const express = require("express"); // Import Express framework
const tomato_router = express.Router(); // Create a new router instance
const sqlite3 = require("sqlite3").verbose(); // Import SQLite3 for database operations
const db = new sqlite3.Database("./tomato_variant_db.sqlite"); // Connect to SQLite database

tomato_router.use(function (req, res, next) {
    console.log("Received request to open tomato variant database");
    next();
});

tomato_router.get("", function (req, res) {
    res.send("Welcome!");
});

// List of datasets in the database
tomato_router.get('/datasets', function (req, res) {
    const query = "SELECT * FROM samples;";
    db.all(query, [], (err, rows) => {
        if (err) {
            throw err;
        }
        res.json(rows);
    });
});

// List of total variants in the database
tomato_router.get("/variants/total", function (req, res) {
    const query = "SELECT COUNT(*) AS total_variants_in_the_database FROM variants;";
    db.all(query, [], (err, rows) => {
        if (err) {
            throw err;
        }
        res.json(rows);
    });
});

// List of total variants  for a sample
tomato_router.get("/variants/total/:sample_name", function (req, res) {
    const query = 
    "SELECT variants.chrom, COUNT(*) AS total_variants \
    FROM variants \
    JOIN samples ON samples.sample_id = variants.sample_id \
    WHERE samples.sample_name = ? \
    GROUP BY variants.chrom;";
        
        db.all(query, [req.params.sample_name], (err, row) => {
        if (err) {
            throw err;
        }
        res.json(row);
    });
});


// List of genes affected by moderate / high impact variants
tomato_router.get("/genes/:sample/:chrom/:start/:end", function (req, res) {

    const query =
    "SELECT variants.pos, annotations.gene \
    FROM samples \
    JOIN variants ON variants.sample_id = samples.sample_id \
    JOIN annotations ON annotations.variant_id = variants.variant_id \
    WHERE samples.sample_name = ? \
    AND variants.chrom = ? \
    AND variants.pos BETWEEN ? AND ? \
    AND annotations.impact IN ('HIGH','MODERATE') \
    ORDER BY variants.pos;";

    db.all(
        query,
        [
            req.params.sample,
            req.params.chrom,
            req.params.start,
            req.params.end
        ],
        function (err, rows) {
            if (err) throw err;
            res.json(rows);
        }
    );
});

// List samples that contain variants affecting a specific gene
tomato_router.get("/samples/by_gene/:gene", (req, res) => {
  
    const gene = req.params.gene;

    const query = 
    "SELECT DISTINCT samples.sample_name FROM samples\
    JOIN variants \
    ON variants.sample_id = samples.sample_id \
    JOIN annotations \
    ON annotations.variant_id = variants.variant_id \
    WHERE annotations.gene = ?;";

  db.all(query, [gene], (err, rows) => {
    if (err) {
      throw err;
    }
    res.json(rows); //
  });
});

module.exports = tomato_router; 