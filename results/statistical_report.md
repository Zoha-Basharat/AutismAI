# AutismAI: Statistical Analysis Report

## 1. Project Overview and Research Objectives

### 1.1 Project Overview

AutismAI is a Python-based biomedical data analysis project using the UCI Adult Autism Screening dataset. The project applies statistical methods to examine demographic and familial factors associated with positive Autism Spectrum Disorder (ASD) screening classification among adults.

The analysis focuses on three explanatory variables:

- Age
- Gender
- Whether an immediate family member has a pervasive developmental disorder (PDD)

The primary statistical approach is multivariable logistic regression.

### 1.2 Research Objective

The primary objective is to investigate the associations between age, gender, family PDD status and positive ASD screening classification in the adult dataset.

### 1.3 Specific Objectives

1. Examine the distribution and characteristics of the selected study variables.
2. Estimate adjusted associations between age, gender, family PDD status and ASD screening positivity.
3. Assess relevant logistic regression diagnostics and model assumptions.
4. Evaluate model discrimination and calibration.
5. Examine the stability of regression estimates through sensitivity analyses.
6. Document the analytical workflow to support reproducibility.

### 1.4 Scope of the Analysis

This project examines statistical associations within a cross-sectional adult screening dataset. The outcome represents screening classification rather than a clinically confirmed ASD diagnosis.

The analysis is observational and does not establish causal relationships.

## 2. Dataset Description and Sample Selection

### 2.1 Dataset Description

The study used the UCI Adult Autism Screening dataset, which contains 704 screening records and 21 original attributes. The dataset includes demographic characteristics, familial information, screening questionnaire responses and the resulting ASD screening classification. 

The dataset is cross-sectional and represents screening information rather than longitudinal clinical follow-up.

### 2.2 Sample Selection

The original cleaned dataset contained 704 records. Age-based eligibility criteria were applied to identify records suitable for the adult analysis.

Participants were retained if their recorded age was between 18 and 100 years, inclusive, and their age value was non-missing.

The sample selection process was as follows:

| Sample selection stage | Number of records |
|---|---:|
| Original cleaned dataset | 704 |
| Records excluded | 21 |
| Final eligible sample | 683 |

The 21 excluded records comprised:

- 18 records with age below 18 years.
- 1 record with age above 100 years.
- 2 records with missing age.

The observed age range in the final analytical sample was 18–64 years.

### 2.3 Outcome Distribution

The dependent variable was ASD screening classification, recoded into a binary variable named `ASD_positive`.

| Screening classification | Coding | Number of records |
|---|---:|---:|
| Screening negative | 0 | 499 |
| Screening positive | 1 | 184 |
| **Total** | | **683** |

The final analytical sample comprised 683 records, including 499 screening-negative and 184 screening-positive records.

## 3. Data Preprocessing and Variable Definitions

### 3.1 Data Preprocessing

The cleaned dataset was imported into Python using the pandas library.

The following preprocessing steps were performed:

1. The age variable was converted to numeric format, with non-numeric values treated as missing.
2. Records were restricted to participants aged 18–100 years with non-missing age values.
3. The original screening classification variable (`Class/ASD`) was converted into a binary outcome variable named `ASD_positive`.
4. Screening-negative records were coded as 0, while screening-positive records were coded as 1.
5. Gender and family PDD categories were converted to consistent lowercase text formats.
6. The final regression dataset was prepared using age, gender and family PDD status as explanatory variables.

### 3.2 Variable Definitions

| Variable | Description | Type | Coding |
|---|---|---|---|
| `ASD_positive` | Binary ASD screening classification | Binary | 0 = NO; 1 = YES |
| `age` | Participant age in years | Continuous | Numeric |
| `gender` | Participant gender | Categorical | f = Female; m = Male |
| `austim` | Whether any immediate family member has a PDD | Categorical | no = No; yes = Yes |

### 3.3 Outcome and Predictor Variables

The dependent variable was `ASD_positive`.

The independent variables included:

- **Age:** Modelled as a continuous numerical variable.
- **Gender:** Modelled as a categorical variable, with female as the reference category.
- **Family PDD status:** Modelled as a categorical variable, with no as the reference category.

The original dataset variable `austim` was retained to represent whether an immediate family member had a pervasive developmental disorder (PDD). It was not redefined as confirmed family history of autism.

### 3.4 Variables Not Included in the Final Model

Country of residence (`contry_of_res`) was initially selected during variable preparation but was not included in the final multivariable logistic regression model.

The final model therefore contained three explanatory variables: age, gender and family PDD status.

## 4. Statistical Methods

