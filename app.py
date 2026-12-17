from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import streamlit as st

BASE = Path(__file__).parent

st.set_page_config(page_title="HR Analytics Dashboard", layout="wide")


@st.cache_data
def load_data():
    return pd.read_csv(BASE / "data" / "hr_clean.csv")


@st.cache_resource
def load_model():
    return joblib.load(BASE / "model.pkl")


df = load_data()
model = load_model()

st.title("HR Analytics Dashboard")
st.caption("Employee attrition analysis and risk prediction (IBM HR Analytics dataset)")

tab1, tab2 = st.tabs(["Dashboard", "Predict Attrition Risk"])

# ---------------- Tab 1: Dashboard ----------------
with tab1:
    st.sidebar.header("Filters")
    depts = st.sidebar.multiselect(
        "Department", sorted(df["Department"].unique()), default=sorted(df["Department"].unique())
    )
    roles = st.sidebar.multiselect(
        "Job Role", sorted(df["JobRole"].unique()), default=sorted(df["JobRole"].unique())
    )
    f = df[df["Department"].isin(depts) & df["JobRole"].isin(roles)]

    if f.empty:
        st.warning("No data for the selected filters.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Headcount", f"{len(f):,}")
        c2.metric("Attrition rate", f"{f['AttritionFlag'].mean() * 100:.1f}%")
        c3.metric("Avg monthly income", f"{f['MonthlyIncome'].mean():,.0f}")
        c4.metric("Avg job satisfaction", f"{f['JobSatisfaction'].mean():.2f} / 4")

        left, right = st.columns(2)

        dept = f.groupby("Department")["AttritionFlag"].mean().mul(100).reset_index()
        fig = px.bar(dept, x="Department", y="AttritionFlag", title="Attrition % by Department",
                     labels={"AttritionFlag": "Attrition %"})
        left.plotly_chart(fig, width="stretch")

        ot = f.groupby("OverTime")["AttritionFlag"].mean().mul(100).reset_index()
        fig = px.bar(ot, x="OverTime", y="AttritionFlag", title="Attrition % by OverTime",
                     labels={"AttritionFlag": "Attrition %"})
        right.plotly_chart(fig, width="stretch")

        left, right = st.columns(2)

        order = ["18-25", "26-35", "36-45", "46-60"]
        age = f.groupby("AgeGroup")["AttritionFlag"].mean().mul(100).reindex(order).reset_index()
        fig = px.bar(age, x="AgeGroup", y="AttritionFlag", title="Attrition % by Age Group",
                     labels={"AttritionFlag": "Attrition %"})
        left.plotly_chart(fig, width="stretch")

        fig = px.histogram(f, x="MonthlyIncome", color="Attrition", nbins=30, barmode="overlay",
                           title="Salary distribution: left vs stayed")
        right.plotly_chart(fig, width="stretch")

        sat = f.groupby("JobSatisfaction")["AttritionFlag"].mean().mul(100).reset_index()
        fig = px.bar(sat, x="JobSatisfaction", y="AttritionFlag",
                     title="Attrition % by Job Satisfaction (1 = low, 4 = high)",
                     labels={"AttritionFlag": "Attrition %"})
        st.plotly_chart(fig, width="stretch")

# ---------------- Tab 2: Prediction ----------------
with tab2:
    st.subheader("Predict attrition risk for an employee")
    st.write("Fill in a few details. All other fields use typical values from the dataset.")

    c1, c2, c3 = st.columns(3)
    age = c1.slider("Age", 18, 60, 30)
    income = c1.number_input("Monthly income", 1000, 20000, 5000, step=500)
    overtime = c1.selectbox("OverTime", ["No", "Yes"])
    job_sat = c2.slider("Job satisfaction (1-4)", 1, 4, 3)
    wlb = c2.slider("Work-life balance (1-4)", 1, 4, 3)
    years = c2.slider("Years at company", 0, 40, 5)
    dept_in = c3.selectbox("Department", sorted(df["Department"].unique()))
    role_in = c3.selectbox("Job role", sorted(df["JobRole"].unique()))
    marital = c3.selectbox("Marital status", sorted(df["MaritalStatus"].unique()))
    distance = c3.slider("Distance from home (km)", 1, 30, 8)

    if st.button("Predict risk"):
        features = df.drop(columns=["Attrition", "AttritionFlag"])
        row = {}
        for col in features.columns:
            if features[col].dtype == "object" or str(features[col].dtype).startswith("str"):
                row[col] = features[col].mode()[0]
            else:
                row[col] = features[col].median()

        row.update({
            "Age": age, "MonthlyIncome": income, "OverTime": overtime,
            "JobSatisfaction": job_sat, "WorkLifeBalance": wlb,
            "YearsAtCompany": years, "Department": dept_in, "JobRole": role_in,
            "MaritalStatus": marital, "DistanceFromHome": distance,
        })

        # keep the two derived columns consistent with the cleaning notebook
        row["AgeGroup"] = str(pd.cut([age], bins=[17, 25, 35, 45, 60],
                                     labels=["18-25", "26-35", "36-45", "46-60"])[0])
        q = df["MonthlyIncome"].quantile([0.25, 0.5, 0.75]).tolist()
        row["IncomeBand"] = ("Low" if income <= q[0] else "Medium" if income <= q[1]
                             else "High" if income <= q[2] else "Very High")

        X_new = pd.DataFrame([row])[features.columns]
        prob = model.predict_proba(X_new)[0, 1]

        st.metric("Attrition risk", f"{prob * 100:.1f}%")
        if prob >= 0.6:
            st.error("High risk of leaving")
        elif prob >= 0.3:
            st.warning("Medium risk")
        else:
            st.success("Low risk")
        st.caption("Model: Logistic Regression trained on the IBM HR dataset. "
                   "This is a learning project, not a decision tool.")