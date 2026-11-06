#Objective 2 - DCA vs CA Classification using Catch22 + Random Forest and SVM
#Burak Sertac Bakan 485902

import os
import pandas as pd
import numpy as np
import pycatch22
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.pipeline import Pipeline

#Setup Output Directory 
#Script"s directory and create an outputs folder for plots
script_folder = os.path.dirname(os.path.abspath(__file__))
output_folder = os.path.join(script_folder, "outputs")
os.makedirs(output_folder, exist_ok=True)

#Data Loading
#Load the Year 2 experimental datasets for Dynamic Controlled Atmosphere (DCA) and Controlled Atmosphere (CA)
dca_data = pd.read_csv(os.path.join(script_folder, "DCA_Year2.csv"))
ca_data = pd.read_csv(os.path.join(script_folder, "CA_Year2.csv"))

#Data Cleaning & Preprocessing
dca_data.columns = dca_data.columns.str.strip()
ca_data.columns = ca_data.columns.str.strip()

#Add a label column before merging the two dataframes
dca_data["Treatment"] = "DCA"
ca_data["Treatment"] = "CA"

#Merge both groups into a single  dataframe
all_data = pd.concat([dca_data, ca_data], ignore_index=True)

#Separate non-numeric metadata from measurements
metadata_cols = ["Sample ID", "Storage Week", "Ripening Stage", "Treatment"]
metabolite_cols = [col for col in all_data.columns if col not in metadata_cols]

#Labels to binary integers for machine learning
labels = [1 if t == "DCA" else 0 for t in all_data["Treatment"]]
treatment_labels = pd.Series(labels)
print("Missing values in DCA raw data")
print(dca_data[metabolite_cols].isnull().sum().sum())

print("Missing values in CA raw data")
print(ca_data[metabolite_cols].isnull().sum().sum())

#Catch22 Feature Extraction
print("Extracting Catch22 features")

#Define 6 time points and number of biological replicates
weeks = [0, 5, 11, 17, 23, 29]
NUMBER_OF_REPLICATES = 12

#Raw data into time-series "trajectories" for each replicate, (22 features * 36 metabolites) = 792 CAtch22 Features
#12 replicates per treatment group, 2 groups = 24 trajectories total so final matrix is 24 rows * 792 columns
def build_trajectories(df, treatment_label):
    trajectories = [] #List to hold trajectory dictionaries for each replicate
    for rep_idx in range(NUMBER_OF_REPLICATES): #Iterate through each replicate index
        time_points = [] #List to hold the metabolite values across time points
        for week in weeks: #Loop through each storage week
            week_df = df[df["Storage Week"] == week].reset_index(drop=True)#Filter by week and pick the specific replicate index
            row = week_df.loc[rep_idx, metabolite_cols].values.astype(float)#Extract the metabolite values for the specific replicate and convert to float
            time_points.append(row) #Append the metabolite values for this time point to the list
        traj = np.array(time_points) #Resulting shape: (6, 36)
        trajectories.append({"trajectory": traj, "label": treatment_label})
    return trajectories

#Generate trajectories for both treatment groups
dca_trajs = build_trajectories(dca_data, treatment_label=1)
ca_trajs = build_trajectories(ca_data, treatment_label=0)
all_trajs = dca_trajs + ca_trajs

#To extract the 22 features names with a pseudo time series
catch22_names = pycatch22.catch22_all([0.0] * 12)["names"] 
print(catch22_names)

#Iterate through every metabolite in every trajectory to calculate the 22 features
feature_rows = []
for traj_dict in all_trajs:
    traj = traj_dict["trajectory"]#6 weeks, 36 metabolites
    feature_vec = []
    for met_idx in range(len(metabolite_cols)):
        #Extract metabolite time series across the 6 weeks
        ts = traj[:, met_idx].tolist()
        #Handle missing data with mean imputation of trajectory
        ts_clean = [x if not np.isnan(x) else float(np.nanmean(ts)) for x in ts]
        #Calculate the Catch22 statistics with cleaned time series and values
        c22 = pycatch22.catch22_all(ts_clean)["values"]
        feature_vec.extend(c22)
    feature_rows.append(feature_vec)

#Organize the extracted features into a DataFrame (36 metabolites * 22 features = 792 columns)
col_names = [f"{met}_{c22}" for met in metabolite_cols for c22 in catch22_names]
catch22_features = pd.DataFrame(feature_rows, columns=col_names)
treatment_labels = pd.Series([t["label"] for t in all_trajs])

print(f"Feature matrix: {catch22_features.shape}")
print(f"DCA: {(treatment_labels == 1).sum()}, CA: {(treatment_labels == 0).sum()}")

#StratifiedShuffleSplit to ensure the ratio of DCA to CA
def run_models(classifier, feature_matrix, target_labels, n_runs=10): #Classifier SVM and RF, feature matrix, labels 1/0()DCA/CA, number of random splits
    accuracy_list = []
    confusion_list = []
    #70/30 Train/Test split 10 times randomly repeated
    for seed in range(n_runs):
        splitter = StratifiedShuffleSplit(n_splits=1, test_size=0.3, random_state=seed) #70/30 Train/Test
        train_idx, test_idx = next(splitter.split(feature_matrix, target_labels)) #Get the indices for the train and test sets
        model_pipeline = Pipeline([
            ("scaler", StandardScaler()), #For concentration differences in our metabolite features
            ("clf", classifier) 
        ])

        # Fit and evaluate
        model_pipeline.fit(feature_matrix.iloc[train_idx], target_labels.iloc[train_idx])
        predictions = model_pipeline.predict(feature_matrix.iloc[test_idx])
        acc = accuracy_score(target_labels.iloc[test_idx], predictions)
        cm = confusion_matrix(target_labels.iloc[test_idx], predictions)

        accuracy_list.append(acc)
        confusion_list.append(cm)
        print(f"Seed {seed}: Accuracy = {acc:.2f}")

    return accuracy_list, confusion_list


