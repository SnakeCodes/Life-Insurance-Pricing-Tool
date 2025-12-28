#This programme computes the premiums for the respective products

import pandas as pd
import streamlit as st
from pathlib import Path

# Define file path to mortality tables folder
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "mortality_tables"

# Prevents app from reloading CSV with every user action
@st.cache_data
def load_mortality_data(file_path):
    """
    Loads mortality tables from CSV, cleans numeric formatting, and sets the index.
    """
    # Handles hidden BOM characters from Excel
    df = pd.read_csv(file_path, encoding='utf-8-sig')
    # Remove hidden spaces from headers
    df.columns = df.columns.str.strip()
    first_column_name = df.columns[0]
    # Remove commas and force text numbers to float
    for col in df.columns:
        # errors='coerce' turns non-numbers into NaN
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(',', ''), errors='coerce')
    return df.set_index(first_column_name)

# Define links to male and female mortality CSV tables
male_table = load_mortality_data(DATA_PATH / "mortality_table_m.csv")
female_table = load_mortality_data(DATA_PATH / "mortality_table_w.csv")


def termlife_premium_calc(sex, age, term, sum_insured, payment_type):
    """
    Term life premium function
    -----------------------------
    Calculates the premium of the term life insurance using commutation values extracted from the CSV tables based on
    different sex, age, term, insurance amount and payment structure.
    """
    # Select mortality table based on male/female selection in UI
    df = male_table if sex.lower() == "male" else female_table
    # Extract the necessary commutation values from the mortality tables based on age and term of the product
    Mx_age_start = df.at[age, 'Mx']
    Mx_age_maturity = df.at[age+term, 'Mx']
    Dx_age_start = df.at[age, 'Dx']
    # Calculate the actuarial present value of the product
    APV_termlife = (Mx_age_start-Mx_age_maturity)/Dx_age_start

    # Calculate the premium based on the APV and the payment type
    if payment_type == "Upfront lump sum":
        return APV_termlife * sum_insured # Return the one-off premium
    elif payment_type == "Yearly payments at the beginning of the year":
        # Calculate the APV of an annuity that is used for pricing annual premiums
        Nx_age_start = df.at[age, 'Nx']
        Nx_age_maturity = df.at[age+term, 'Nx']
        payment_annuity = (Nx_age_start-Nx_age_maturity) / Dx_age_start
        return (APV_termlife * sum_insured) / payment_annuity # Return the annual premium

def wholelife_premium_calc(sex, age, sum_insured, payment_type):
    """
    Whole life premium function
    -----------------------------
    Calculates the premium of the whole life insurance using commutation values extracted from the CSV tables based on
    different sex, age, insurance amount and payment structure.
    """
    # Select mortality table based on male/female selection in UI
    df = male_table if sex.lower() == "male" else female_table
    # Extract the necessary commutation values from the mortality tables based on age and term of the product
    Mx_age_start = df.at[age, 'Mx']
    Dx_age_start = df.at[age, 'Dx']
    # Calculate the actuarial present value of the product
    APV_wholelife = Mx_age_start / Dx_age_start

    # Calculate the premium based on the APV and the payment type
    if payment_type == "Upfront lump sum":
        return APV_wholelife * sum_insured # Return the one-off premium
    elif payment_type == "Yearly payments at the beginning of the year":
        # Calculate the APV of an annuity that is used for pricing annual premiums
        Nx_age_start = df.at[age, 'Nx']
        payment_annuity = Nx_age_start / Dx_age_start
        return (APV_wholelife * sum_insured) / payment_annuity # Return the annual premium

def endowment_premium_calc(sex, age, term, sum_insured, payment_type):
    """
    Endowment premium function
    -----------------------------
    Calculates the premium of the endowment insurance using commutation values extracted from the CSV tables based on
    different sex, age, term, insurance amount and payment structure.
    """
    # Select mortality table based on male/female selection in UI
    df = male_table if sex.lower() == "male" else female_table
    # Extract the necessary commutation values from the mortality tables based on age and term of the product
    Mx_age_start = df.at[age, 'Mx']
    Mx_age_maturity = df.at[age+term, 'Mx']
    Dx_age_start = df.at[age, 'Dx']
    Dx_age_maturity = df.at[age+term, 'Dx']
    # Calculate the actuarial present value of the product
    APV_endowment = (Mx_age_start-Mx_age_maturity+Dx_age_maturity)/Dx_age_start

    # Calculate the premium based on the APV and the payment type
    if payment_type == "Upfront lump sum":
        return APV_endowment * sum_insured # Return the one-off premium
    elif payment_type == "Yearly payments at the beginning of the year":
        # Calculate the APV of an annuity that is used for pricing annual premiums
        Nx_age_start = df.at[age, 'Nx']
        Nx_age_maturity = df.at[age+term, 'Nx']
        payment_annuity = (Nx_age_start-Nx_age_maturity) / Dx_age_start
        return (APV_endowment * sum_insured) / payment_annuity # Return the annual premium