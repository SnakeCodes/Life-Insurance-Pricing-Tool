#This programme is the user interface for pricing life insurances and estimating returns on unit_linked insurances

import streamlit as st
from pricing.pricing import termlife_premium_calc, wholelife_premium_calc, endowment_premium_calc
from pricing.unit_linked import terminal_value_calc

# Setup Streamlit UI page
st.set_page_config(
    page_title="Insurance Pricing Tool",
    layout="centered",
    initial_sidebar_state="expanded",)
st.sidebar.header("Select page")

# Create sidebar with various pages
product = st.sidebar.radio("Products",
                           ["Home",
                            "Term Life Insurance",
                            "Whole Life Insurance",
                            "Endowment Insurance",
                            "Unit-linked Insurance",
                            "Contact"])
# Create home page + content
if product == "Home":
    st.markdown("""
    # Life Insurance Pricing Tool

    Welcome to the pricing tool. Here you can choose among various life insurance products, price premiums and customize 
    them according to your needs.

    ### Available products
    - Term Life Insurance
    - Whole Life Insurance
    - Endowment Insurance
    - Unit-linked Insurance

    For more information and product details, go to the respective page via the sidebar.
    """)

# Create Term Life Insurance page plus pricing inputs and output
elif product == "Term Life Insurance":
    st.header("Term Life Insurance")
    st.write("Please enter the details below")
    sex = st.radio("Please choose the applicable",
                   ("Male", "Female"))
    age = st.number_input("Age",
                          min_value=0,
                          max_value=109,
                          step=1,
                          help="The age of the insured person needs to be between 0 and 109")
    max_term = 110 - age # Define maximum term of the product based on input age
    term = st.number_input("Policy term in years",
                           min_value=1,
                           max_value=max_term,
                           value=min(1, max_term),
                           step=1,
                           help="The policy term must be between 1 and the difference of 109 and the insured person's age")
    sum_insured = st.number_input("Sum of life insurance",
                                  min_value=10000,
                                  max_value=10000000,
                                  step=10000,
                                  help="The sum insured must be between CHF 10'000 and CHF 10'000'000. For a larger sum"
                                       "insured please contact us for a quote. Our details are on the contact tab.")
    payment_type = st.radio("Premium payment type",
                            ("Upfront lump sum", "Yearly payments at the beginning of the year"))
    # Button that calls the termlife function from the pricing file and returns the premium based on inputs
    if st.button("Calculate premium"):
        premium = termlife_premium_calc(sex, age, term, sum_insured, payment_type)
        label = "single premium (lump sum)" if payment_type == "Upfront lump sum" else "annual premium"
        st.success(f'Your {label} would be: CHF {premium:,.2f}.')
    # Product description section
    with st.expander("Product description"):
        st.write("In the event of a stroke of fate, term life insurance pays a predetermined sum to your partner, family"
                 " or business partner. This means that no financial bottlenecks arise in the event of death and ongoing"
                 " obligations can still be met.")
    # Section with pricing details
    with st.expander("What determines the premium?"):
        st.write("""
        The premium depends on the following factors:
        - Sex: Men and women have different life expectancies whereby women are expected to live longer. This leads to 
        a lower premium for women all things unchanged.
        - Age: The older the person insured, the higher the likeliness of death and the higher the premium.
        - Duration of the insurance: The longer the duration the more protection you get and the higher the premium.
        - Sum insured: The higher the insurance amount, the higher the premiums will be.""")

# Create Whole Life Insurance page plus pricing inputs and output
elif product == "Whole Life Insurance":
    st.header("Whole Life Insurance")
    st.write("Please enter the details below")
    sex = st.radio("Please choose the applicable",
                   ("Male", "Female"))
    age = st.number_input("Age",
                          min_value=0,
                          max_value=109,
                          step=1,
                          help="The age of the insured person needs to be between 0 and 109")
    sum_insured = st.number_input("Sum of life insurance",
                                  min_value=10000,
                                  max_value=10000000,
                                  step=10000,
                                  help="The sum insured must be between CHF 10'000 and CHF 10'000'000. For a larger sum"
                                       "insured please contact us for a quote. Our details are on the contact tab.")
    payment_type = st.radio("Premium payment type",
                            ("Upfront lump sum", "Yearly payments at the beginning of the year"))
    # Button that calls the wholelife function from the pricing file and returns the premium based on inputs
    if st.button("Calculate premium"):
        premium = wholelife_premium_calc(sex, age, sum_insured, payment_type)
        label = "single premium (lump sum)" if payment_type == "Upfront lump sum" else "annual premium"
        st.success(f'Your {label} would be: CHF {premium:,.2f}.')
    # Product description section
    with st.expander("Product description"):
        st.write("In the event of a stroke of fate, whole life insurance pays a predetermined sum to your partner, "
                 "family or business partner. This means that no financial bottlenecks arise in the event of death and "
                 "ongoing obligations can still be met.")
    # Section with pricing details
    with st.expander("What determines the premium?"):
        st.write("""
        The premium depends on the following factors:
        - Sex: Men and women have different life expectancies whereby women are expected to live longer. This leads to 
        a lower premium for women all things unchanged.
        - Age: The older the person insured the higher the likeliness of death and the higher the premium.
        - Sum insured: The higher the insurance amount, the higher the premiums will be.""")