#Model 1: Random Forest
print("\nRandom Forest + Catch22")
rf_model = RandomForestClassifier(n_estimators=300, max_depth=15, min_samples_leaf=2, random_state=220900, n_jobs=-1)
rf_accuracies, rf_confusion_matrices = run_models(rf_model, catch22_features, treatment_labels)
print(f"RF Mean Accuracy: {np.mean(rf_accuracies):.2f} +/- {np.std(rf_accuracies):.2f}")

#Model 2: Support Vector Machines with Kernel Comparison
#There is a need to compare different kernels to determine how the data is best separated in higher-dimensional space. This is a weakness of SVMs
svm_kernels = {
    "Linear": SVC(kernel="linear", C=1.0, random_state=220900),
    "RBF": SVC(kernel="rbf", C=1.0, gamma="scale", random_state=220900),
    "Polynomial": SVC(kernel="poly", C=1.0, degree=2, gamma="scale", coef0=1, random_state=220900), #Degree of polynomial was changed to 2 and 4 to test if it improves performance, but 3 was best and the accuracy was captured manually for the report
    "Sigmoid": SVC(kernel="sigmoid", C=1.0, gamma="scale", random_state=220900),
}

kernel_results = {}
for kernel_name, svm_clf in svm_kernels.items(): #Iterate through each kernel, run the SVM model, and store the results
    print(f"\nSVM ({kernel_name}) + Catch22")
    accs, cms = run_models(svm_clf, catch22_features, treatment_labels)
    kernel_results[kernel_name] = {"accuracies": accs, "cms": cms}
    print(f"Mean Accuracy: {np.mean(accs):.2f} +/- {np.std(accs):.2f}")


#Visualization 

# 1. Accuracy bar chart across 10 partitions
all_model_names = ["RF"] + list(svm_kernels.keys())
all_accuracies = [rf_accuracies] + [kernel_results[k]["accuracies"] for k in svm_kernels]
colours = ["blue", "red", "green", "purple", "orange"]
bar_width = 0.15

fig, ax = plt.subplots(figsize=(14, 6))
for i, (name, accs, colour) in enumerate(zip(all_model_names, all_accuracies, colours)):
    offset = (i - len(all_model_names) / 2) * bar_width + bar_width / 2
    ax.bar(np.arange(10) + offset, accs, bar_width, label=name, color=colour, alpha=0.85)
    ax.axhline(np.mean(accs), color=colour, linestyle="--", linewidth=1,
               label=f"{name} mean={np.mean(accs):.2f}")

ax.set(xlabel="Partition (seed)", ylabel="Accuracy",
       title="Accuracy Across 10 Partitions – DCA vs CA",
       xticks=np.arange(10), ylim=(0, 1.15))
ax.legend(fontsize=8, ncol=2)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "accuracy_comparison_all_kernels.png"), dpi=150)
plt.show()

# 2. Confusion matrices – RF vs best SVM kernel
best_kernel = max(kernel_results, key=lambda k: np.mean(kernel_results[k]["accuracies"]))
print(f"Best SVM kernel: {best_kernel} (mean acc={np.mean(kernel_results[best_kernel]['accuracies']):.2f})")

fig, axes = plt.subplots(1, 2, figsize=(9, 4))
labels = ["CA", "DCA"]
for ax, (title, cms, cmap) in zip(axes, [
    (f"Random Forest\nAggregated CM (10 partitions)", rf_confusion_matrices, "Blues"),
    (f"SVM ({best_kernel})\nAggregated CM (10 partitions)", kernel_results[best_kernel]["cms"], "Reds"),
]):
    sns.heatmap(np.sum(cms, axis=0), annot=True, fmt="d", cmap=cmap, ax=ax,
                xticklabels=labels, yticklabels=labels)
    ax.set(title=title, xlabel="Predicted", ylabel="Actual")

plt.suptitle("RF vs Best SVM Kernel – DCA vs CA (Year 2)", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "cm_rf_vs_best_svm.png"), dpi=150, bbox_inches="tight")
plt.show()

# 3. Top-10 metabolites by mean difference between DCA and CA
met_data = all_data[metabolite_cols].fillna(all_data[metabolite_cols].median())
dca_mask = all_data["Treatment"] == "DCA"

top10 = (pd.DataFrame({
    "Metabolite": metabolite_cols,
    "Mean_DCA": met_data[dca_mask.values].mean().values,
    "Mean_CA": met_data[~dca_mask.values].mean().values,
}).assign(Abs_Diff=lambda d: abs(d.Mean_DCA - d.Mean_CA)).sort_values("Abs_Diff", ascending=False).head(10).reset_index(drop=True))

x = np.arange(len(top10))
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(x - 0.2, top10["Mean_DCA"], 0.4, label="DCA", color="steelblue")
ax.bar(x + 0.2, top10["Mean_CA"],  0.4, label="CA",  color="coral")
ax.set_xticks(x)
ax.set_xticklabels(top10["Metabolite"], rotation=45, ha="right", fontsize=8)
ax.set(ylabel="Mean Concentration", title="Top 10 Metabolites by Mean Difference – DCA vs CA")
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "metabolite_mean_comparison.png"), dpi=150)
plt.show()