### 4.1 Descriptive Analysis

Descriptive statistics were used to summarise the analytical sample and the selected study variables. Frequencies and percentages were calculated for categorical variables, while measures of central tendency and dispersion were used to describe age.

### 4.2 Multivariable Logistic Regression

Multivariable logistic regression was performed to investigate associations between age, gender, family PDD status and positive ASD screening classification.

The binary dependent variable was `ASD_positive`, where 1 represented positive screening classification and 0 represented negative screening classification.

The model included age, gender and family PDD status as explanatory variables.

The logistic regression model was specified as:

\[
\operatorname{logit}(P(Y=1)) =
\beta_0 + \beta_1(\text{Age}) +
\beta_2(\text{Gender}) +
\beta_3(\text{Family PDD})
\]

where \(P(Y=1)\) represents the probability of positive ASD screening classification.

### 4.3 Adjusted Odds Ratios and Confidence Intervals

Regression coefficients were exponentiated to obtain adjusted odds ratios (ORs).

The associations were reported using adjusted ORs, 95% confidence intervals (CIs) and p-values.

Female participants and participants reporting no immediate family member with PDD were used as the respective reference categories.

### 4.4 Robust Standard Errors

The final regression model was estimated using the Generalized Linear Model (GLM) framework with a binomial family and logit link function.

HC3 heteroscedasticity-consistent robust standard errors were applied to obtain robust standard errors, confidence intervals and statistical tests.

### 4.5 Multicollinearity Assessment

Variance Inflation Factors (VIFs) were calculated to assess potential multicollinearity among the explanatory variables.

### 4.6 Assessment of Linearity in the Logit

The Box–Tidwell approach was used to assess the linearity of the continuous age variable in the logit.

An interaction term between age and its natural logarithm was included in a separate assessment model.

### 4.7 Influential Observations and Residual Diagnostics

Influential observations were assessed using Cook's distance and leverage values.

Deviance residuals were examined to identify potentially unusual observations.

A deviance residuals-versus-fitted-probabilities plot was also generated for visual diagnostic assessment.

### 4.8 Model Discrimination and Calibration

Model discrimination was evaluated using the Receiver Operating Characteristic (ROC) curve and the Area Under the ROC Curve (ROC-AUC).

The Brier score was calculated to assess probabilistic prediction error, with lower values indicating better performance.

Calibration was examined by comparing mean predicted probabilities with observed proportions of positive screening classifications across quantile-based probability groups.

### 4.9 Internal Cross-Validation

Internal validation was conducted using stratified five-fold cross-validation.

A scikit-learn pipeline incorporating categorical one-hot encoding and logistic regression was evaluated using ROC-AUC and Brier score.

The pipeline used scikit-learn's default L2 regularisation. Consequently, its estimation procedure differed from the unpenalised statsmodels GLM used for the primary regression analysis.

### 4.10 Sensitivity Analyses

Two sensitivity analyses were conducted:

1. An analysis excluding five excess exact duplicate records, reducing the sample from 683 to 678.
2. An analysis excluding 13 observations exceeding the Cook's distance screening threshold, reducing the sample from 683 to 670.

The resulting regression estimates were compared with those from the primary model to assess the stability of the observed associations.

## 5. Multivariable Logistic Regression Results

### 5.1 Model Overview

A multivariable logistic regression model was fitted to examine associations between age, gender, family PDD status and positive ASD screening classification.

The analysis included 683 eligible records, comprising 499 screening-negative and 184 screening-positive participants.

The model was estimated using a binomial GLM with a logit link and HC3 robust standard errors.

### 5.2 Adjusted Regression Estimates

The adjusted odds ratios, 95% confidence intervals and p-values are presented below.

| Predictor | Adjusted OR | 95% CI | p-value |
|---|---:|---:|---:|
| Male vs female | 0.707 | 0.500–1.001 | 0.051 |
| Family PDD: Yes vs No | 2.329 | 1.455–3.727 | <0.001 |
| Age (per year) | 1.025 | 1.008–1.044 | 0.005 |

### 5.3 Interpretation of Regression Findings

**Age:** Age was positively associated with positive ASD screening classification (adjusted OR = 1.025, 95% CI: 1.008–1.044, p = 0.005). Each additional year of age was associated with approximately 2.54% higher adjusted odds of positive screening classification.

**Family PDD status:** Participants reporting an immediate family member with PDD had higher adjusted odds of positive screening classification than those reporting no immediate family member with PDD (adjusted OR = 2.329, 95% CI: 1.455–3.727, p < 0.001).

