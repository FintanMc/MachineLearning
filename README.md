# Machine Learning Portfolio
### Fintan McCamley | 23385751

# Problem
Can the depression status of an individual be accurately classified from their social media habits.

# Brief Overview of Findings
- Highly imbalanced dataset, minimum accuracy for a model is 97% rendering it a meaningless metric
- Because of the imbalance, a larger (stratified) test size was used to give more positive examples to reference during testing.
- Also because of the imbalance, models such as KNN and Random Forest can be immediately recognised as low performing by definition.
- Upon checking feature importance, it was found that only 4 out of the 15 features had any contribution to the result. With this information, I selected only those features and found a great increase in performance in KNN and Random Forest.
- Deep Learning does not seem to be effective for this probelem due to the small dataset size and high imbalance.

- Winner: Decision Tree or Gradient boosting.
  - They both tie at 97% f1 for the given environment
  - Testing other environments yielded slightly better results for gradient boosting
  - Decision tree performs best with a depth of 5, gradient boosting performs best with a depth of 1. 
  - Decision tree is a more simple model and yields almost identical results to gradient boosting with different optimised hyperparameters.
  - The choice of winner will depend on the use case as they both have pros and cons.

# Table of Contents

- **Notebooks**
  1. [**Dataset Audit**](./notebooks/dataset_audit.ipynb)
  2. [**Preprocessing and Baseline**](./notebooks/preprocessing.ipynb)
  3. [**Model Evaluation**](./notebooks/models.ipynb)

- **[Environment Variables](.env)**

- **[Data Source](./data/README.md)**

- **[Reusble python scripts](/src/)**

- **[Model Card](MODEL_CARD.md)**

# Assistance Declaration
Generative AI models such as **Google Gemini** and **Github Copilot** were used while creating this portfolio for the following reasons:

- Explaining Machine Learning concepts
- Explaining the scikitlearn and pandas python libraries
- Explaining python errors

Any code written by AI tools was studied and rewritten by myself to ensure that I learn the machine learning process effectively.

No markdown or notes were written using AI tools.

External packages used are listed under [requirements.txt](requirements.txt)

# Get Started

## 1. Start a virtual environment

Open a terminal in the root directory and run the following

```powershell
python -m venv FMC_ML_Portfolio
```
### or
```powershell
uv venv
```

## 2. Install dependancies

```powershell
pip install -r requirements.txt
```
### or
```powershell
uv pip install -r requirements.txt
```

## 3. [**Open the first Notebook**](./notebooks/dataset_audit.ipynb)
Use **jupyter notebook** however you find convenient.

### Terminal
```powershell
jupyter notebook
```
or through **VS Code**, or any other method.

It is recommended to run all cells before reading.

# Reproducabililty
Environment variables are stored in [.env](.env)

### You may change...
These variables can be changed to test the limitations of the models.
```powershell
Random_State=42 # Random seed for model evaluation
Test_Size=0.30 # Proportion of dataset to hold for testing
```

**N.B.** Restart the python kernal upon any changes to environment variables
