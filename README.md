# AI and ML practicals

This repository contains 14 practicals. Run the scripts from the repository root so their dataset paths resolve. The examples were tested with Python 3.12.10.

```powershell
python -m pip install -r requirements.txt
python "Que 3/que3.py"
python "Que 8/que8.py"
python "Que 10/que10.py"
```

If pyenv reports that no Python version is selected, run `pyenv versions` to find an installed version and `pyenv local <version>` to select it for this folder.

## Practical list

| Question | Logic to remember | Dataset or example input |
| --- | --- | --- |
| 1 | Use Minimax to score legal Tic-Tac-Toe moves and choose the best one. | Play as X using positions 0â€“8 |
| 2 | Run A* with Manhattan and Euclidean heuristics. Compare path cost and explored nodes. | Enter grid coordinates or accept the defaults |
| 3 | Traverse an undirected graph. DFS uses recursion and BFS uses a queue. | Built-in graph starting at A |
| 4 | Pick the uncoloured region with the fewest valid colours and use backtracking. | Australian regions. Try three colours |
| 5 | Count words and train Multinomial Naive Bayes. Report the confusion matrix, accuracy, precision, recall, and F1. | `Que 5/spam.csv` |
| 6 | Fill missing values, one-hot encode categories, and train a decision tree to predict loan approval. | `Que 6/train.csv` |
| 7 | Fit a line from study hours to scores and report MAE, MSE, RMSE, and RÂ². | `Que 7/student_scores.csv` |
| 8 | Scale the four Iris measurements, fit three K-Means clusters, and compare the clusters with the species labels after fitting. | `Que 8/Iris.csv` |
| 9 | Convert email word counts to TF-IDF and compare KNN and a linear SVM. | `Que 9/emails/emails.csv` |
| 10 | Compare AdaBoost, Gradient Boosting, XGBoost, hard voting, and soft voting on the same Iris split. | `Que 8/Iris.csv` |
| 11 | Match college questions by keywords, TF-IDF intent similarity, or both. | Choose a mode, ask a question, then type `bye` to exit |
| 12 | Use Alpha-Beta pruning to find the optimal value of a two-player game tree. | Enter eight leaf values or press Enter for the defaults |
| 13 | Solve N-Queens by backtracking and by branch and bound. The bound checks whether enough future rows can still take a queen. | Four queens by default |
| 14 | Compare K-Means and Gaussian Mixture clustering with a test split and five-fold cross-validation. Use the best model to find the highest-spending segment. | `Que 14/Mall_Customers.csv` · [Kaggle dataset](https://www.kaggle.com/datasets/shwetabh123/mall-customers) |

`Iris.csv` contains the 150 Iris observations distributed with scikit-learn. The `species` column is used for classification in Question 10 and for comparison after clustering in Question 8.

The test sets in Questions 5 and 9 include some examples or feature rows that also occur in the training sets.
