import pandas as pd

def load_data():
    return pd.read_csv("employee_feedback.csv")

def department_analysis(df):

    return df.groupby('Department').size().reset_index(name='Employees')

def total_feedback(df):

    return len(df)