**Gender:** Male participants had lower estimated adjusted odds of positive screening classification than female participants (adjusted OR = 0.707, 95% CI: 0.500–1.001, p = 0.051). However, this association did not reach the conventional statistical significance threshold of 0.05.

### 5.4 Model Summary Statistics

| Statistic | Value |
|---|---:|
| Number of observations | 683 |
| Log-likelihood | −383.12 |
| Deviance | 766.24 |
| Cox–Snell pseudo-R² | 0.04251 |
| Covariance estimator | HC3 |

The model showed statistically significant improvement over the intercept-only model based on the likelihood-ratio test (p = 1.619 × 10⁻⁶). The Cox–Snell pseudo-R² of 0.04251 indicates relatively limited explanatory improvement.

### 5.5 Overall Findings

Age and family PDD status showed statistically significant positive associations with ASD screening positivity. Gender showed a borderline association that did not meet the conventional 0.05 significance threshold in the primary model.

These findings represent observational associations with screening classification and should not be interpreted as causal relationships or clinical diagnostic conclusions.

## 6. Model Diagnostics

### 6.1 Model Convergence

The primary logistic regression model successfully converged, indicating that the estimation procedure reached a solution.

### 6.2 Multicollinearity Assessment

Variance Inflation Factors (VIFs) were calculated to assess multicollinearity among the explanatory variables.

| Variable | VIF |
|---|---:|
| Age | 1.039 |
| Gender | 1.009 |
| Family PDD status | 1.047 |

All VIF values were close to 1, indicating no evidence of problematic multicollinearity among the included predictors.

### 6.3 Linearity of Age in the Logit

The Box–Tidwell approach was used to assess the linearity of age in the logit.

The age × ln(age) interaction term was not statistically significant (β = 0.0159, p = 0.770; 95% CI: −0.090 to 0.122).

This result provided no statistically significant evidence of departure from the assumed linear relationship between age and the logit of positive screening classification. However, a non-significant result does not establish that the assumption is definitively satisfied.

### 6.4 Influential Observations

Influential observations were assessed using Cook's distance and leverage.

| Diagnostic | Result |
|---|---:|
| Maximum Cook's distance | 0.0091 |
| Cook's distance screening threshold (4/n) | 0.0059 |
| Observations exceeding Cook's distance threshold | 13 |
| Maximum leverage | 0.0279 |
| Leverage screening threshold (2 × 4/n) | 0.0117 |
| Observations exceeding leverage threshold | 113 |

Thirteen observations exceeded the Cook's distance screening threshold, while 113 exceeded the leverage screening threshold.

These thresholds were used to flag observations for further investigation and were not treated as automatic exclusion criteria.

### 6.5 Deviance Residual Assessment

Deviance residuals were examined to identify potentially unusual observations.

| Residual diagnostic | Result |
|---|---:|
| Minimum deviance residual | −1.3921 |
| Maximum deviance residual | 1.8906 |
| Mean deviance residual | −0.1379 |
| Residuals above +2 | 0 |
| Residuals below −2 | 0 |
| Residuals beyond ±3 | 0 |

No extreme deviance residuals were identified using the ±3 threshold.

A deviance residuals-versus-fitted-probabilities plot was generated to visually examine the residual distribution. The plot showed two distinct curved bands corresponding to the binary outcome categories, which is an expected feature of deviance residuals in binary logistic regression. No extreme residual values were observed, consistent with the numerical assessment. The plot did not identify an obvious concentration of extreme residual observations.

### 6.6 Diagnostic Summary

The model converged successfully, and the VIF values did not indicate problematic multicollinearity. The Box–Tidwell assessment did not identify statistically significant evidence of nonlinearity in age.

Although some observations exceeded conventional Cook's distance and leverage screening thresholds, no extreme deviance residuals were identified. The flagged observations were subsequently examined through sensitivity analysis.

## 7. Model Performance and Cross-Validation

### 7.1 Apparent Predictive Performance

The predictive performance of the primary logistic regression model was evaluated using ROC-AUC and the Brier score.

| Performance metric | Value |
|---|---:|
| Apparent ROC-AUC | 0.6240 |
| Apparent Brier score | 0.1878 |

The ROC-AUC value indicated modest discrimination between screening-positive and screening-negative records. The Brier score quantified the prediction error of the estimated probabilities, with lower values indicating better performance.

### 7.2 Calibration Assessment

Calibration was assessed by comparing mean predicted probabilities with observed proportions of positive screening classifications across ten quantile-based probability groups.

