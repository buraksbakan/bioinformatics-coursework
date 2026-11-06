# BCFtools Stats Parser (Python)

Command-line tool that parses `bcftools stats` output (`.vchk`), prints summary numbers and optionally exports per-section text files and plots.

**Modules:** `main.py` (CLI), `parser_module.py` (section parsing), `plotting_module.py` (plots), `utils_module.py`.

```bash
python main.py test_data/<file>.vchk output_folder        # summary numbers only
python main.py test_data/<file>.vchk output_folder -sn    # plus SN section
python main.py test_data/<file>.vchk output_folder -all   # all sections + plots
```

Example outputs are in `output_data1/`, `output_test/` and `summary*.pdf`.
Requires Python 3, matplotlib (and numpy/pandas if imported by the modules).
