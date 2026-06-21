import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ─────────────────────────────────────────────
# PAGE CONFIGURATION & ENTERPRISE THEME
# ─────────────────────────────────────────────
st.set_page_config(page_title="Alternative Credit Underwriting", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family:'Inter', sans-serif; background:#0f172a; color: #e2e8f0; }
    .stApp { background:#0f172a; }
    
    .metric-card { background:#1e293b; border:1px solid #334155; border-radius:6px; padding:1.25rem; margin-bottom:1rem; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); }
    .metric-title { color:#94a3b8; font-size:0.8rem; font-weight:600; text-transform:uppercase; letter-spacing:0.05em; }
    .metric-value { color:#f8fafc; font-size:2.2rem; font-weight:700; margin-top:0.4rem; letter-spacing:-0.02em; }
    
    .tier-prime { color: #10b981 !important; }
    .tier-near-prime { color: #facc15 !important; }
    .tier-subprime { color: #ef4444 !important; }
    
    /* Streamlit Table Styling Overrides */
    .stDataFrame { background-color: #1e293b; border-radius: 6px; }
    [data-testid="stTable"] { background-color: #1e293b; border-radius: 6px; }
    [data-testid="stTable"] th { background-color: #0f172a !important; color: #94a3b8 !important; text-transform: uppercase; font-size: 0.8rem; letter-spacing: 0.05em; border-bottom: 1px solid #334155 !important; }
    [data-testid="stTable"] td { color: #e2e8f0 !important; font-size: 0.9rem; border-bottom: 1px solid #334155 !important; }
    
    /* Custom Alert Boxes */
    .alert-box { padding: 1rem; border-radius: 4px; font-weight: 600; text-align: center; margin-top: 1rem; margin-bottom: 1rem; letter-spacing: 0.05em; }
    .alert-approve { background-color: rgba(16, 185, 129, 0.1); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); }
    .alert-review { background-color: rgba(250, 204, 21, 0.1); color: #facc15; border: 1px solid rgba(250, 204, 21, 0.3); }
    .alert-reject { background-color: rgba(239, 68, 68, 0.1); color: #ef4444; border: 1px solid rgba(239, 68, 68, 0.3); }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    try:
        return pd.read_csv("scored_customers.csv")
    except FileNotFoundError:
        return None

df = load_data()

if df is None:
    st.error("SYSTEM ERROR: scored_customers.csv not found. Run the scoring engine first.")
    st.stop()

# Calculate Portfolio Averages for comparison
portfolio_averages = {
    'Monthly_Inflow_KES': df['Monthly_Inflow_KES'].median(),
    'SIM_Tenure_Days': df['SIM_Tenure_Days'].median(),
    'Utility_Payment_Consistency': df['Utility_Payment_Consistency'].median(),
    'Airtime_Purchases_Monthly': df['Airtime_Purchases_Monthly'].median(),
    'Betting_Transactions_Monthly': df['Betting_Transactions_Monthly'].median(),
    'E_Wallet_Savings_KES': df['E_Wallet_Savings_KES'].median()
}

st.markdown("<h1 style='color:#f8fafc; font-size:1.8rem; margin-bottom:0;'>ALTERNATIVE CREDIT SCORING FACILITY</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#94a3b8; font-size:0.9rem; text-transform:uppercase; letter-spacing:0.05em;'>AI-Driven Digital Footprint Underwriting</p>", unsafe_allow_html=True)
st.markdown("<hr style='border-color:#334155; margin-top:0.5rem; margin-bottom:1.5rem;'>", unsafe_allow_html=True)

# High-level Portfolio Stats
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"<div class='metric-card'><div class='metric-title'>Total Profiles Scored</div><div class='metric-value'>{len(df):,}</div></div>", unsafe_allow_html=True)
with c2:
    st.markdown(f"<div class='metric-card'><div class='metric-title'>Average Alt-Score</div><div class='metric-value'>{int(df['Alternative_Credit_Score'].mean())}</div></div>", unsafe_allow_html=True)
with c3:
    prime_count = len(df[df['Risk_Tier'] == 'Low Risk (Prime)'])
    st.markdown(f"<div class='metric-card'><div class='metric-title'>Prime Customers</div><div class='metric-value tier-prime'>{prime_count:,}</div></div>", unsafe_allow_html=True)
with c4:
    subprime_count = len(df[df['Risk_Tier'] == 'High Risk (Subprime)'])
    st.markdown(f"<div class='metric-card'><div class='metric-title'>Subprime Customers</div><div class='metric-value tier-subprime'>{subprime_count:,}</div></div>", unsafe_allow_html=True)

st.markdown("<h3 style='color:#f8fafc; font-size:1.1rem; text-transform:uppercase; letter-spacing:0.05em; margin-top:2rem;'>Individual Underwriter Profile</h3>", unsafe_allow_html=True)

# Customer Lookup
customer_list = df['Customer_ID'].tolist()
selected_customer = st.selectbox("Search Customer ID (e.g., USR-000001):", customer_list)

if selected_customer:
    user_data = df[df['Customer_ID'] == selected_customer].iloc[0]
    
    score = user_data['Alternative_Credit_Score']
    tier = user_data['Risk_Tier']
    
    # Determine color based on tier
    if "Prime" in tier and "Near" not in tier:
        tier_color = "#10b981" # Green
    elif "Near Prime" in tier:
        tier_color = "#facc15" # Yellow
    else:
        tier_color = "#ef4444" # Red

    col_score, col_explain = st.columns([1, 2], gap="large")
    
    with col_score:
        st.markdown(f"""
        <div style='background:#1e293b; border:1px solid #334155; border-radius:6px; padding:2rem; text-align:center;'>
            <div style='color:#94a3b8; font-size:0.9rem; font-weight:600; text-transform:uppercase; letter-spacing:0.05em; margin-bottom:1rem;'>Generated Alt-Score</div>
            <div style='color:{tier_color}; font-size:4rem; font-weight:700; line-height:1;'>{score}</div>
            <div style='color:#f8fafc; font-size:1.1rem; font-weight:600; margin-top:1rem;'>{tier}</div>
            <div style='color:#94a3b8; font-size:0.8rem; margin-top:0.5rem;'>Scale: 300 - 850</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Professional Action Button Simulation
        if score >= 650:
            st.markdown("<div class='alert-box alert-approve'>DECISION: APPROVED - PRIME CREDIT RISK</div>", unsafe_allow_html=True)
        elif score >= 550:
            st.markdown("<div class='alert-box alert-review'>DECISION: MANUAL REVIEW REQUIRED</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='alert-box alert-reject'>DECISION: REJECTED - HIGH DEFAULT PROBABILITY</div>", unsafe_allow_html=True)
            
        # Professional Executive Insights
        insights = []
        if user_data['E_Wallet_Savings_KES'] > portfolio_averages['E_Wallet_Savings_KES']:
            insights.append("<span style='color:#34d399;'>Positive Factor:</span> E-Wallet savings exceed portfolio median.")
        if user_data['Betting_Transactions_Monthly'] > portfolio_averages['Betting_Transactions_Monthly']:
            insights.append("<span style='color:#ef4444;'>Risk Factor:</span> Betting transaction frequency is above acceptable threshold.")
        if user_data['Utility_Payment_Consistency'] < portfolio_averages['Utility_Payment_Consistency']:
            insights.append("<span style='color:#ef4444;'>Risk Factor:</span> Irregular utility payment history detected.")
        if user_data['Monthly_Inflow_KES'] < portfolio_averages['Monthly_Inflow_KES'] and score < 550:
            insights.append("<span style='color:#ef4444;'>Risk Factor:</span> Low monthly cash inflow limits repayment capacity.")
            
        if insights:
            st.markdown("<div style='background:#0f172a; padding:1.25rem; border-radius:4px; margin-top:1rem; border:1px solid #334155;'><div style='color:#94a3b8; font-size:0.8rem; text-transform:uppercase; font-weight:bold; margin-bottom:0.75rem;'>Automated Risk Summary:</div><div style='font-size:0.85rem; color:#e2e8f0; line-height:1.8;'>" + "<br>".join(insights) + "</div></div>", unsafe_allow_html=True)

    with col_explain:
        st.markdown("<h4 style='color:#f8fafc; font-size:0.9rem; text-transform:uppercase; margin-bottom:1rem;'>Credit Impact Analysis: Behavioral Drivers</h4>", unsafe_allow_html=True)
        
        # Prepare comparison data
        metrics = ['Monthly Inflow', 'Network Tenure', 'Utility Consistency', 'Airtime Volume', 'Betting Frequency', 'Savings Balance']
        user_vals = [
            user_data['Monthly_Inflow_KES'], 
            user_data['SIM_Tenure_Days'], 
            user_data['Utility_Payment_Consistency'] * 100, 
            user_data['Airtime_Purchases_Monthly'], 
            user_data['Betting_Transactions_Monthly'], 
            user_data['E_Wallet_Savings_KES']
        ]
        avg_vals = [
            portfolio_averages['Monthly_Inflow_KES'], 
            portfolio_averages['SIM_Tenure_Days'], 
            portfolio_averages['Utility_Payment_Consistency'] * 100, 
            portfolio_averages['Airtime_Purchases_Monthly'], 
            portfolio_averages['Betting_Transactions_Monthly'], 
            portfolio_averages['E_Wallet_Savings_KES']
        ]
        
        # Formatted Actual Values for Display
        formatted_user_vals = [f"KES {user_vals[0]:,.0f}", f"{user_vals[1]:.0f} Days", f"{user_vals[2]:.1f}%", f"{user_vals[3]:.0f}", f"{user_vals[4]:.0f}", f"KES {user_vals[5]:,.0f}"]
        formatted_avg_vals = [f"KES {avg_vals[0]:,.0f}", f"{avg_vals[1]:.0f} Days", f"{avg_vals[2]:.1f}%", f"{avg_vals[3]:.0f}", f"{avg_vals[4]:.0f}", f"KES {avg_vals[5]:,.0f}"]
        
        # Calculate Credit Impact Score (Diverging Logic)
        # Positive X = Good for credit. Negative X = Bad for credit.
        higher_is_better = [True, True, True, True, False, True] # Betting is the only one where higher is worse
        
        impact_data = []
        colors = []
        for i in range(len(metrics)):
            # Calculate standard percentage difference from the median
            if avg_vals[i] == 0:
                raw_diff = 0
            else:
                raw_diff = ((user_vals[i] - avg_vals[i]) / avg_vals[i]) * 100
            
            # Cap the difference for visual charting purposes to avoid massive outliers ruining the scale
            raw_diff = max(min(raw_diff, 150), -100) 
            
            # Determine Impact Direction
            if higher_is_better[i]:
                impact_score = raw_diff
            else:
                impact_score = -raw_diff # Invert logic for betting (High betting = Negative impact)
                
            impact_data.append(impact_score)
            colors.append("#10b981" if impact_score >= 0 else "#ef4444")
        
        tab1, tab2 = st.tabs(["Visual Benchmark", "Financial Data Matrix"])
        
        with tab1:
            st.markdown("<p style='color:#94a3b8; font-size:0.85rem;'>Displays how this applicant's behaviors positively (Right) or negatively (Left) influence their credit score compared to the median portfolio baseline.</p>", unsafe_allow_html=True)
            
            # Build the Diverging Bar Chart
            fig = go.Figure()
            
            fig.add_trace(go.Bar(
                y=metrics,
                x=impact_data,
                orientation='h',
                marker_color=colors,
                text=[f"{'Positive' if val >= 0 else 'Negative'} Driver" for val in impact_data],
                hovertext=[f"Applicant Data: {u}<br>Portfolio Median: {a}" for u, a in zip(formatted_user_vals, formatted_avg_vals)],
                hoverinfo="text"
            ))
            
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                xaxis=dict(
                    title="Credit Impact (% Variance from Baseline)", 
                    showgrid=True, gridcolor='#334155', zeroline=True, zerolinecolor='#94a3b8', zerolinewidth=2,
                    tickfont=dict(color='#94a3b8')
                ),
                yaxis=dict(title="", showgrid=False, tickfont=dict(color='#f8fafc', size=12)),
                margin=dict(l=0, r=0, t=20, b=0),
                height=350,
                showlegend=False
            )
            
            # Add annotations for clarity
            fig.add_annotation(x=50, y=5.5, text="Stronger Credit Profile →", showarrow=False, font=dict(color="#10b981", size=10))
            fig.add_annotation(x=-50, y=5.5, text="← Higher Credit Risk", showarrow=False, font=dict(color="#ef4444", size=10))
            
            st.plotly_chart(fig, use_container_width=True)
            
        with tab2:
            st.markdown("<p style='color:#94a3b8; font-size:0.85rem;'>Absolute behavioral values against the median portfolio benchmark.</p>", unsafe_allow_html=True)
            raw_data_df = pd.DataFrame({
                "Behavioral Parameter": metrics,
                "Applicant Value": formatted_user_vals,
                "Benchmark Target": formatted_avg_vals
            })
            st.table(raw_data_df)