| Mean predicted probability | Observed positive proportion |
|---:|---:|
| 0.1737 | 0.2073 |
| 0.1856 | 0.1270 |
| 0.2034 | 0.2000 |
| 0.2234 | 0.2264 |
| 0.2361 | 0.2262 |
| 0.2553 | 0.2812 |
| 0.2730 | 0.3226 |
| 0.3035 | 0.3016 |
| 0.3597 | 0.3088 |
| 0.4970 | 0.5072 |

The calibration plot showed generally reasonable agreement between predicted probabilities and observed proportions across the ten probability groups. However, some local deviations from the perfect-calibration reference line were observed, indicating that calibration was not uniform across all groups. These findings should be interpreted cautiously because the assessment was based on grouped predictions within the same dataset used for the apparent performance evaluation.

The calibration plot was saved as `calibration_plot.png` in the results directory.

### 7.3 Five-Fold Stratified Cross-Validation

Internal validation was performed using stratified five-fold cross-validation with a random state of 42.

The scikit-learn pipeline incorporated one-hot encoding for categorical predictors and logistic regression with default L2 regularisation.

The fold-level performance results were:

| Fold | ROC-AUC | Brier score |
|---:|---:|---:|
| 1 | 0.5628 | 0.1977 |
| 2 | 0.5286 | 0.2010 |
| 3 | 0.6315 | 0.1920 |
| 4 | 0.6557 | 0.1794 |
| 5 | 0.6900 | 0.1815 |

The mean cross-validation performance was:

| Metric | Mean | Standard deviation |
|---|---:|---:|
| ROC-AUC | 0.6137 | 0.0595 |
| Brier score | 0.1903 | 0.0086 |

### 7.4 Interpretation of Predictive Performance

The mean cross-validated ROC-AUC of 0.6137 indicated modest discrimination. Variation across the five folds suggested some variability in discrimination performance.

The cross-validated Brier score was relatively consistent across folds, although prediction error remained present.

The apparent and cross-validated performance estimates were broadly similar. However, cross-validation represented internal validation only and did not establish generalisability to independent populations.

### 7.5 Methodological Consideration

Consequently, the cross-validation results should be interpreted as internal validation of the regularised logistic regression pipeline rather than direct cross-validation of the exact primary GLM estimation procedure.

External validation would be required before making claims about predictive performance in other populations.

## 8. Sensitivity Analyses

Sensitivity analyses were conducted to examine whether the primary regression findings were affected by exact duplicate records or observations flagged by Cook's distance.

### 8.1 Analysis Excluding Exact Duplicate Records

Five excess exact duplicate records were identified among the 683 eligible observations when records were compared across the original 21 dataset attributes. A sensitivity analysis was therefore performed after excluding these five excess records, resulting in a sample of 678 observations.

| Predictor | Odds Ratio | 95% CI | p-value |
|---|---:|---:|---:|
| Male (vs female) | 0.6933 | 0.4892–0.9826 | 0.040 |
| Family PDD: Yes (vs No) | 2.2876 | 1.4256–3.6707 | <0.001 |
| Age (per year) | 1.0236 | 1.0057–1.0418 | 0.010 |

After excluding the five excess duplicate records, the associations for age and family PDD status remained statistically significant. The association between male gender and positive ASD screening classification became statistically significant (p = 0.040), whereas it was borderline in the primary analysis (p = 0.051).

### 8.2 Analysis Excluding Observations Flagged by Cook's Distance

A further sensitivity analysis excluded the 13 observations exceeding the Cook's distance screening threshold. This resulted in an analytical sample of 670 observations.

| Predictor | Odds Ratio | 95% CI | p-value |
|---|---:|---:|---:|
| Male (vs female) | 0.6301 | 0.4416–0.8991 | 0.011 |
| Family PDD: Yes (vs No) | 2.0609 | 1.2765–3.3271 | 0.003 |
| Age (per year) | 1.0219 | 1.0037–1.0404 | 0.018 |

All three predictors remained statistically significant in this sensitivity analysis. However, exclusion based on Cook's distance changes the analytical sample and may affect the estimated associations. Therefore, these results are considered supplementary and do not replace the primary analysis.

### 8.3 Overall Sensitivity Analysis Interpretation

The sensitivity analyses generally supported the direction of the associations observed in the primary model. Family PDD status and age remained statistically significant across both sensitivity analyses. The statistical significance of gender varied across analytical samples, indicating that this association was less robust than the associations for age and family PDD status.

The primary analysis was retained as the main model, while the sensitivity analyses were used to assess the stability of the findings under alternative sample definitions.

## 9. Scientific Interpretation

The multivariable logistic regression analysis identified age and family PDD status as statistically significant factors associated with positive ASD screening classification in the study sample.

