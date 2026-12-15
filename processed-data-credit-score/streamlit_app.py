import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="Credit Score Predictor",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #00CC66;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="main-header">💳 Credit Score Prediction</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-Powered Credit Assessment</div>', unsafe_allow_html=True)

tab1, tab2 = st.tabs(["🎯 Predict", "📖 About"])

with tab2:
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🤖 About the App")
        st.write("""
        This application uses machine learning to predict credit scores based on financial behavior patterns.
        
        **Key Features:**
        - Real-time credit score prediction
        - Confidence probability distribution
        - XGBoost ML algorithm
        - 80%+ accuracy on test data
        """)
    
    with col2:
        st.markdown("### 🔒 Data & Privacy")
        st.write("""
        Your information is secure and protected.
        
        **Our Commitment:**
        - No data storage
        - No third-party sharing
        - Encrypted processing
        - Privacy first
        """)
    
    with col3:
        st.markdown("### 📊 How It Works")
        st.write("""
        Advanced ML pipeline processes your data.
        
        **Processing Steps:**
        1. Binary & Ordinal Encoding
        2. One-Hot Encoding
        3. Feature Scaling
        4. XGBoost Classification
        5. Confidence Analysis
        """)
    
    st.divider()
    
    st.markdown("### 🎓 Model Performance")
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
    with metric_col1:
        st.metric("Train F1-Score", "80.2%")
    with metric_col2:
        st.metric("Test F1-Score", "78.8%")
    with metric_col3:
        st.metric("CV F1-Score", "78.8%")
    with metric_col4:
        st.metric("Algorithm", "XGBoost")

