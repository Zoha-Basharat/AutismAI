# AutismAI
### Statistical Analysis and Machine Learning for Adult Autism Screening Data

## Project Overview

AutismAI is a research-oriented Python project designed to investigate adult autism screening data using statistical analysis and machine-learning approaches.

The project uses the **UCI Adult Autism Screening dataset** to examine associations between selected demographic and familial characteristics and positive Autism Spectrum Disorder (ASD) screening classification.

The analysis combines multivariable logistic regression, statistical diagnostics, sensitivity analyses, nested cross-validation, classification performance evaluation and feature-importance assessment.

**Important:** The dataset represents autism screening outcomes, not confirmed clinical diagnoses. AutismAI is an academic and educational research project and is not intended to function as a clinical diagnostic tool.

## Research Objectives

The primary objective is to investigate associations between selected demographic and familial factors and positive ASD screening classification among adults.

The specific objectives are to:

1. Examine the distribution and characteristics of selected study variables.
2. Estimate adjusted associations between age, gender, family PDD status and ASD screening positivity.
3. Assess statistical model assumptions and regression diagnostics.
4. Evaluate model discrimination and calibration.
5. Compare the predictive performance of multiple machine-learning algorithms.
6. Investigate predictor contributions through regression coefficients and permutation feature importance.
7. Assess the robustness of findings through sensitivity analyses and internal cross-validation.

## Dataset Description

The project uses the **Autism Screening Adult** dataset from the UCI Machine Learning Repository.

- Original dataset size: 704 records.
- Eligible analytical sample: 683 records.
- Screening-negative records: 499.
- Screening-positive records: 184.

### Sample Selection

The analytical sample was restricted to adults aged 18–100 years with non-missing age information.

A total of 21 records were excluded:
- 18 records with age below 18 years.
- 1 record with age above 100 years.
- 2 records with missing age.

The resulting analytical sample consisted of 683 records, with observed ages ranging from 18 to 64 years.

### Variables Used

The primary analyses included the following variables:

| Variable | Description |
|---|---|
| `ASD_positive` | Binary screening outcome (0 = NO, 1 = YES) |
| `age` | Participant age in years |
| `gender` | Participant gender |
| `austim` | Whether an immediate family member has PDD |

The outcome represents screening classification rather than a confirmed clinical diagnosis.

## Project Structure

```text
AutismAI/
│
├── .gitignore
├── README.md
├── requirements.txt
│
├── data/
│   ├── Autism-Adult-Data_Cleaned.csv
│   └── raw/
│       ├── Autism-Adult-Data.arff
│       └── Autism-Screening-Adult-Data Description.docx
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_multivariable_logistic_regression.ipynb
│   └── 03_machine_learning_model_comparison.ipynb
│
├── results/
│   ├── statistical_report.md
│   └── [Analysis outputs and figures]
│
└── src/
    ├── clustering.py
    ├── evaluation.py
    └── preprocessing.py
```

## Methodology

### 1. Data Inspection and Preprocessing

The initial data-inspection workflow examined dataset structure, variable distributions, missing information and sample eligibility.

The analytical dataset was prepared for statistical modelling and machine-learning evaluation. The outcome was represented as a binary classification variable.

### 2. Statistical Analysis

Multivariable logistic regression was performed using a binomial Generalized Linear Model (GLM) with a logit link function.

HC3 robust standard errors were used to account for potential heteroscedasticity.

The statistical workflow included:

- Descriptive analysis.
- Adjusted odds ratios and 95% confidence intervals.
- Statistical significance testing.
- Multicollinearity assessment using Variance Inflation Factors (VIF).
- Assessment of age linearity in the logit using the Box–Tidwell approach.
- Influence diagnostics using Cook's distance and leverage.
- Deviance residual assessment.
- Model discrimination using ROC-AUC.
- Calibration assessment using the Brier score and calibration plots.
- Stratified five-fold cross-validation.
- Sensitivity analyses excluding exact duplicate records and observations flagged by Cook's distance.

### 3. Machine-Learning Analysis

Four supervised classification algorithms were evaluated:

1. Logistic Regression
2. Random Forest
3. Support Vector Machine (SVM)
4. Gradient Boosting

A nested stratified cross-validation framework was implemented for hyperparameter optimisation and internal model evaluation.

**Cross-validation configuration:**

- Outer cross-validation: 5 folds.
- Inner cross-validation: 3 folds.
- Hyperparameter optimisation metric: ROC-AUC.
- Candidate hyperparameter configurations: 80.

Model performance was assessed using:

- ROC-AUC.
- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrices.
- Comparison with a majority-class baseline.

Additional analyses included classification threshold assessment, Logistic Regression coefficient analysis and permutation feature importance.

## Results

### 1. Multivariable Logistic Regression

The primary statistical model identified associations between the selected predictors and positive ASD screening classification.

| Predictor | Adjusted OR | 95% CI | p-value |
|---|---:|---:|---:|
| Male gender | 0.707 | 0.500–1.001 | 0.051 |
| Family PDD status: Yes | 2.329 | 1.455–3.727 | <0.001 |
| Age (per year) | 1.025 | 1.008–1.044 | 0.005 |

