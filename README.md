\# Credit Card Fraud Detection using Machine Learning and FastAPI



\## 1. Project Overview



Credit card fraud is a major challenge in the financial industry. Every day, financial institutions process thousands of transactions, and some of these transactions may be unauthorized or fraudulent.



Manually identifying fraudulent transactions is difficult because of the large volume of transactions and the fact that fraudulent transactions represent only a very small percentage of all transactions.



This project uses \*\*Machine Learning to identify potentially fraudulent credit card transactions\*\*.



A Random Forest classification model is trained on historical transaction data to estimate the probability that a transaction is fraudulent.



The trained model is then integrated with a \*\*FastAPI backend\*\*, allowing other applications to send transaction details through an HTTP API and receive fraud predictions.



\### Main objectives



\- Explore and understand credit card transaction data.

\- Perform data cleaning and preprocessing.

\- Handle the highly imbalanced nature of fraud detection data.

\- Train and compare multiple machine learning algorithms.

\- Select an appropriate classification model.

\- Optimize the classification threshold.

\- Evaluate the final model using appropriate performance metrics.

\- Save the trained model for future predictions.

\- Build a REST API using FastAPI.

\- Verify that predictions are consistent between Python and the API.



\---



\## 2. Technologies Used



| Technology | Purpose |

|---|---|

| Python | Main programming language |

| JupyterLab | Data analysis and model development |

| Pandas | Data manipulation and analysis |

| NumPy | Numerical operations |

| Matplotlib / Seaborn | Data visualization |

| Scikit-learn | Machine learning algorithms and evaluation |

| Joblib | Saving and loading trained models |

| FastAPI | Building the prediction API |

| Uvicorn | Running the FastAPI application |

| Pydantic | Request data validation |

| Git and GitHub | Version control and project hosting |



\---



\## 3. Dataset Description



The project uses the \*\*Credit Card Fraud Detection dataset\*\*, originally made available through Kaggle.



The dataset contains anonymized credit card transactions made by European cardholders.



The original dataset contains:



\- 284,807 transactions.

\- 492 fraudulent transactions.

\- 30 input features and one target variable.



\### Dataset features



The dataset contains the following columns:



| Feature | Description |

|---|---|

| Time | Seconds elapsed between a transaction and the first transaction in the dataset |

| V1–V28 | Anonymized numerical features obtained using PCA transformation |

| Amount | Transaction amount |

| Class | Target variable indicating whether a transaction is fraudulent |



\### Target variable



The `Class` column represents the transaction category:



\- `0` – Legitimate transaction

\- `1` – Fraudulent transaction



\### Class imbalance



One of the biggest challenges in this dataset is class imbalance.



Fraudulent transactions represent a very small proportion of the complete dataset.



This means a model could achieve very high accuracy simply by predicting most transactions as legitimate, while still failing to identify fraud.



Therefore, accuracy alone is not sufficient to evaluate this project.



\---



\## 4. Data Cleaning and Exploratory Data Analysis



Before training the models, exploratory data analysis and data cleaning were performed.



The following steps were completed:



1\. Loaded the dataset using Pandas.

2\. Inspected the dataset structure and feature distributions.

3\. Checked for missing values.

4\. Identified duplicate records.

5\. Removed duplicate records.

6\. Examined the distribution of legitimate and fraudulent transactions.

7\. Compared transaction amounts across the two classes.



\### Data cleaning results



\- Missing values found: 0

\- Duplicate records identified: 1,081

\- Duplicate records removed: 1,081

\- Records remaining: 283,726



The dataset was then used for model development.



\### Feature scaling



StandardScaler was applied to the `Time` and `Amount` features for the Logistic Regression experiment.



Scaling was not applied to the Decision Tree and Random Forest experiments because tree-based models generally do not require feature scaling.



The Random Forest model used in the final API was trained using the original, unscaled feature values.



\---



\## 5. Machine Learning Model Development



Three classification algorithms were implemented and evaluated.



\### 5.1 Logistic Regression



Logistic Regression was used as an initial classification model.



It estimates the probability that a transaction belongs to a particular class.



