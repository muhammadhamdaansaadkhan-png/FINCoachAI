import streamlit as st
import os
from financial_coach import FinancialCoach
from budget_analyzer import BudgetAnalyzer
from api_handler import APIHandler
import json
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Initialize session state variables
def init_session_state():
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'api_key' not in st.session_state:
        # Check for environment variable first
        st.session_state.api_key = os.environ.get('OPENROUTER_API_KEY', '')
    if 'api_provider' not in st.session_state:
        st.session_state.api_provider = "openrouter"
    if 'monthly_income' not in st.session_state:
        st.session_state.monthly_income = 0.0
    if 'monthly_expenses' not in st.session_state:
        st.session_state.monthly_expenses = {}
    if 'savings_goal' not in st.session_state:
        st.session_state.savings_goal = 0.0
    if 'savings_timeline' not in st.session_state:
        st.session_state.savings_timeline = 12
    if 'current_savings' not in st.session_state:
        st.session_state.current_savings = 0.0
    if 'financial_profile' not in st.session_state:
        st.session_state.financial_profile = {}

def main():
    st.set_page_config(
        page_title="FinCoach AI - Your Personal Financial Coach",
        page_icon="💰",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    init_session_state()
    
    # Initialize components
    coach = FinancialCoach()
    budget_analyzer = BudgetAnalyzer()
    api_handler = APIHandler()
    
    # Header
    st.title("💰 FinCoach AI")
    st.markdown("### Your Personal Financial Coach & Budgeting Assistant")
    st.markdown("---")
    
    # Sidebar for financial inputs
    with st.sidebar:
        st.header("📊 Your Financial Profile")
        
        # API Configuration
        st.subheader("🔑 API Configuration")
        api_provider = st.selectbox(
            "Choose LLM Provider",
            ["openrouter", "huggingface", "groq", "together"],
            index=0
        )
        st.session_state.api_provider = api_provider
        
        # Show API key status
        if st.session_state.api_key:
            if os.environ.get('OPENROUTER_API_KEY'):
                st.success("✅ Using OpenRouter API key from environment")
            else:
                st.success("✅ API key configured")
        else:
            st.warning("⚠️ API key needed for AI responses")
        
        api_key = st.text_input(
            "API Key (Optional if using OpenRouter)",
            type="password",
            value=st.session_state.api_key if not os.environ.get('OPENROUTER_API_KEY') else "",
            help="Enter your API key for the selected provider. OpenRouter key is pre-configured.",
            placeholder="sk-or-v1-..." if api_provider == "openrouter" else "Enter your API key"
        )
        if api_key:
            st.session_state.api_key = api_key
        
        # Test API connection button
        if st.button("Test API Connection", help="Test if the API key works with the selected provider"):
            if st.session_state.api_key:
                with st.spinner("Testing API connection..."):
                    is_working = api_handler.test_api_connection(st.session_state.api_provider, st.session_state.api_key)
                    if is_working:
                        st.success("✅ API connection successful!")
                    else:
                        st.error("❌ API connection failed. Please check your API key.")
            else:
                st.error("Please enter an API key first.")
        
        st.markdown("---")
        
        # Monthly Income
        st.subheader("💵 Monthly Income")
        monthly_income = st.number_input(
            "Total Monthly Income ($)",
            min_value=0.0,
            value=st.session_state.monthly_income,
            step=100.0,
            help="Enter your total monthly income after taxes"
        )
        st.session_state.monthly_income = monthly_income
        
        # Monthly Expenses
        st.subheader("💸 Monthly Expenses")
        expense_categories = {
            "Housing (Rent/Mortgage)": st.number_input("Housing ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("housing", 0.0), step=50.0),
            "Food & Groceries": st.number_input("Food & Groceries ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("food", 0.0), step=25.0),
            "Transportation": st.number_input("Transportation ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("transportation", 0.0), step=25.0),
            "Utilities": st.number_input("Utilities ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("utilities", 0.0), step=25.0),
            "Entertainment": st.number_input("Entertainment ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("entertainment", 0.0), step=25.0),
            "Healthcare": st.number_input("Healthcare ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("healthcare", 0.0), step=25.0),
            "Debt Payments": st.number_input("Debt Payments ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("debt", 0.0), step=25.0),
            "Other": st.number_input("Other Expenses ($)", min_value=0.0, value=st.session_state.monthly_expenses.get("other", 0.0), step=25.0)
        }
        
        st.session_state.monthly_expenses = {
            "housing": expense_categories["Housing (Rent/Mortgage)"],
            "food": expense_categories["Food & Groceries"],
            "transportation": expense_categories["Transportation"],
            "utilities": expense_categories["Utilities"],
            "entertainment": expense_categories["Entertainment"],
            "healthcare": expense_categories["Healthcare"],
            "debt": expense_categories["Debt Payments"],
            "other": expense_categories["Other"]
        }
        
        total_expenses = sum(st.session_state.monthly_expenses.values())
        st.metric("Total Monthly Expenses", f"${total_expenses:,.2f}")
        
        # Savings Goal
        st.subheader("🎯 Savings Goal")
        savings_goal = st.number_input(
            "Target Savings Amount ($)",
            min_value=0.0,
            value=st.session_state.savings_goal,
            step=100.0,
            help="How much do you want to save?"
        )
        st.session_state.savings_goal = savings_goal
        
        savings_timeline = st.slider(
            "Timeline (months)",
            min_value=1,
            max_value=60,
            value=st.session_state.savings_timeline,
            help="In how many months do you want to reach your goal?"
        )
        st.session_state.savings_timeline = savings_timeline
        
        current_savings = st.number_input(
            "Current Savings ($)",
            min_value=0.0,
            value=st.session_state.current_savings,
            step=100.0,
            help="How much have you already saved?"
        )
        st.session_state.current_savings = current_savings
        
        # Calculate and display progress
        if savings_goal > 0:
            progress = min(current_savings / savings_goal, 1.0)
            st.progress(progress)
            st.metric("Progress", f"{progress * 100:.1f}%")
            
            remaining = max(savings_goal - current_savings, 0)
            if remaining > 0:
                monthly_needed = remaining / savings_timeline
                st.metric("Monthly Savings Needed", f"${monthly_needed:,.2f}")
    
    # Main content area - Add tabs for better organization
    tab1, tab2, tab3 = st.tabs(["💬 Chat", "📚 Learn", "📊 Analysis"])
    
    with tab1:
        st.subheader("💬 Chat with FinCoach AI")
        
        # Welcome message and sample questions
        if not st.session_state.chat_history:
            st.info("👋 Welcome to FinCoach AI! I'm here to help you with budgeting, saving, and building financial literacy. Fill out your financial profile in the sidebar and ask me anything!")
            
            st.markdown("**Sample questions to get started:**")
            sample_questions = [
                "How can I reduce my monthly expenses?",
                "What's the best way to build an emergency fund?",
                "How much should I be saving each month?",
                "What are some good investment options for beginners?",
                "How can I pay off my debt faster?",
                "What financial goals should I set for this year?"
            ]
            
            for i, question in enumerate(sample_questions):
                if st.button(f"💡 {question}", key=f"sample_{i}"):
                    st.session_state.temp_question = question
                    st.rerun()
        
        # Display chat history
        chat_container = st.container()
        with chat_container:
            for i, message in enumerate(st.session_state.chat_history):
                if message["role"] == "user":
                    st.markdown(f"**You:** {message['content']}")
                else:
                    st.markdown(f"**FinCoach AI:** {message['content']}")
                st.markdown("---")
        
        # User input
        default_input = st.session_state.get('temp_question', '')
        user_input = st.text_area(
            "Ask me anything about budgeting, saving, investing, or financial planning:",
            value=default_input,
            placeholder="e.g., How can I reduce my monthly expenses? What's the best way to build an emergency fund?",
            height=100
        )
        
        # Clear temp question after displaying
        if 'temp_question' in st.session_state:
            del st.session_state.temp_question
        
        col_send, col_clear = st.columns([1, 1])
        
        with col_send:
            if st.button("Send Message", type="primary"):
                if user_input and st.session_state.api_key:
                    # Generate financial analysis
                    analysis = budget_analyzer.analyze_budget(
                        st.session_state.monthly_income,
                        st.session_state.monthly_expenses,
                        st.session_state.savings_goal,
                        st.session_state.savings_timeline,
                        st.session_state.current_savings
                    )
                    
                    # Create context-aware prompt
                    context_prompt = coach.create_context_prompt(
                        st.session_state.monthly_income,
                        st.session_state.monthly_expenses,
                        st.session_state.savings_goal,
                        st.session_state.savings_timeline,
                        st.session_state.current_savings,
                        analysis
                    )
                    
                    # Get AI response
                    response = api_handler.get_ai_response(
                        user_input,
                        context_prompt,
                        st.session_state.api_provider,
                        st.session_state.api_key
                    )
                    
                    if response:
                        # Add to chat history
                        st.session_state.chat_history.append({
                            "role": "user",
                            "content": user_input,
                            "timestamp": datetime.now().isoformat()
                        })
                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": response,
                            "timestamp": datetime.now().isoformat()
                        })
                        st.rerun()
                    else:
                        st.error("Failed to get response from AI. Please check your API key and try again.")
                elif not st.session_state.api_key:
                    st.error("Please enter your API key in the sidebar.")
                else:
                    st.error("Please enter a message.")
        
        with col_clear:
            if st.button("Clear Chat"):
                st.session_state.chat_history = []
                st.rerun()
    
    with tab2:
        st.subheader("📚 Financial Learning Center")
        
        # Display financial concepts
        st.markdown("### Key Financial Concepts")
        
        # Generate learning questions
        learning_questions = coach.generate_learning_questions()
        
        for i, q_data in enumerate(learning_questions):
            with st.expander(f"❓ {q_data['question']}"):
                st.write(q_data['answer'])
                if 'example' in q_data:
                    st.info(f"**Example:** {q_data['example']}")
        
        # Financial tips based on user's profile
        if st.session_state.monthly_income > 0:
            st.markdown("### Personalized Tips")
            tips = coach.get_personalized_tips(
                st.session_state.monthly_income,
                st.session_state.monthly_expenses,
                st.session_state.savings_goal,
                st.session_state.current_savings
            )
            
            for tip in tips:
                st.write(f"💡 {tip}")
        
        # Financial milestones
        if st.session_state.monthly_income > 0:
            st.markdown("### Financial Milestones")
            total_expenses = sum(st.session_state.monthly_expenses.values())
            disposable_income = st.session_state.monthly_income - total_expenses
            
            if disposable_income > 0:
                milestones = coach.calculate_financial_milestones(
                    st.session_state.current_savings,
                    disposable_income * 0.8,  # Assume 80% of disposable income for savings
                    st.session_state.savings_goal
                )
                
                for milestone in milestones[:5]:  # Show top 5 milestones
                    st.write(f"🎯 {milestone['description']} - **{milestone['months']:.1f} months**")
    
    with tab3:
        st.subheader("📈 Budget Analysis")
        
        if st.session_state.monthly_income > 0:
            # Generate comprehensive analysis
            analysis = budget_analyzer.analyze_budget(
                st.session_state.monthly_income,
                st.session_state.monthly_expenses,
                st.session_state.savings_goal,
                st.session_state.savings_timeline,
                st.session_state.current_savings
            )
            
            # Display key metrics
            total_expenses = sum(st.session_state.monthly_expenses.values())
            disposable_income = st.session_state.monthly_income - total_expenses
            
            st.metric("Monthly Disposable Income", f"${disposable_income:,.2f}")
            st.metric("Expense Ratio", f"{analysis.get('expense_ratio', 0):.1f}%")
            st.metric("Savings Rate", f"{analysis.get('savings_rate', 0):.1f}%")
            
            # Budget breakdown with charts
            st.subheader("💰 Expense Breakdown")
            
            # Create expense data for visualization
            expense_data = []
            for category, amount in st.session_state.monthly_expenses.items():
                if amount > 0:
                    percentage = (amount / total_expenses * 100) if total_expenses > 0 else 0
                    expense_data.append({
                        'Category': category.title(),
                        'Amount': amount,
                        'Percentage': percentage
                    })
                    st.write(f"**{category.title()}:** ${amount:,.2f} ({percentage:.1f}%)")
            
            # Create pie chart
            if expense_data:
                df = pd.DataFrame(expense_data)
                fig = px.pie(df, values='Amount', names='Category', 
                           title='Monthly Expense Distribution')
                st.plotly_chart(fig, use_container_width=True)
                
                # Create bar chart for comparison
                fig_bar = px.bar(df, x='Category', y='Amount', 
                               title='Monthly Expenses by Category',
                               text='Amount')
                fig_bar.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
                st.plotly_chart(fig_bar, use_container_width=True)
            
            # Financial health indicators
            st.subheader("🏥 Financial Health")
            
            # Emergency fund status
            emergency_fund_target = total_expenses * 6
            emergency_fund_ratio = (st.session_state.current_savings / emergency_fund_target) if emergency_fund_target > 0 else 0
            
            if emergency_fund_ratio >= 1.0:
                st.success("✅ Emergency fund is well-funded!")
            elif emergency_fund_ratio >= 0.5:
                st.warning("⚠️ Emergency fund is partially funded")
            else:
                st.error("❌ Emergency fund needs attention")
            
            # Savings goal feasibility
            if st.session_state.savings_goal > 0:
                remaining = max(st.session_state.savings_goal - st.session_state.current_savings, 0)
                monthly_needed = remaining / st.session_state.savings_timeline if st.session_state.savings_timeline > 0 else 0
                
                if monthly_needed <= disposable_income:
                    st.success("✅ Savings goal is achievable!")
                elif monthly_needed <= disposable_income * 1.2:
                    st.warning("⚠️ Savings goal is challenging but possible")
                else:
                    st.error("❌ Savings goal may need adjustment")
            
            # Savings progress visualization
            if st.session_state.savings_goal > 0:
                st.subheader("📈 Savings Progress")
                
                # Create savings progress chart
                progress_data = {
                    'Category': ['Current Savings', 'Remaining Goal'],
                    'Amount': [st.session_state.current_savings, 
                              max(0, st.session_state.savings_goal - st.session_state.current_savings)]
                }
                
                df_progress = pd.DataFrame(progress_data)
                fig_progress = px.bar(df_progress, x='Category', y='Amount',
                                    title=f'Progress toward ${st.session_state.savings_goal:,.0f} Goal',
                                    text='Amount')
                fig_progress.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
                st.plotly_chart(fig_progress, use_container_width=True)
                
                # Monthly savings projection
                if disposable_income > 0:
                    remaining = max(0, st.session_state.savings_goal - st.session_state.current_savings)
                    months_to_goal = remaining / (disposable_income * 0.8) if disposable_income > 0 else 0
                    
                    if months_to_goal > 0:
                        projection_months = list(range(0, min(int(months_to_goal) + 1, 24)))
                        projected_savings = [st.session_state.current_savings + (month * disposable_income * 0.8) 
                                           for month in projection_months]
                        
                        df_projection = pd.DataFrame({
                            'Month': projection_months,
                            'Projected Savings': projected_savings
                        })
                        
                        fig_projection = px.line(df_projection, x='Month', y='Projected Savings',
                                               title='Savings Projection Over Time')
                        fig_projection.add_hline(y=st.session_state.savings_goal, 
                                               line_dash="dash", line_color="red",
                                               annotation_text="Goal")
                        st.plotly_chart(fig_projection, use_container_width=True)
            
            # Quick tips
            st.subheader("💡 Quick Tips")
            tips = analysis.get('recommendations', [])
            for tip in tips[:3]:  # Show top 3 tips
                st.write(f"• {tip}")
        else:
            st.info("Enter your financial information in the sidebar to see your budget analysis.")

if __name__ == "__main__":
    main()
