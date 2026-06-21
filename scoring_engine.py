import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
import warnings

warnings.filterwarnings('ignore')

def run_scoring_engine():
    print("Loading Digital Footprint Data...")
    try:
        df = pd.read_csv("historical_digital_footprint.csv")
    except FileNotFoundError:
        print("Error: Could not find historical data. Run the generator first.")
        return
    
    # 1. Define Features (Behavior) and Target (Default Status)
    features = [
        'Monthly_Inflow_KES', 'Monthly_Outflow_KES', 'SIM_Tenure_Days', 
        'Utility_Payment_Consistency', 'Airtime_Purchases_Monthly', 
        'Betting_Transactions_Monthly', 'E_Wallet_Savings_KES'
    ]
    X = df[features]
    y = df['Default_Status']
    
    # 2. Train/Test Split (Hide 20% of data to test the AI's honesty)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Train the Random Forest AI
    print("\nTraining Random Forest AI to predict credit risk...")
    model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
    model.fit(X_train, y_train)
    
    # 4. Evaluate the Model's accuracy
    y_prob = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, y_prob)
    print(f"Model Accuracy (ROC-AUC): {auc:.3f} (Values > 0.70 represent strong predictive power)")
    
    # 5. Score the Entire Portfolio
    print("\nCalculating Alternative Credit Scores for all 10,000 users...")
    
    # Get the AI's predicted Probability of Default (0.0 to 1.0)
    df['Probability_of_Default'] = model.predict_proba(X)[:, 1]
    
    # 6. The Financial Translation: Map Probability to a 300-850 Score
    # If 100% chance to default -> Score is 300
    # If 0% chance to default -> Score is 850
    df['Alternative_Credit_Score'] = 850 - (df['Probability_of_Default'] * 550)
    df['Alternative_Credit_Score'] = df['Alternative_Credit_Score'].astype(int)
    
    # 7. Assign Risk Tiers
    def assign_tier(score):
        if score >= 700: return "Low Risk (Prime)"
        elif score >= 550: return "Medium Risk (Near Prime)"
        else: return "High Risk (Subprime)"
        
    df['Risk_Tier'] = df['Alternative_Credit_Score'].apply(assign_tier)
    
    # 8. Save the fully scored portfolio
    output_file = "scored_customers.csv"
    df.to_csv(output_file, index=False)
    
    print("\n--- SCORING COMPLETE ---")
    print(df[['Customer_ID', 'Probability_of_Default', 'Alternative_Credit_Score', 'Risk_Tier']].head(10).to_string(index=False))
    print(f"\nScored portfolio saved to {output_file}")

if __name__ == "__main__":
    run_scoring_engine()