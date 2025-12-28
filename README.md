# Life Insurance Pricing Tool

A Streamlit application for pricing various life insurance products and estimating unit-linked investment returns.

## Features
- **Traditional Products:** Term Life, Whole Life, and Endowment pricing using actuarial commutation functions.
- **Unit-Linked Insurance:** Future value estimations based on Conservative, Moderate, and Aggressive strategies.
- **Actuarial Logic:** Integrated mortality tables (Male/Female) with automated data cleaning.

## Project Structure
- `app.py`: Streamlit UI.
- `pricing/`: 
    - `pricing.py`: Actuarial functions for premium calculations.
    - `unit_linked.py`: Investment growth logic.
- `data/`: Contains mortality CSV tables.

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Run the app: `streamlit run app.py`