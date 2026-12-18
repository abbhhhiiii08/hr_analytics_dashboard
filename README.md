\# HR Analytics Dashboard with Attrition Prediction



An interactive dashboard that shows why employees leave a company and predicts attrition risk for an individual employee.



\*\*Live demo:\*\* \[add your Streamlit link here]



!\[Dashboard](images/dashboard.png)



\## Problem

Employee attrition is costly. This project analyses an HR dataset to find the key drivers of attrition and builds a model that flags employees at risk of leaving.



\## Dataset

IBM HR Analytics Employee Attrition \& Performance (Kaggle), 1,470 employees and 35 columns. 16.1% of employees left, so the data is imbalanced.



\## Tools

Python, Pandas, NumPy, MySQL, SQL, Scikit-learn, Plotly, Streamlit



\## Approach

1\. \*\*Cleaning:\*\* removed 4 columns with no useful information, created `AttritionFlag`, `AgeGroup` and `IncomeBand`.

2\. \*\*SQL:\*\* loaded the data into MySQL and answered business questions with 8 queries (see `sql/queries.sql`).

3\. \*\*EDA:\*\* charts for attrition by department, overtime, age, income and satisfaction.

4\. \*\*Model:\*\* compared Logistic Regression and Random Forest using `class\_weight="balanced"` because of the class imbalance.

5\. \*\*Dashboard:\*\* Streamlit app with filters, KPI cards, charts and a risk prediction form.



\## Key findings

\- Employees who work overtime leave far more often: 30.5% vs 10.4%.

\- The 18-25 age group has the highest attrition (35.8%).

\- The lowest income band has 29.3% attrition, versus about 10% in the top two bands.

\- Sales has the highest attrition among departments (20.6%), and Sales Representatives the highest among roles (39.8%).



\## Model results (test set, 20% split)

| Model | Recall | Precision | ROC-AUC |

|---|---|---|---|

| Logistic Regression | \[X] | \[X] | \[X] |

| Random Forest | \[X] | \[X] | \[X] |



I chose Logistic Regression because it had the better recall and ROC-AUC, and it is easy to interpret. Recall matters most here because missing an employee who is about to leave is costlier than a false alarm.



\## Screenshots

!\[Filters](images/filters.png)

!\[Prediction](images/predict.png)



\## How to run

```bash

git clone https://github.com/abbhhhiiii08/hr\_analytics\_dashboard.git

cd hr\_analytics\_dashboard

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

streamlit run app.py

```



\## Project structure

```

app.py                Streamlit dashboard

model.pkl             Trained model

data/hr\_clean.csv     Cleaned dataset

notebooks/            Cleaning, MySQL load, EDA, model

sql/queries.sql       SQL analysis

```



\## Limitations

This is a learning project on a public dataset. The model is not meant for real HR decisions.



\## Author

Abhishek Kumar Gupta | \[LinkedIn](https://www.linkedin.com/in/abhishek-gupta-6a6974248) | \[GitHub](https://github.com/abbhhhiiii08)

