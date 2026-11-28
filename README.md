# AI and ML practicals

Each `Que N` folder contains one Python solution. Run the commands below from this folder. The practicals were tested with Python 3.12.10. Questions 1–5 use the standard library. Install the requirements for Questions 6–16.

```powershell
python -m pip install -r requirements.txt
python "Que 1/Tic_Tac_Toe.py"
python "Que 6/que6.py"
```

If pyenv reports that no Python version is selected, run `pyenv versions` to find an installed version and `pyenv local <version>` to select it for this folder.

The datasets for Questions 6–13 are already in their question folders. After installing the dependencies, you can run every script offline. If you move or rename the workspace, update the absolute CSV paths in the scripts.

| Question | Logic to remember | Dataset or example input |
| --- | --- | --- |
| 1 | Tic-Tac-Toe with Minimax move scores | Play as X using positions 0–8 |
| 2 | A* with Manhattan and Euclidean heuristics | Enter grid coordinates or accept the defaults |
| 3 | Travelling Salesperson with DFS and BFS | Choose a starting city from A, B, C or D |
| 4 | Maze solving with BFS, DFS and A* | Enter the start and goal on the built-in maze |
| 5 | Map colouring with backtracking and MRV | Australian regions |
| 6 | Split the reviews. Fit TF-IDF on training text, then use logistic regression to classify sentiment. | `Que 6/IMDB Dataset.csv/IMDB Dataset.csv` |
| 7 | Count words. Fit Multinomial Naive Bayes and check the confusion matrix, accuracy, precision, recall and F1. | `Que 7/spam.csv` |
| 8 | Fill missing values, one-hot encode categories and fit a decision tree. Evaluate loan approvals with the confusion matrix and classification scores. | `Que 8/train.csv` · [Loan Eligibility Prediction](https://www.kaggle.com/competitions/loan-eligibility-prediction/data) |
| 9 | Fit a straight line from study hours to scores. Measure test error with MAE, MSE, RMSE and R². | `Que 9/student_scores.csv` · [Student scores](https://raw.githubusercontent.com/AdiPersonalWorks/Random/master/student_scores%20-%20student_scores.csv) |
| 10 | Scale the flow features and fit K-Means. Flag distances above the training 95th percentile and use labels to evaluate the results. | `Que 10/UNSW_NB15_training-set.csv` and `Que 10/UNSW_NB15_testing-set.csv` · [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) |
| 11 | Scale usage, assign each profile to its closest medoid and pick the most central customer in each cluster. Review cluster scores and profiles. | `Que 11/IndiaTelecomData.csv` · [Patrick Koomson, Indian Telco Dataset, CC BY 4.0](https://data.mendeley.com/datasets/px3dt72xdw/1) |
| 12 | Convert email word counts to TF-IDF. Train KNN and a linear SVM on the same split and compare spam F1. | `Que 12/emails/emails.csv` · [Kaggle email dataset](https://www.kaggle.com/datasets/balaka18/email-spam-classification-dataset-csv) |
| 13 | Scale income and spending score. Compare K-Means and a Gaussian mixture using five-fold validation and a test set. Rank segments by average spending score. | `Que 13/Mall_Customers.csv` · [Kaggle mall dataset](https://www.kaggle.com/datasets/shwetabh123/mall-customers) |
| 14 | Train Bagging and Random Forest on the same split. Compare their confusion matrices and macro scores. | Built-in scikit-learn Wine dataset |
| 15 | Fit AdaBoost, Gradient Boosting and XGBoost. Compare five-fold validation F1 and the held-out test scores. | Built-in scikit-learn Iris dataset |
| 16 | Count matching keywords or compare a question with FAQ examples using TF-IDF cosine similarity. Return the matching topic's answer. | Sample department FAQs in the script |

```powershell
python "Que 10/que10.py"
python "Que 12/que12.py"
python "Que 16/que16.py"
```

In Question 16, choose `keyword`, `intent`, or `both` when prompted. Press Enter to use both, then type a question or `bye` to exit.

## Verification

All 16 scripts compiled and passed the normal practical examples. The audit also found the following limits:

- Questions 4 and 9 expect valid inputs. The maze needs open, in-bounds cells, and study hours should be a non-negative number.
- Questions 6, 7, and 12 have repeated texts or identical feature rows across the training and test sets. Their scores include those repeats.
- Question 10's K-Means baseline flagged 2.8% of the labeled attacks at the current cutoff.
- Question 16 can match an unrelated question to the closest FAQ. Use the topics listed in the script when demonstrating it.
