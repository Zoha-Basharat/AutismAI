
# AutismAI

## Project Overview

AutismAI is a research-oriented Python project designed to investigate adult autism screening data using statistical analysis and machine-learning approaches.

The project uses the UCI Adult Autism Screening dataset to examine associations between selected demographic and family-history variables and ASD screening outcomes.

**Important:** The dataset represents screening outcomes, not confirmed clinical diagnoses. The project is intended for research and educational purposes and is not a diagnostic tool.

## Research Objectives

1. Prepare and inspect the adult autism screening dataset.
2. Investigate associations between selected predictors and ASD screening positivity.
3. Develop and compare machine-learning classification models.
4. Evaluate predictive performance using cross-validation.
5. Examine model coefficients and permutation-based feature importance.
6. Explore unsupervised clustering as an additional analytical approach.

## Dataset

**Source:** UCI Adult Autism Screening dataset.

The original cleaned dataset contains 704 observations and 25 columns.

After applying the adult eligibility criterion (age 18–100 years), 683 observations were retained.

### Outcome Distribution

| Screening outcome | Observations |
|---|---:|
| Screening-negative | 499 |
| Screening-positive | 184 |
| Total | 683 |

### Selected Predictors

- Age
- Gender
- Immediate family history of PDD (`austim`)

The outcome variable is encoded as:

- 0 = Screening-negative
- 1 = Screening-positive

Questionnaire-derived variables and other potentially outcome-related fields were excluded from the primary machine-learning predictor set to reduce target leakage.

## Statistical Analysis

The statistical analysis includes:

- Descriptive data inspection
- Multivariable logistic regression
- HC3 robust standard errors
- Adjusted odds ratios and confidence intervals
- Multicollinearity assessment using VIF
- Linearity assessment using the Box–Tidwell approach
- Influence diagnostics using Cook's distance
- Sensitivity analyses
- Internal cross-validation performance assessment

## Machine-Learning Analysis

Four classification algorithms were evaluated:

1. Logistic Regression
2. Random Forest
3. Support Vector Machine
4. Gradient Boosting

### Model Evaluation

The analysis includes:

- Stratified five-fold cross-validation
- Nested cross-validation
- Hyperparameter optimisation
- ROC-AUC
- Accuracy
- Precision
- Recall
- F1-score
- Brier score
- Confusion matrices
- Threshold analysis
- Majority-class baseline comparison
- Permutation feature importance


## Project Structure

```text
AutismAI/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── Autism-Adult-Data_Cleaned.csv
│   └── raw/
│       ├── Autism-Adult-Data.arff
│       └── Autism-Screening-Adult-Data Description.docx
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_multivariable_logistic_regression.ipynb
│   └── 03_machine_learning_model_comparison.ipynb
├── results/
│   ├── statistical_report.md
│   └── [Analysis outputs and figures]
└── src/
    ├── clustering.py
    ├── evaluation.py
    └── preprocessing.py
```


## Installation

### 1. Clone or download the project

Open the project directory in Visual Studio Code.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Analysis

Open the notebooks in the `notebooks/` directory and execute their cells using the project virtual environment.

The reusable Python modules are located in `src/`.

## Reproducibility

The machine-learning analysis uses stratified cross-validation with fixed random seeds for reproducibility.

The nested cross-validation procedure separates hyperparameter optimisation from outer-fold performance evaluation.

The project records its package dependencies in `requirements.txt`.

## Limitations

- The dataset represents adult autism screening outcomes rather than confirmed clinical diagnoses.
- The analysis is based on a limited set of demographic and family-history predictors.
- Internal cross-validation does not establish external generalisability.
- The clustering analysis requires additional validation before clusters can be interpreted.
- Model predictions must not be used for clinical diagnosis or individual medical decisions.

## Ethical Considerations

The analysis is intended for research and educational purposes.

Results should be interpreted cautiously, particularly because screening outcomes do not establish clinical diagnoses.

## Project Status

Statistical analysis and machine-learning model evaluation have been completed.

Reusable preprocessing, evaluation, and clustering modules have been created and tested.

Project documentation and final validation are in progress.

## Dataset Source and Attribution

This project uses the Autism Screening Adult dataset from the UCI Machine Learning Repository.

**Original citation:**

Thabtah, F. (2017). *Autism Screening Adult* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5F019

**License:** Creative Commons Attribution 4.0 International (CC BY 4.0).

The dataset was used for academic and research purposes. Data cleaning, preprocessing, statistical analysis, and machine learning were conducted as part of the AutismAI project.

**Original dataset:** https://archive.ics.uci.edu/dataset/426/autism+screening+adult