**Interpretation:**

- Family PDD status was positively associated with ASD screening positivity.
- Increasing age was associated with higher odds of positive screening classification in the fitted model.
- The association for male gender did not meet the conventional 0.05 significance threshold.

The model's apparent ROC-AUC was **0.624**, while its five-fold cross-validation ROC-AUC was **0.6137 ± 0.0595**.

The apparent Brier score was 0.1878, and the cross-validation mean Brier score was 0.1903 ± 0.0086.

### 2. Machine-Learning Model Comparison

Mean ROC-AUC across the outer cross-validation folds:

| Model | Mean ROC-AUC | Standard Deviation |
|---|---:|---:|
| Logistic Regression | 0.5976 | 0.0526 |
| Random Forest | 0.5263 | 0.0309 |
| SVM | 0.5633 | 0.0412 |
| Gradient Boosting | 0.5921 | 0.0376 |

Logistic Regression achieved the highest mean outer-fold ROC-AUC, followed closely by Gradient Boosting.

The results indicate limited discrimination across the evaluated models. Performance should therefore be interpreted cautiously.

### 3. Feature Importance

Permutation feature importance was used to investigate the contribution of individual predictors to model performance.

| Predictor | Mean Importance | Standard Deviation |
|---|---:|---:|
| Age | 0.04897 | 0.02723 |
| Family PDD status | 0.02203 | 0.01759 |
| Gender | 0.01012 | 0.03059 |

Age and family PDD status showed positive permutation importance in all five outer folds. Gender showed greater variability across folds.

### 4. Model Evaluation and Diagnostics

The statistical and machine-learning workflows incorporated multiple evaluation procedures, including:

- Regression diagnostics.
- Multicollinearity assessment.
- Residual and influence analysis.
- Cross-validation.
- Calibration assessment.
- Confusion-matrix evaluation.
- Majority-class baseline comparison.
- Sensitivity analyses.
- Permutation feature importance.

Detailed numerical outputs, diagnostic figures and additional results are available in the `results/` directory.

## Limitations

Several limitations should be considered when interpreting the findings:

1. **Screening outcome:** The dataset contains screening classifications rather than confirmed clinical diagnoses.
2. **Limited predictors:** The primary models included only age, gender and family PDD status.
3. **Sample size:** The eligible sample contained 683 records, including 184 screening-positive records.
4. **Limited discrimination:** The evaluated models demonstrated modest discrimination, with ROC-AUC values relatively close to 0.5.
5. **Internal validation:** Cross-validation was performed within the available dataset. Independent external validation was not conducted.
6. **Potential generalisability limitations:** Findings from this dataset may not generalise to other populations or clinical settings.
7. **Association versus causation:** Observational associations do not establish causal relationships.

Consequently, the findings should be interpreted as exploratory statistical and predictive analyses of adult screening data.

## Reproducibility and Execution

The project is organised into three Jupyter notebooks representing the main analytical stages.

### Notebook 1: Data Inspection

`notebooks/01_data_inspection.ipynb`

Examines the dataset structure, variable characteristics, data quality and analytical sample selection.

### Notebook 2: Multivariable Logistic Regression

`notebooks/02_multivariable_logistic_regression.ipynb`

Performs multivariable logistic regression, statistical diagnostics, cross-validation and sensitivity analyses.

### Notebook 3: Machine-Learning Model Comparison

`notebooks/03_machine_learning_model_comparison.ipynb`

Implements nested cross-validation, hyperparameter optimisation, model comparison, classification evaluation and feature-importance analysis.

### Installation

Clone the repository:

```bash
git clone https://github.com/Zoha-Basharat/AutismAI.git
cd AutismAI
```

Create and activate a virtual environment:

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open the notebooks in the following order:

1. `01_data_inspection.ipynb`
2. `02_multivariable_logistic_regression.ipynb`
3. `03_machine_learning_model_comparison.ipynb`

Run the notebooks sequentially to reproduce the analytical workflow.

**Note:** The notebooks use project-relative paths and may require the project root to be the working directory.

## Technologies and Libraries

The project uses Python and the following scientific computing and machine-learning libraries:

- Python
- Jupyter Notebook
- pandas
- NumPy
- statsmodels
- scikit-learn
- Matplotlib
- Seaborn

## Dataset Source and Attribution

This project uses the **Autism Screening Adult** dataset provided by the UCI Machine Learning Repository.

**Original citation:**

Thabtah, F. (2017). *Autism Screening Adult* [Dataset]. UCI Machine Learning Repository.

https://doi.org/10.24432/C5F019

**Dataset page:**

https://archive.ics.uci.edu/dataset/426/autism+screening+adult

**License:** Creative Commons Attribution 4.0 International (CC BY 4.0).

The dataset is used with attribution to the original source. Data cleaning, preprocessing, statistical analysis and machine-learning workflows were conducted as part of the AutismAI project.

## Author

**Zoha Basharat**

Research interests include computational biology, bioinformatics, statistical modelling and machine learning in biomedical research.

## Disclaimer

AutismAI is intended for academic, educational and research purposes only.

The models analyse ASD screening classifications and must not be interpreted as tools for diagnosing autism or making clinical decisions.