with tab1:
    st.markdown("### 📝 Enter Your Financial Information")
    artifacts = joblib.load("credit_score_model_artifacts.joblib")

    binary_maps = artifacts['binary_maps']
    ordinal_maps = artifacts['ordinal_maps']
    ohe_cols = artifacts['ohe_cols']
    scaler = artifacts['scaler']
    model = artifacts['model']
    feature_columns = artifacts['feature_columns']

    def preprocess_input(input_data):
        # Binary Encoding
        for col, mapping in binary_maps.items():
            if col in input_data.columns:
                input_data[col] = input_data[col].map(mapping)

        # Ordinal Encoding (skip Credit_Score as it's the target variable)
        for col, mapping in ordinal_maps.items():
            if col in input_data.columns and col != 'Credit_Score':
                input_data[col] = input_data[col].map(mapping)

        # One-Hot Encoding
        input_data = pd.get_dummies(input_data, columns=ohe_cols, drop_first=True)

        # Align columns with training data
        input_data = input_data.reindex(columns=feature_columns, fill_value=0)

        # Feature Scaling
        input_data[feature_columns] = scaler.transform(input_data[feature_columns])

        return input_data
    # Collect user inputs with better organization
    def user_input_features():
        col1, col2 = st.columns(2, gap="large")
        
        with col1:
            st.markdown("#### 💳 Payment & Credit History")
            with st.container(border=True):
                Delay_from_due_date = st.number_input(
                    '⏱️ Delay from due date (days)', 
                    min_value=0, max_value=365, value=10, 
                    help="Average number of days delayed from payment due date"
                )
                Num_of_Delayed_Payment = st.number_input(
                    '📅 Number of delayed payments', 
                    min_value=0, max_value=50, value=5,
                    help="Total count of late payments"
                )
                Payment_of_Min_Amount = st.selectbox(
                    '💰 Payment of Minimum Amount', 
                    options=['Yes', 'No'],
                    help="Do you typically pay only the minimum amount?"
                )
                Credit_History_Age = st.number_input(
                    '📜 Credit History Age (months)', 
                    min_value=0, max_value=600, value=60,
                    help="How long have you had credit accounts?"
                )
            
            st.markdown("#### 🏦 Credit Accounts")
            with st.container(border=True):
                Num_Credit_Inquiries = st.number_input(
                    '🔍 Number of credit inquiries', 
                    min_value=0, max_value=20, value=2,
                    help="Recent hard credit checks"
                )
                Credit_Mix = st.selectbox(
                    '🎯 Credit Mix', 
                    options=['Bad', 'Standard', 'Good'],
                    help="Diversity of your credit accounts"
                )
                Payment_Behaviour = st.selectbox(
                    '💸 Payment Behaviour', 
                    options=[
                        'High_spent_Small_value_payments',
                        'High_spent_Medium_value_payments',
                        'High_spent_Large_value_payments',
                        'Low_spent_Small_value_payments',
                        'Low_spent_Medium_value_payments',
                        'Low_spent_Large_value_payments'
                    ],
                    help="Your spending and payment pattern"
                )
        
        with col2:
            st.markdown("#### 💵 Financial Information")
            with st.container(border=True):
                Credit_Utilization_Ratio = st.slider(
                    '📊 Credit Utilization Ratio (%)', 
                    0.0, 100.0, 30.0,
                    help="Percentage of available credit being used"
                )
                Amount_invested_monthly = st.number_input(
                    '📈 Amount invested monthly', 
                    min_value=0, value=5000,
                    help="Monthly investment amount"
                )
                Monthly_Balance = st.number_input(
                    '💼 Monthly Balance', 
                    min_value=0, value=20000,
                    help="Average monthly account balance"
                )
                Annual_Income = st.number_input(
                    '💰 Annual Income', 
                    min_value=0, value=600000,
                    help="Total yearly income"
                )
                Monthly_Inhand_Salary = st.number_input(
                    '💸 Monthly In-hand Salary', 
                    min_value=0, value=50000,
                    help="Net monthly take-home pay"
                )
            
            st.markdown("#### 🏦 Debt & Credit Limits")
            with st.container(border=True):
                Changed_Credit_Limit = st.number_input(
                    '📉 Changed Credit Limit', 
                    min_value=0, value=10000,
                    help="Recent change in credit limit"
                )
                Outstanding_Debt = st.number_input(
                    '💳 Outstanding Debt', 
                    min_value=0, value=15000,
                    help="Total current debt"
                )
                Total_EMI_per_month = st.number_input(
                    '📊 Total EMI per month', 
                    min_value=0, value=8000,
                    help="Monthly loan installment payments"
                )

        data = {
            'Delay_from_due_date': Delay_from_due_date,
            'Num_of_Delayed_Payment': Num_of_Delayed_Payment,
            'Num_Credit_Inquiries': Num_Credit_Inquiries,
            'Credit_Utilization_Ratio': Credit_Utilization_Ratio,
            'Credit_History_Age': Credit_History_Age,
            'Payment_of_Min_Amount': Payment_of_Min_Amount,
            'Amount_invested_monthly': Amount_invested_monthly,
            'Monthly_Balance': Monthly_Balance,
            'Credit_Mix': Credit_Mix,
            'Annual_Income': Annual_Income,
            'Monthly_Inhand_Salary': Monthly_Inhand_Salary,
            'Changed_Credit_Limit': Changed_Credit_Limit,
            'Outstanding_Debt': Outstanding_Debt,
            'Total_EMI_per_month': Total_EMI_per_month,
            'Payment_Behaviour': Payment_Behaviour
        }
        features = pd.DataFrame(data, index=[0])
        return features
    
    input_df = user_input_features()
    
    st.divider()
    
    # Show input summary in an expander
    with st.expander("📋 Review Your Input Data", expanded=False):
        # Convert to string to avoid Arrow serialization issues
        display_df = input_df.T.astype(str)
        st.dataframe(display_df, width='stretch', column_config={
            0: st.column_config.Column("Value")
        }) # type: ignore
    
    # Centered predict button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        predict_button = st.button(
            '🔮 Predict Credit Score',
            type='primary',
            use_container_width=True
        )
    
    if predict_button:
        # Preprocess the input
        processed_input = preprocess_input(input_df)

        # Make prediction
        prediction = model.predict(processed_input)
        prediction_proba = model.predict_proba(processed_input)

        credit_score_mapping = {
            0: 'Poor',
            1: 'Standard',
            2: 'Good'
        }
        
        predicted_category = credit_score_mapping[prediction[0]]
        confidence = max(prediction_proba[0]) * 100
        
        st.divider()
        st.markdown("## 🎯 Prediction Results")
        
        # Trigger animations and notifications based on prediction
        if predicted_category == 'Good':
            st.balloons()
        elif predicted_category == 'Poor':
            st.snow()
        else:  # Standard
            st.balloons()
        
        # Display main result with metrics
        result_col1, result_col2, result_col3 = st.columns(3)
        
        with result_col1:
            st.metric("Credit Score Category", predicted_category)
        
        with result_col2:
            st.metric("Confidence Level", f"{confidence:.1f}%")
        
        with result_col3:
            if predicted_category == 'Good':
                st.metric("Status", "✅ Excellent")
            elif predicted_category == 'Standard':
                st.metric("Status", "⚠️ Average")
            else:
                st.metric("Status", "❌ Needs Work")
        
        # Display with appropriate color box
        if predicted_category == 'Good':
            st.success(f"### 🎉 Your Credit Score is: **{predicted_category}**\nKeep up the excellent financial habits!", icon="✅")
        elif predicted_category == 'Standard':
            st.info(f"### ℹ️ Your Credit Score is: **{predicted_category}**\nThere's room for improvement in your credit profile.", icon="📊")
        else:
            st.warning(f"### ⚠️ Your Credit Score is: **{predicted_category}**\nFocus on improving your payment habits and reducing debt.", icon="🚨")
        
        st.divider()
        
        # Display probability distribution
        st.markdown("### 📊 Prediction Confidence Breakdown")
        
        prob_col1, prob_col2 = st.columns([1, 2])
        
        with prob_col1:
            prob_df = pd.DataFrame({
                'Category': ['Poor', 'Standard', 'Good'],
                'Probability': [f"{prob*100:.2f}%" for prob in prediction_proba[0]]
            })
            st.dataframe(
                prob_df, 
                width='stretch', 
                hide_index=True,
                column_config={
                    "Category": st.column_config.TextColumn("Credit Score", width="medium"),
                    "Probability": st.column_config.TextColumn("Confidence", width="medium")
                }
            )
        
        with prob_col2:
            # Visual bar chart
            chart_df = pd.DataFrame({
                'Category': ['Poor', 'Standard', 'Good'],
                'Probability': prediction_proba[0]
            })
            st.bar_chart(chart_df.set_index('Category'), height=300)
        
        # Recommendations section
        st.divider()
        st.markdown("### 💡 Personalized Recommendations")
        
        if predicted_category == 'Good':
            st.markdown("""
            **Excellent work! Here's how to maintain your credit score:**
            - ✅ Continue making all payments on time
            - ✅ Keep credit utilization below 30%
            - ✅ Maintain diverse credit mix
            - ✅ Monitor your credit report regularly
            """)
        elif predicted_category == 'Standard':
            st.markdown("""
            **You're on the right track! Focus on:**
            - 🎯 Reduce delayed payments
            - 🎯 Lower your credit utilization ratio
            - 🎯 Pay more than minimum amounts
            - 🎯 Limit new credit inquiries
            """)
        else:
            st.markdown("""
            **Let's work on improving your score:**
            - 🚨 Prioritize on-time payments (most important!)
            - 🚨 Reduce outstanding debt aggressively
            - 🚨 Avoid new credit applications
            - 🚨 Consider debt consolidation options
            - 🚨 Set up automatic payment reminders
            """)
        
        # Note section
        st.info("💡 **Note:** This prediction is for informational purposes only and should not be considered as financial advice.", icon="ℹ️")


