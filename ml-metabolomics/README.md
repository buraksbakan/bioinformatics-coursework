# Machine Learning for Metabolomics

Two objectives on year-1/year-2 metabolite profiles (DCA vs CA groups).

- **Objective 1 (R):** `BurakSertacBakan_S485902_Objective1.R`, using mlr3, ranger, caret and DynForest.
- **Objective 2 (Python):** `objective2/BurakSertacBakan_S485902_MLM_Objective2.py` extracts catch22 time-series features and compares Random Forest with SVM kernels. Outputs (accuracy comparison across kernels, confusion matrices, metabolite means) are in `objective2/outputs/`.
- `report/` has the written report.

Requires pandas, numpy, scikit-learn, pycatch22, seaborn, matplotlib. The Year 1 data file is not included (only `CA_Year2.csv`, `DCA_Year2.csv`). The R scripts use `setwd`, so adjust the path.