# Creates Endowment Insurance page plus pricing inputs and output
elif product == "Endowment Insurance":
    st.header("Endowment Insurance")
    st.write("Please enter the details below")
    sex = st.radio("Please choose the applicable",
                   ("Male", "Female"))
    age = st.number_input("Age",
                          min_value=0,
                          max_value=109,
                          step=1,
                          help="The age of the insured person needs to be between 0 and 109")
    max_term = 110 - age # Define maximum term of the product based on input age
    term = st.number_input("Policy term in years",
                           min_value=1,
                           max_value=max_term,
                           value=min(1, max_term),
                           step=1,
                           help="The policy term must be between 1 and the difference of 109 and the insured person's age")
    sum_insured = st.number_input("Sum of endowment insurance",
                                  min_value=10000,
                                  max_value=10000000,
                                  step=10000,
                                  help="The sum insured must be between CHF 10'000 and CHF 10'000'000. For a larger sum"
                                       "insured please contact us for a quote. Our details are on the contact tab.")
    payment_type = st.radio("Premium payment type",
                            ("Upfront lump sum",
                             "Yearly payments at the beginning of the year"))
    # Button that calls the endowment function from the pricing file and returns the premium based on inputs
    if st.button("Calculate premium"):
        premium = endowment_premium_calc(sex, age, term, sum_insured, payment_type)
        label = "Single premium (Lump sum)" if payment_type == "Upfront lump sum" else "Annual premium"
        st.success(f'Your {label} would be: CHF {premium:,.2f}.')
    # Product description section
    with st.expander("Product description"):
        st.write("In the event of a stroke of fate, an endowment insurance pays a predetermined sum to your partner, "
                 "family or business partner. This means that no financial bottlenecks arise in the event of death and "
                 "ongoing obligations can still be met. In addition to the similar term life insurance, the endowment "
                 "insurance pays out the same amount in the case of survival of the contract term.")
    # Section with pricing details
    with st.expander("What determines the premium?"):
        st.write("""
        The premium depends on the following factors:
        - Sex: Men and women have different life expectancies whereby women are expected to live longer. This leads to 
        a lower premium for women all things unchanged.
        - Age: The older the person insured the higher the likeliness of death and the higher the premium.
        - Duration of the insurance: The longer the duration the more protection you get and the higher the premium.
        - Sum insured: The higher the insurance amount, the higher the premiums will be.""")

# Creates Unit-linked Insurance page plus inputs and output
elif product == "Unit-linked Insurance":
    st.header("Unit-linked Insurance")
    st.write("Please enter the details below")
    term = st.number_input("Policy term in years",
                           min_value=1,
                           max_value=50,
                           step=1,
                           help="The policy term should not exceed 50 years.")
    # Create list of possible investment strategies to be passed to fund_strat selection box
    strategies = ["Conservative: estimated annual return of 3%",
                  "Moderate: estimated annual return of 6%",
                  "Aggressive: estimated annual return of 8%"]
    fund_strat = st.selectbox("Select your preferred fund strategy.",
                              options=strategies,
                              help="A higher expected return comes with higher risk.")
    Lumpsum = st.number_input("Upfront lump sum investment amount",
                              min_value=10000,
                              max_value=1000000,
                              step=10000,
                              help="The initial investment needs to be at least CHF 10'000.")
    # Button that calls the unit-linked function from the unit_linked file and returns the estimated account value based on inputs
    if st.button("Calculate estimated payout at maturity"):
        payout = terminal_value_calc(term, fund_strat, Lumpsum)
        year_type = "years" if term > 1 else "year"
        st.success(f'Your estimated payout amount after {term} {year_type} would be: CHF {payout:,.2f}.')
    # Product description section
    with st.expander("Product description"):
        st.write("In the event of a stroke of fate, a unit-linked life insurance pays out the account value of the "
                 "initially paid in lump sum. The final amount depends on the amount invested and the investment"
                 " strategy selected. In comparison to a term life insurance with a fixed benefit amount, the unit-linked"
                 " insurance allows for more up-side potential by investing in funds with a higher expected return. It "
                 "needs to be noter however, that these funds also come at a higher risk and are not suitable for "
                 "everyone.")
    # Section with pricing details
    with st.expander("What determines the payout?"):
        st.write("""
        The payout in case of death depends on the following factors:
        - Duration of the insurance: The longer the duration the more time the account value has to increase which 
        could lead to a higher payout amount.
        - Fund selected: Depending on which fund is selected, the expected return will vary. Funds with higher
        expected returns have a higher risk profile.""")
# Create contact page
elif product == "Contact":
    st.header("Contact information")
    st.write("""
    Email: Yabadabaduinsurances@quack.com\n
    Telephone number: +789 786 65 32\n
    Postal address: \n
    Yabadabadu Insurances\n
    123 First Street\n
    Timbuktu""")