Although it achieved high fraud recall, it generated a large number of false positives.



\### 5.2 Decision Tree Classifier



A Decision Tree learns decision rules by splitting the dataset based on feature values.



It can capture nonlinear relationships and does not require feature scaling.



It performed better than Logistic Regression in terms of balancing fraud precision and recall.



\### 5.3 Random Forest Classifier



Random Forest is an ensemble learning algorithm that combines multiple decision trees.



Each tree makes a prediction, and the ensemble combines these predictions to produce the final result.



Advantages include:



\- Ability to capture complex nonlinear patterns.

\- Reduced overfitting compared with relying on a single decision tree.

\- No requirement for feature scaling.

\- Ability to estimate class probabilities.

\- Feature importance analysis.



Random Forest achieved the strongest overall balance among the three models tested and was selected for the final implementation.



\---



\## 6. Model Evaluation and Comparison



Because the dataset is highly imbalanced, the models were evaluated using:



\- Precision

\- Recall

\- F1-score

\- Accuracy

\- Confusion Matrix



\### Initial model comparison



The following results were obtained during model comparison:



| Model | Fraud Precision | Fraud Recall | Fraud F1-score | Accuracy |

|---|---:|---:|---:|---:|

| Logistic Regression | 0.06 | 0.87 | 0.11 | 0.98 |

| Decision Tree | 0.14 | 0.80 | 0.24 | 0.99 |

| Random Forest | 0.81 | 0.77 | 0.79 | 1.00 |



Random Forest provided a much better balance between precision and recall.



\*\*Why are these metrics important?\*\*



\- Precision measures how many transactions predicted as fraudulent were actually fraudulent.

\- Recall measures how many actual fraudulent transactions the model successfully identified.

\- F1-score is the harmonic mean of precision and recall.

\- Accuracy measures the proportion of all correctly classified transactions.



In fraud detection, recall is important because missing fraudulent transactions can have financial consequences. However, precision also matters because too many false alarms can inconvenience legitimate customers and increase investigation costs.



\---



\## 7. Classification Threshold Optimization



A classification model can estimate the probability that a transaction belongs to the fraudulent class.



By default, a binary classifier commonly uses a threshold of 0.5.



However, the default threshold is not necessarily the best choice for an imbalanced fraud detection problem.



This project uses a tuned classification threshold to improve the balance between precision and recall.



\### Threshold tuning process



1\. The training data was divided into training and validation subsets.

2\. The Random Forest model was trained on the training subset.

3\. Fraud probabilities were generated for the validation subset.

4\. Different classification thresholds were evaluated.

5\. A threshold was selected based on validation precision and recall.



\### Selected threshold



\*\*0.7875052007576813\*\*



The final prediction rule is:



\- If fraud probability is greater than or equal to the threshold, classify the transaction as fraudulent.

\- Otherwise, classify it as legitimate.



This threshold was selected using validation data, not the final test set.



\---



\## 8. Final Random Forest Performance



After threshold optimization, the final model was evaluated on the held-out test dataset.



\### Final evaluation results



| Metric | Result |

|---|---:|

| Fraud Precision | 0.8933 |

| Fraud Recall | 0.7053 |

| Fraud F1-score | 0.7882 |

| Accuracy | 0.9994 |

| Average Precision | 0.782302 |

| Classification Threshold | 0.7875052007576813 |



\### Confusion Matrix



| | Predicted Legitimate | Predicted Fraudulent |

|---|---:|---:|

| Actual Legitimate | 56,643 | 8 |

| Actual Fraudulent | 28 | 67 |



\### Interpretation



\- 67 fraudulent transactions were correctly identified.

\- 28 fraudulent transactions were missed.

\- 8 legitimate transactions were incorrectly flagged as fraudulent.

\- 56,643 legitimate transactions were correctly classified.



The model achieved high precision, meaning that most transactions flagged as fraudulent were actually fraudulent in this test set.



However, it missed some fraudulent transactions, which is reflected in its recall.



These results demonstrate why both precision and recall are important in fraud detection.



\---



