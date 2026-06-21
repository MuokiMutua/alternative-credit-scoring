import pandas as pd
import numpy as np

def generate_alternative_credit_data(num_records=10000):
    print("Initializing Digital Footprint Synthesizer...")
    np.random.seed(42)

    # 1. Generate Base Customer IDs
    customer_ids = [f"USR-{str(i).zfill(6)}" for i in range(1, num_records + 1)]

    # 2. Generate Behavioral Features (The "Alternative" Data)
    
    # Mobile Money Velocity (Monthly Inflows and Outflows in KES)
    monthly_inflow = np.random.lognormal(mean=9.5, sigma=1.0, size=num_records).round(2)
    monthly_outflow = monthly_inflow * np.random.uniform(0.7, 1.1, size=num_records).round(2)
    
    # Tenure: Days since the mobile SIM card was registered (Older = More Stable)
    sim_tenure_days = np.random.randint(30, 3650, size=num_records)
    
    # Utility Consistency: Percentage of utility bills (water/power) paid on time (0.0 to 1.0)
    utility_consistency = np.random.uniform(0.1, 1.0, size=num_records)
    
    # Airtime Purchases: Frequent small purchases can indicate steady micro-income
    airtime_purchases_monthly = np.random.poisson(lam=12, size=num_records)
    
    # High-Risk Behavior: Transactions to betting/gambling platforms per month
    betting_transactions = np.random.poisson(lam=3, size=num_records)
    # Skew the data so some people bet heavily, many don't bet at all
    betting_transactions = np.where(np.random.rand(num_records) > 0.6, 0, betting_transactions * 2)

    # E-wallet Savings Balance
    savings_balance = np.random.exponential(scale=5000, size=num_records).round(2)

    # 3. Calculate True Default Probability based on behavior
    # We define the mathematical logic so the Machine Learning model has real patterns to discover.
    
    # Base risk
    risk_score = np.ones(num_records) * 0.3
    
    # Adjust risk based on behavior
    risk_score -= (utility_consistency * 0.2)             # Good utility history lowers risk
    risk_score -= (sim_tenure_days / 3650) * 0.15         # Older accounts are safer
    risk_score -= np.log1p(savings_balance) * 0.02        # Higher savings lowers risk
    risk_score += (betting_transactions / 20) * 0.25      # High betting increases risk
    
    # Outflows much higher than inflows increases risk
    cashflow_ratio = monthly_outflow / (monthly_inflow + 1)
    risk_score += np.where(cashflow_ratio > 0.95, 0.15, -0.05)
    
    # Normalize probability between 0.05 and 0.95
    probability_of_default = np.clip(risk_score, 0.05, 0.95)
    
    # 4. Assign actual historical default status (1 = Defaulted, 0 = Paid)
    # This introduces real-world randomness
    default_status = np.random.binomial(1, probability_of_default)

    # 5. Compile the dataset
    df = pd.DataFrame({
        'Customer_ID': customer_ids,
        'Monthly_Inflow_KES': monthly_inflow,
        'Monthly_Outflow_KES': monthly_outflow,
        'SIM_Tenure_Days': sim_tenure_days,
        'Utility_Payment_Consistency': utility_consistency.round(2),
        'Airtime_Purchases_Monthly': airtime_purchases_monthly,
        'Betting_Transactions_Monthly': betting_transactions,
        'E_Wallet_Savings_KES': savings_balance,
        'Default_Status': default_status
    })

    # Save to CSV
    output_file = "historical_digital_footprint.csv"
    df.to_csv(output_file, index=False)
    
    print("\n--- DATA SYNTHESIS COMPLETE ---")
    print(f"Generated {num_records} alternative credit profiles.")
    print(f"Overall Default Rate in Dataset: {(df['Default_Status'].mean() * 100):.1f}%")
    print(f"Data saved to {output_file}")
    print("\nSample Data:")
    print(df.head())

if __name__ == "__main__":
    generate_alternative_credit_data()