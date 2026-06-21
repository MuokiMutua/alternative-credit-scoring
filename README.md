# Alternative Credit Scoring & Underwriting Facility
<img width="1867" height="949" alt="image" src="https://github.com/user-attachments/assets/9b498aed-8b26-4fb1-9c89-b926a1119a28" />

An end-to-end Machine Learning pipeline and executive decision-support dashboard designed to solve one of the biggest challenges in global fintech: evaluating the creditworthiness of the "credit invisible" using alternative digital footprint data.

This project bypasses traditional Credit Reference Bureau (CRB) limitations by analyzing non-traditional behavioral data (e-wallet transaction velocity, utility payment consistency, and digital tenure) to predict default risk and generate a standardized 300-850 credit score.

## The Problem

In emerging markets and digital-first economies, millions of individuals lack formal banking histories (mortgages, traditional credit cards). Consequently, legacy underwriting models automatically reject them. However, these same individuals process thousands of dollars through mobile money platforms, pay utilities digitally, and maintain consistent network tenures. Ignoring this data results in massive missed revenue opportunities for lenders and stifles financial inclusion.

## The Solution

This system replaces rigid, rules-based legacy underwriting with a dynamic Machine Learning approach. By training an AI to understand the correlation between alternative digital behaviors and loan repayment rates, the system accurately assigns risk tiers to previously unscored populations.

Crucially, it includes an Explainable AI dashboard designed for board-level review, ensuring that loan officers and executives understand exactly why an applicant received their score, ensuring regulatory compliance and operational transparency.

## System Architecture

The repository consists of three core components:

1. **data_generator.py (Digital Footprint Synthesizer)**

* Generates a dataset of 10,000 synthetic customer profiles.

* Models realistic non-traditional data points: Monthly Inflows/Outflows, SIM Tenure, Utility Payment Consistency, and Betting Frequency.

2. **scoring_engine.py (Machine Learning Classifier)**

* Preprocesses behavioral data and splits it for training/testing.

* Utilizes a Random Forest Classifier to analyze historical patterns and predict the precise Probability of Default (PD).

* Translates the raw PD into a scaled 300-850 credit score and assigns standard financial risk tiers (Prime, Near Prime, Subprime).

3. **dashboard.py (Decision Support Command Center)**

* An enterprise-grade Streamlit application designed for loan officers and risk committees.

* Features a Diverging Bar Chart that normalizes applicant behavior against the portfolio median, visually isolating the specific behaviors driving credit risk up or down (Variance Analysis).

##  Tech Stack

* Language: Python 3.x

* Machine Learning: Scikit-Learn (Random Forest, ROC-AUC Evaluation)

* Data Processing: Pandas, NumPy

* Visualization & UI: Streamlit, Plotly (Graph Objects)

## Dashboard Highlights

* **Automated Risk Summaries:** Plain-English, dynamically generated insights highlighting the strongest risk factors and positive behavioral traits for each applicant.

* **Credit Impact Variance Analysis:** A normalized diverging chart instantly showing underwriters whether a specific behavior (like high betting frequency or strong savings) is a negative or positive driver compared to the baseline portfolio median.

* **Financial Data Matrix:** Raw behavioral numbers provided alongside portfolio medians for strict financial review.