\## 9. Model Persistence



After training and evaluating the final model, the trained model and selected classification threshold were saved using Joblib.



The following files are stored in the `models/` directory:



```text

models/

├── random\_forest.pkl

└── threshold.pkl

```



\- `random\_forest.pkl` contains the trained Random Forest model.

\- `threshold.pkl` contains the selected classification threshold.



Saving these files allows the application to load the trained model and make predictions without retraining it every time.



\---



\## 10. Project Architecture



The project separates machine learning development, prediction logic, and API communication.



```text

Client Application

&#x20;      |

&#x20;      | HTTP POST Request

&#x20;      v

&#x20;  FastAPI Backend

&#x20;      |

&#x20;      v

&#x20;Input Validation

&#x20;    (Pydantic)

&#x20;      |

&#x20;      v

&#x20;Feature Validation

&#x20;      |

&#x20;      v

&#x20;Prediction Module

&#x20;  (predict.py)

&#x20;      |

&#x20;      v

&#x20;Random Forest Model

&#x20;      |

&#x20;      v

&#x20;Fraud Probability

&#x20;      |

&#x20;      v

&#x20;Threshold Comparison

&#x20;      |

&#x20;      v

&#x20;Prediction Result

&#x20;      |

&#x20;      v

&#x20;  JSON Response

&#x20;      |

&#x20;      v

&#x20;Client Application

```



\### How the application works



1\. A client sends transaction features to the `/predict` endpoint.

2\. FastAPI receives the HTTP request.

3\. Pydantic validates the request structure and data types.

4\. The application checks whether all 30 expected features are present.

5\. The features are arranged in the expected order.

6\. The prediction module converts the transaction into a Pandas DataFrame.

7\. The saved Random Forest model calculates the fraud probability.

8\. The probability is compared against the saved threshold.

9\. The API returns the prediction and fraud probability as JSON.



\---



\## 11. FastAPI Implementation



FastAPI provides an interface through which other applications can communicate with the trained machine learning model.



\### Available endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Checks whether the API is running |

| POST | `/predict` | Predicts whether a transaction is fraudulent |



\### Example API request



The `/predict` endpoint expects a JSON request containing all 30 transaction features inside a `features` object.



```json

{

&#x20; "features": {

&#x20;   "Time": 406,

&#x20;   "V1": -1.359807,

&#x20;   "V2": -0.072781,

&#x20;   "V3": 2.536347,

&#x20;   "V4": 1.378155,

&#x20;   "V5": -0.338321,

&#x20;   "V6": 0.462388,

&#x20;   "V7": 0.239599,

&#x20;   "V8": 0.098698,

&#x20;   "V9": 0.363787,

&#x20;   "V10": 0.090794,

&#x20;   "V11": -0.551600,

&#x20;   "V12": -0.617801,

&#x20;   "V13": -0.991390,

&#x20;   "V14": -0.311169,

&#x20;   "V15": 1.468177,

&#x20;   "V16": -0.470401,

&#x20;   "V17": 0.207971,

&#x20;   "V18": 0.025791,

&#x20;   "V19": 0.403993,

&#x20;   "V20": 0.251412,

&#x20;   "V21": -0.018307,

&#x20;   "V22": 0.277838,

&#x20;   "V23": -0.110474,

&#x20;   "V24": 0.066928,

&#x20;   "V25": 0.128539,

&#x20;   "V26": -0.189115,

&#x20;   "V27": 0.133558,

&#x20;   "V28": -0.021053,

&#x20;   "Amount": 149.62

&#x20; }

}

```



\### Example API response



```json

{

&#x20; "fraud\_probability": 0.0048,

&#x20; "prediction": "Legitimate"

}

```



The probability represents the model's estimated probability of the fraudulent class.



The prediction is determined by comparing this probability with the selected threshold.



\### API documentation



FastAPI automatically generates interactive API documentation.



Once the application is running, open:



http://127.0.0.1:8001/docs



The Swagger UI allows users to:



\- Explore available endpoints.

\- View request and response structures.

\- Send test transactions.

\- Inspect API responses.