Age was positively associated with screening positivity. The estimated odds ratio of 1.0254 indicates that each additional year of age was associated with approximately 2.5% higher odds of positive screening classification, after adjustment for gender and family PDD status.

Participants reporting an immediate family member with a PDD had approximately 2.33 times the odds of positive ASD screening classification compared with those reporting no such family member, after adjustment for age and gender. This association was statistically significant.

Gender showed a borderline association in the primary analysis. Male participants had lower estimated odds of positive screening classification than female participants (OR = 0.7073, p = 0.051). Because the p-value was slightly above the conventional 0.05 threshold, this finding should not be interpreted as statistically significant in the primary model.

The model demonstrated modest discriminatory performance, with an apparent ROC-AUC of 0.624 and a mean cross-validated ROC-AUC of 0.6137. These findings indicate limited ability to distinguish between screening-positive and screening-negative classifications using the selected predictors.

Importantly, the outcome represents an ASD screening classification rather than a confirmed clinical diagnosis. The observed associations should therefore be interpreted in the context of screening data and should not be considered evidence of causal relationships or clinical diagnostic effects.

## 10. Study Limitations

Several limitations should be considered when interpreting the findings of this analysis.

1. **Cross-sectional study design:** The dataset contains cross-sectional screening records. Therefore, temporal relationships and causal associations cannot be established.

2. **Screening-based outcome:** The outcome variable represents positive or negative ASD screening classification rather than a confirmed clinical diagnosis. The findings should not be generalized to clinically diagnosed autism without further validation.

3. **Limited predictor set:** The primary regression model included age, gender, and immediate family PDD status. Other potentially relevant demographic, behavioural, clinical, and environmental factors were not included in this model.

4. **Modest discriminatory performance:** The model demonstrated limited discrimination, with an apparent ROC-AUC of 0.624 and a mean cross-validated ROC-AUC of 0.6137. Its predictive performance should therefore be interpreted cautiously.

5. **Internal validation only:** Cross-validation was performed within the available dataset. No independent external dataset was used to evaluate model generalizability.

6. **Duplicate records:** Five excess exact duplicate records were identified across the original 21 dataset attributes. Although a sensitivity analysis excluding these records was conducted, the dataset did not contain a participant identifier to establish whether identical records represented the same individuals or different individuals with identical recorded characteristics.

7. **Influential observations:** Some observations exceeded conventional Cook's distance and leverage screening thresholds. Although a sensitivity analysis excluding Cook's distance-flagged observations was performed, such exclusions may change the estimated associations and should not be interpreted as evidence that the observations were invalid.

8. **Model specification:** The analysis assumed a linear relationship between age and the logit of screening positivity. The Box–Tidwell assessment did not identify statistically significant evidence of nonlinearity, but this does not rule out all possible departures from the assumed functional form.

9. **Differences in estimation procedures:** The primary regression model used a statsmodels binomial GLM with HC3 robust standard errors, whereas cross-validation used scikit-learn logistic regression with default L2 regularisation. Consequently, the cross-validation results assess a related but not identical estimation procedure.

These limitations should be considered when interpreting the estimated associations and the model's predictive performance.

## 11. Reproducibility and Software Environment

The analysis was conducted using Python in a documented project environment. Data inspection, preprocessing, statistical modelling, diagnostic assessment, sensitivity analyses, and machine-learning evaluation were organized into three Jupyter notebooks.

The analytical workflow was divided as follows:

- `01_data_inspection.ipynb`: Initial dataset inspection, data quality assessment, and preprocessing.
- `02_multivariable_logistic_regression.ipynb`: Multivariable logistic regression, model diagnostics, sensitivity analyses, and internal cross-validation.
- `03_machine_learning_model_comparison.ipynb`: Initial machine-learning comparisons, nested cross-validation, hyperparameter optimisation, classification threshold analysis, coefficient interpretation, and permutation feature importance.

The cleaned dataset was stored at:

`data/Autism-Adult-Data_Cleaned.csv`

The principal statistical outputs and diagnostic visualisations were saved in the `results/` directory, including:

- `multivariable_logistic_regression_results.csv`
- `cross_validation_results.csv`
- `model_performance_summary.csv`
- `regression_data_dictionary.csv`
- `analysis_sample_summary.csv`
- `model_diagnostics_summary.csv`
- `calibration_plot.png`
- `deviance_residuals_plot.png`

Machine-learning outputs included:

- `ml_nested_cv_results.csv`
- `ml_nested_cv_classification_metrics.csv`
- `ml_nested_cv_confusion_matrices.csv`
- `ml_nested_cv_threshold_analysis.csv`
- `ml_matched_baseline_comparison.csv`
- `ml_final_consolidated_comparison.csv`
- `ml_logistic_regression_coefficients.csv`
- `ml_permutation_importance_summary.csv`
- `ml_permutation_importance_by_fold.csv`

The project also included reusable Python modules in the `src/` directory, a `requirements.txt` file documenting package dependencies, and a `README.md` describing the project and its execution workflow.

The Python environment used for this project was Python 3.14.11. Statistical modelling was conducted using statsmodels, while scikit-learn was used for machine-learning pipelines, cross-validation, and model evaluation. The notebooks and saved outputs provide the computational record supporting the reported findings.

## 12. Conclusion

This study examined the association of age, gender, and immediate family PDD status with positive ASD screening classification using multivariable logistic regression.

Age and immediate family PDD status were significantly associated with screening positivity after adjustment for the other included predictors. Gender showed a borderline association in the primary analysis. Sensitivity analyses generally supported the direction of the observed associations, although the statistical significance of gender varied across analytical samples.

The model demonstrated modest discriminatory performance under internal cross-validation. These findings suggest that the selected demographic and family-related variables provide limited information for distinguishing positive and negative ASD screening classifications.

Overall, the results should be interpreted as statistical associations within a cross-sectional screening dataset, rather than evidence of causation or a validated clinical diagnostic model. Independent validation using clinically characterized datasets and additional relevant predictors would be required before considering broader clinical or predictive applications.

# Machine Learning Model Development, Evaluation and Interpretation

## 1. Dataset Preparation and Predictor Selection

The cleaned Adult Autism Screening dataset initially contained 704 observations. Following eligibility filtering, participants aged 18–100 years were retained, resulting in an analytical dataset of 683 observations. The outcome variable, `Class/ASD`, was encoded as a binary variable (`ASD_positive`), with 0 representing screening-negative and 1 representing screening-positive classifications.

The final dataset contained 499 screening-negative observations (73.1%) and 184 screening-positive observations (26.9%).

Three predictors were selected for model development: age, gender and immediate family history of pervasive developmental disorder (PDD), represented by the `austim` variable. Age was standardised using StandardScaler, while gender and family history were encoded using one-hot encoding. Both preprocessing operations were incorporated into the machine-learning pipelines to prevent information leakage during cross-validation.

Questionnaire-derived variables and other potentially outcome-related fields were excluded from the predictor set to avoid direct or indirect target leakage.

## 2. Machine-Learning Model Development

Four supervised classification algorithms were evaluated:

1. Logistic Regression
2. Random Forest
3. Support Vector Machine (SVM)
4. Gradient Boosting

The initial SVM configuration used a radial basis function (RBF) kernel. During hyperparameter optimisation, both linear and RBF kernels were evaluated.

Initial model comparison was conducted using stratified five-fold cross-validation. Subsequently, nested stratified cross-validation was implemented to perform hyperparameter optimisation while obtaining an internal estimate of predictive performance.

The outer cross-validation procedure consisted of five stratified folds, while the inner cross-validation procedure used three stratified folds. ROC-AUC was selected as the hyperparameter optimisation metric.

The hyperparameter search spaces comprised 10 configurations for Logistic Regression, 36 for Random Forest, 16 for SVM and 18 for Gradient Boosting, resulting in 80 candidate configurations across the four algorithms.

Within each outer training fold, GridSearchCV identified the optimal hyperparameter configuration using the inner cross-validation procedure. The selected estimator was then refitted on the complete outer training partition and evaluated on the corresponding held-out test partition.

This procedure ensured that hyperparameter selection was performed exclusively within the outer training data, preventing the outer test partition from influencing model optimisation.

Out-of-fold probability predictions were generated for all 683 observations, with each observation receiving a prediction from a model that had not been trained on that observation.

## 3. Nested Cross-Validation Performance

The nested cross-validation results demonstrated relatively weak discriminatory performance across all four algorithms.

| Model | Mean ROC-AUC | SD | Pooled OOF ROC-AUC |
|---|---:|---:|---:|
| Logistic Regression | 0.5976 | 0.0526 | 0.5653 |
| Random Forest | 0.5263 | 0.0309 | 0.5245 |
| Support Vector Machine | 0.5633 | 0.0412 | 0.5541 |
| Gradient Boosting | 0.5921 | 0.0376 | 0.5783 |

Logistic Regression achieved the highest mean outer-fold ROC-AUC (0.5976), whereas Gradient Boosting demonstrated the highest pooled out-of-fold ROC-AUC (0.5783). Random Forest exhibited the weakest discrimination, with a pooled ROC-AUC of 0.5245.

