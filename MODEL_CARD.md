# Model Card
***Fintan McCamley*** | 23385751 | 27/11/26

## Decision Tree
| Hyperparameter | Value |
|-|-|
| max_depth | 5 |
| criterion | entropy |

## Intended Use
This model is intended to be used to predict the depression status of an individual be accurately classified from their social media habits. 

This model in its current state should not be used in production as it was trained on a small synthetic dataset.

Any preditioncs made by this model are not a substitute for a medical diagnosis of any medical conditions with symptoms of anxiety, stress or depression

## Factors and limitations
Decision is only influenced by daily social media hours, stress level, anxiety level and sleep hours.

Features such as age, gender, platform usage, physical activity, etc do not contribute to the final decision.

Model holds up very well for alternate environments.

Due to age and gender not being a contributor to the decisions, the model is limited for scenarios where comparing depression rate amongst age and gender is desired.

## Data
### Source
[Social_Media_Impact_on_Mental Health](https://www.kaggle.com/datasets/sunil123kumar/social-media-impact-on-mental-health) by Sunil Kumar on https://www.kaggle.com/. 1200 synthetic examples, 13 features.

### Licence and Terms

[Link to Licence](https://www.mit.edu/~amini/LICENSE.md)

The findings of this project are not a substitute for a medical diagnosis of any medical conditions with
symptoms of anxiety, stress or depression; they are predications based on a finite dataset. 

Dataset published on Kaggle ([Terms](https://www.kaggle.com/terms), [Privacy](https://www.kaggle.com/privacy)) by user “Sunil Kumar”.

### Training Data
840 stratified examples. 5 stratified validation folds.

### Evaluation Data
360 stratified examples

## Metrics
- `Precision`: % correct positives
- `Recall`: % found positives
- `F1`: harmonic mean of precision and recall

`Accuracy` is not a meaningful metric for this model due to the imbalanced proportion of positive target values in the dataset.

`Confusion Matrix` must be studied for clear understanding of the results. Divide `TP` by the bottom row total for `precision`. Divide `TP` by the right column for `recall`.

## Recommendation
Test on real examples before deploying.
Monitor performance, bias and drift on production data. Ensure high performance is maintained, otherwise retire the model or retrain on human data.