\---



\## 12. Project Structure



```text

credit-card-fraud-detection/

│

├── api/

│   └── main.py

│

├── data/

│   └── raw/

│       └── creditcard.csv

│

├── models/

│   ├── random\_forest.pkl

│   └── threshold.pkl

│

├── notebooks/

│   └── 01\_fraud\_detection.ipynb

│

├── src/

│   └── predict.py

│

├── .gitignore

├── README.md

└── requirements.txt

```



\### Directory explanation



\- `api/`: Contains the FastAPI application and HTTP endpoints.

\- `data/`: Contains the original dataset. Dataset files are excluded from Git.

\- `models/`: Stores the trained Random Forest model and classification threshold.

\- `notebooks/`: Contains the notebook used for data analysis, experiments, model training, and evaluation.

\- `src/`: Contains reusable prediction logic.

\- `.gitignore`: Specifies files and folders that should not be uploaded to GitHub.

\- `requirements.txt`: Lists the Python dependencies required to run the project.

\- `README.md`: Project documentation.



\---



\## 13. Installation and Setup



\### Step 1: Clone the repository



```bash

git clone https://github.com/YOUR\_GITHUB\_USERNAME/credit-card-fraud-detection.git

```



Navigate into the project:



```bash

cd credit-card-fraud-detection

```



\### Step 2: Create a virtual environment



```bash

python -m venv .venv

```



Activate it on Windows:



```bash

.venv\\Scripts\\activate

```



\### Step 3: Install dependencies



```bash

pip install -r requirements.txt

```



\### Step 4: Start the FastAPI application



From the project root directory, run:



```bash

python -m uvicorn api.main:app --host 127.0.0.1 --port 8001

```



\### Step 5: Open the API documentation



Visit:



http://127.0.0.1:8001/docs



You can now test the prediction endpoint using Swagger UI.



\*\*Note:\*\* The current Python files use the local project directory in their path configuration. Update `PROJECT\_DIR` in `api/main.py` and `src/predict.py` to match your local project directory before running the application on another computer.



\---



\## 14. Testing and Verification



The prediction pipeline was tested in two ways:



\*\*1. Direct Python prediction\*\*



The saved model and threshold were loaded through the prediction module, and a transaction was passed directly to `predict\_transaction()`.



\*\*2. FastAPI prediction\*\*



The same transaction was submitted to the `/predict` endpoint using an HTTP POST request.



\*\*Consistency verification\*\*



The results from both methods were compared.



Both returned the same fraud probability and classification for the test transaction.



This verified that the API was successfully communicating with the trained model and using the same prediction logic.



\---



\## 15. Key Learnings



Through this project, I gained practical experience in:



\- Exploratory Data Analysis.

\- Data cleaning and preprocessing.

\- Handling imbalanced classification datasets.

\- Training and comparing machine learning algorithms.

\- Understanding precision, recall, F1-score, and confusion matrices.

\- Classification threshold optimization.

\- Random Forest model training and feature importance.

\- Saving and loading trained ML models using Joblib.

\- Building REST APIs using FastAPI.

\- Validating API requests using Pydantic.

\- Integrating a machine learning model with a backend application.

\- Testing prediction consistency between Python and an HTTP API.

\- Organizing a machine learning project into reusable modules.



\---



\## 16. Future Improvements



Possible future enhancements include:



\- Add automated unit and API tests using Pytest.

\- Improve API error handling and input validation.

\- Add structured logging.

\- Deploy the API to a cloud platform.

\- Build a frontend dashboard for transaction monitoring.

\- Add transaction history and fraud analytics.

\- Monitor model performance on new transaction data.

\- Evaluate the model on additional datasets.



\---



\## 17. Disclaimer



This project is developed for educational and demonstration purposes.



The model's predictions should not be treated as definitive financial decisions. Real-world fraud detection systems require additional security measures, monitoring, validation, and evaluation on representative production data.



\---



\## Author



\*\*Amir Osmani\*\*



\- GitHub: https://github.com/amiramooo



If you find this project useful, consider giving the repository a star.

