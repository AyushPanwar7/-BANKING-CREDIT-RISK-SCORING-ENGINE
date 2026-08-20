import pandas as pd
import numpy as np
import sqlite3

# 1. Simulate a raw banking dataset for retail loan applicants in Delhi NCR
raw_applicant_data = {
    'Applicant_ID':,
    'Name': ['Rajesh Malhotra', 'Ananya Dua', 'Sumit Bhati', 'Priya Hooda', 'Karan Johar'],
    'City': ['Faridabad', 'Gurugram', 'Noida', 'Faridabad', 'New Delhi'],
    'Monthly_Income_INR':,
    'Existing_EMI_INR':,
    'CIBIL_Score': [760, 620, 810, 580, 710]
}

df = pd.DataFrame(raw_applicant_data)

# 2. Advanced Analytics: Calculate Debt-to-Income (DTI) Ratio
# DTI = (Existing EMI / Monthly Income) * 100
df['DTI_Ratio_Percent'] = np.round((df['Existing_EMI_INR'] / df['Monthly_Income_INR']) * 100, 2)

# 3. Automation Logic: System Approval Rules
# Approved ONLY if CIBIL >= 700 AND DTI Ratio <= 40%
def evaluate_loan_risk(row):
    if row['CIBIL_Score'] >= 700 and row['DTI_Ratio_Percent'] <= 40:
        return 'Approved'
    else:
        return 'Rejected - High Risk'

df['Automated_Decision'] = df.apply(evaluate_loan_risk, axis=1)

# 4. Pipeline to Database Integration
db_conn = sqlite3.connect('Banking_Risk_Engine.db')
df.to_sql('Loan_Applications_Processed', db_conn, if_exists='replace', index=False)

print("🚀 Credit Risk Engine Processed Successfully! Database Updated.")
print(df[['Name', 'DTI_Ratio_Percent', 'CIBIL_Score', 'Automated_Decision']])
db_conn.close()