The differences between mean fold-level and pooled out-of-fold ROC-AUC values reflect the different aggregation approaches used to summarise performance.

Overall, none of the evaluated algorithms achieved strong discriminatory performance.

## 4. Classification Performance at the Default Threshold

Classification metrics were calculated using a probability threshold of 0.50. Observations with predicted probabilities equal to or greater than 0.50 were classified as screening-positive, while those below 0.50 were classified as screening-negative.

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.6706 | 0.3186 | 0.1957 | 0.2424 |
| Random Forest | 0.6750 | 0.3061 | 0.1630 | 0.2128 |
| SVM | 0.7321 | 0.6667 | 0.0109 | 0.0214 |
| Gradient Boosting | 0.7306 | 0.5000 | 0.0217 | 0.0417 |

Logistic Regression achieved the highest recall (19.57%) and F1-score (0.2424), indicating comparatively better identification of screening-positive observations at the default classification threshold.

Although SVM achieved the highest accuracy (73.21%) and precision (66.67%), its recall was only 1.09%. Similarly, Gradient Boosting demonstrated a recall of 2.17%, indicating that both algorithms classified very few screening-positive observations as positive.

### 4.1 Confusion Matrix Analysis

The confusion matrices provided additional insight into the classification behaviour of the evaluated algorithms.

| Model | True Negative | False Positive | False Negative | True Positive |
|---|---:|---:|---:|---:|
| Logistic Regression | 422 | 77 | 148 | 36 |
| Random Forest | 431 | 68 | 154 | 30 |
| SVM | 498 | 1 | 182 | 2 |
| Gradient Boosting | 495 | 4 | 180 | 4 |

Logistic Regression correctly identified 36 screening-positive observations, representing the highest number of true-positive classifications among the evaluated models. Nevertheless, it failed to identify 148 screening-positive observations.

The SVM and Gradient Boosting models demonstrated high specificity but substantially lower sensitivity, primarily because they classified most observations as screening-negative at the default threshold.

Therefore, accuracy alone does not adequately describe model performance in this imbalanced dataset. Recall and F1-score provide additional information about the models' ability to identify screening-positive observations. Among the evaluated models, Logistic Regression demonstrated the strongest positive-class identification performance at the default threshold.

## 5. Comparison with the Majority-Class Baseline

A majority-class baseline was evaluated using the same outer five-fold cross-validation splits. The DummyClassifier was configured with the `most_frequent` strategy, predicting the majority outcome class in each training partition.

The pooled baseline results were:

| Metric | Majority-Class Baseline |
|---|---:|
| ROC-AUC | 0.5000 |
| Accuracy | 0.7306 |
| Precision | 0.0000 |
| Recall | 0.0000 |
| F1-score | 0.0000 |

The corresponding confusion matrix consisted of 499 true negatives, zero false positives, 184 false negatives and zero true positives.

The baseline achieved an accuracy of 73.06% by classifying every observation as screening-negative. Consequently, it failed to identify any screening-positive observations.

Compared with this baseline, the tuned algorithms achieved ROC-AUC values between 0.5245 and 0.5783. Logistic Regression demonstrated improved identification of screening-positive observations, although its overall accuracy was lower than the baseline.

The comparison indicates that accuracy alone is insufficient for evaluating model performance in this imbalanced dataset.

## 6. Classification Threshold Analysis

An exploratory threshold analysis was performed using the pooled out-of-fold probabilities at thresholds of 0.10, 0.20, 0.30, 0.40 and 0.50.

For Logistic Regression, reducing the threshold from 0.50 to 0.30 increased recall from 19.57% to 60.33%, while specificity decreased from 84.57% to 48.70%.

At a threshold of 0.20, recall increased further to 90.22%, accompanied by a reduction in specificity to 11.62%.

At the lowest evaluated threshold (0.10), recall reached 100%, but specificity decreased to zero, indicating that all observations were classified as screening-positive.

Random Forest also demonstrated increased recall at lower thresholds. At a threshold of 0.30, recall was 44.02% and specificity was 59.72%.

SVM and Gradient Boosting exhibited substantial reductions in recall as the threshold increased. At a threshold of 0.30, their respective recall values were 24.46% and 24.46%.

These findings demonstrate the trade-off between sensitivity and specificity. However, the threshold analysis was exploratory, and the evaluated thresholds were not independently validated. Therefore, no threshold should be presented as an established optimal operating point.

## 7. Logistic Regression Coefficient Analysis

To investigate predictor associations, an additional Logistic Regression model was fitted using the complete eligible dataset and the most frequently selected configuration for Logistic Regression, with C = 100 and no class weighting.

The fitted model produced the following coefficients and odds ratios:

| Predictor | Coefficient | Odds Ratio |
|---|---:|---:|
| Age (standardised) | 0.2417 | 1.2734 |
| Male gender | -0.3463 | 0.7073 |
| Immediate family PDD history | 0.8447 | 2.3274 |

Age demonstrated a positive coefficient, with an odds ratio of 1.2734. This indicates that a one-standard-deviation increase in age was associated with approximately 27.3% higher model-predicted odds of screening positivity, conditional on the other predictors.

Male gender demonstrated a negative coefficient, with an odds ratio of 0.7073, indicating approximately 29.3% lower model-predicted odds relative to female participants.

Immediate family PDD history demonstrated the largest positive coefficient, with an odds ratio of 2.3274. Participants reporting immediate family PDD history had approximately 2.33 times the model-predicted odds of screening positivity compared with participants reporting no such history.

These coefficients describe associations learned by the fitted model and should not be interpreted as causal effects or independently validated estimates.

## 8. Permutation Feature Importance

Permutation feature importance was calculated for Logistic Regression using the held-out test partition of each outer cross-validation fold. Each predictor was independently permuted 30 times, and the resulting decrease in ROC-AUC was recorded.

The aggregated results were:

| Feature | Mean Importance | SD Across Folds | Positive Folds |
|---|---:|---:|---:|
| Age | 0.04897 | 0.02723 | 5/5 |
| Immediate family PDD history | 0.02203 | 0.01759 | 5/5 |
| Gender | 0.01012 | 0.03059 | 3/5 |

Age demonstrated the highest mean permutation importance and consistently positive importance across all five outer folds.

Immediate family PDD history exhibited the second-highest mean importance and also demonstrated positive importance in all five folds.

Gender showed the lowest mean importance and greater variability across folds, with positive importance observed in three of the five folds.

These findings suggest that age and immediate family PDD history contributed more consistently to the model's out-of-fold discriminatory performance than gender.

Permutation importance measures predictive contribution rather than causal importance and may be influenced by relationships among predictors and sampling variability.

## 9. Overall Interpretation

The nested cross-validation analysis demonstrated limited predictive discrimination across the four evaluated machine-learning algorithms.

Gradient Boosting achieved the highest pooled ROC-AUC (0.5783), while Logistic Regression demonstrated the highest mean outer-fold ROC-AUC (0.5976), recall (19.57%) and F1-score (0.2424) at the default classification threshold.

Random Forest demonstrated the greatest consistency in complete hyperparameter selection, with the same configuration selected in four of five outer folds. However, this stability did not translate into superior predictive performance.

The matched majority-class baseline further demonstrated that the relatively high accuracy of SVM and Gradient Boosting was largely associated with their tendency to classify observations as screening-negative.

Coefficient analysis and permutation feature importance identified age and immediate family PDD history as the more consistently contributing predictors in the Logistic Regression model.

Collectively, these findings suggest that the selected demographic and family-history predictors provide limited discriminatory information for classifying ASD screening status in this dataset.

## 10. Limitations

Several limitations should be considered when interpreting these findings.

First, the analysis was based on a relatively small dataset of 683 eligible observations, with 184 screening-positive participants. This sample size may limit the stability and generalisability of model estimates.

Second, the predictor set was restricted to age, gender and immediate family PDD history. Other potentially relevant clinical, behavioural and demographic information was not incorporated into the final models.

Third, the outcome represented ASD screening classification rather than a confirmed clinical diagnosis. Therefore, the findings should not be interpreted as evidence of diagnostic performance.

Fourth, although nested cross-validation provided an internal evaluation framework, no independent external validation dataset was available.

Fifth, threshold optimisation was exploratory and was not conducted using an independently held-out validation population.

Finally, the coefficient and permutation-importance analyses were performed to explore predictor contributions and should not be interpreted as establishing causal relationships.

## 11. Conclusion

The comparative machine-learning analysis demonstrated weak discrimination for all four evaluated algorithms. Logistic Regression provided the highest mean outer-fold ROC-AUC and the best positive-case identification at the default threshold, whereas Gradient Boosting achieved the highest pooled out-of-fold ROC-AUC.

Age and immediate family PDD history emerged as the more consistently contributing predictors in the Logistic Regression model.

However, the limited predictive performance and absence of external validation indicate that the evaluated models should be regarded as exploratory classifiers of ASD screening status rather than clinically validated diagnostic or screening instruments.