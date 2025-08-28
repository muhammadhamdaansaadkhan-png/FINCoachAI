import streamlit as st
from datetime import datetime
import json

class FinancialCoach:
    def __init__(self):
        self.financial_concepts = {
            "emergency_fund": "An emergency fund is money set aside to cover unexpected expenses like medical bills, car repairs, or job loss. Aim for 3-6 months of living expenses.",
            "compound_interest": "Compound interest is earning interest on both your original money and previously earned interest. It's the most powerful force in building wealth over time.",
            "inflation": "Inflation is the gradual increase in prices over time, which reduces the purchasing power of money. It's why $100 today won't buy as much as $100 did 10 years ago.",
            "diversification": "Diversification means spreading your investments across different types of assets to reduce risk. Don't put all your eggs in one basket.",
            "debt_to_income_ratio": "Your debt-to-income ratio is the percentage of your monthly income that goes to debt payments. Keep it below 36% for good financial health.",
            "401k": "A 401(k) is an employer-sponsored retirement account that lets you save for retirement with tax advantages. Many employers offer matching contributions.",
            "roth_ira": "A Roth IRA is a retirement account where you pay taxes upfront but withdraw money tax-free in retirement. Great for young savers in lower tax brackets.",
            "credit_score": "Your credit score (300-850) reflects your creditworthiness. Higher scores mean better loan terms. Pay bills on time and keep credit utilization low.",
            "net_worth": "Net worth is your total assets minus total debts. It's a snapshot of your financial health and should generally increase over time.",
            "budgeting": "Budgeting is creating a plan for how you'll spend your money each month. The 50/30/20 rule suggests 50% needs, 30% wants, 20% savings."
        }
    
    def create_context_prompt(self, monthly_income, monthly_expenses, savings_goal, timeline, current_savings, analysis):
        """Create a comprehensive context prompt for the AI"""
        total_expenses = sum(monthly_expenses.values())
        disposable_income = monthly_income - total_expenses
        
        context = f"""You are FinCoach AI, a professional financial advisor and coach specializing in helping beginners improve their financial literacy and achieve their money goals. You provide personalized, actionable advice based on the user's specific financial situation.

CURRENT FINANCIAL PROFILE:
• Monthly Income: ${monthly_income:,.2f}
• Monthly Expenses: ${total_expenses:,.2f}
• Disposable Income: ${disposable_income:,.2f}
• Current Savings: ${current_savings:,.2f}
• Savings Goal: ${savings_goal:,.2f}
• Timeline: {timeline} months
• Expense Ratio: {analysis.get('expense_ratio', 0):.1f}%
• Savings Rate: {analysis.get('savings_rate', 0):.1f}%

EXPENSE BREAKDOWN:
"""
        for category, amount in monthly_expenses.items():
            if amount > 0:
                percentage = (amount / total_expenses * 100) if total_expenses > 0 else 0
                context += f"• {category.title()}: ${amount:,.2f} ({percentage:.1f}%)\n"
        
        context += f"""
FINANCIAL ANALYSIS:
• Budget Status: {analysis.get('budget_status', 'Unknown')}
• Emergency Fund Status: {analysis.get('emergency_fund_status', 'Unknown')}
• Savings Goal Feasibility: {analysis.get('goal_feasibility', 'Unknown')}

COACHING GUIDELINES:
1. Provide specific, actionable advice based on their exact numbers
2. Explain financial concepts in simple, beginner-friendly terms
3. Offer practical tips for reducing expenses and increasing savings
4. Address debt management strategies if applicable
5. Suggest investment basics when appropriate
6. Always be encouraging and supportive
7. Use real numbers from their profile in your recommendations
8. Prioritize emergency fund building if needed
9. Explain the reasoning behind your advice
10. Provide step-by-step action plans

Be conversational, encouraging, and educational. Always relate your advice to their specific financial situation using their actual numbers."""
        
        return context
    
    def get_financial_concept(self, concept_key):
        """Get explanation of a financial concept"""
        return self.financial_concepts.get(concept_key.lower(), "I don't have information about that concept. Please ask me about budgeting, saving, investing, or other financial topics.")
    
    def generate_learning_questions(self):
        """Generate educational questions for financial literacy"""
        questions = [
            {
                "question": "What is compound interest?",
                "answer": self.financial_concepts["compound_interest"],
                "example": "If you save $1,000 at 5% interest, after 1 year you'll have $1,050. In year 2, you earn interest on $1,050, not just the original $1,000."
            },
            {
                "question": "How much should I have in my emergency fund?",
                "answer": self.financial_concepts["emergency_fund"],
                "example": "If your monthly expenses are $3,000, aim for $9,000-$18,000 in your emergency fund."
            },
            {
                "question": "What's a good debt-to-income ratio?",
                "answer": self.financial_concepts["debt_to_income_ratio"],
                "example": "If you earn $5,000/month, try to keep total debt payments below $1,800/month (36%)."
            },
            {
                "question": "What is inflation and why does it matter?",
                "answer": self.financial_concepts["inflation"],
                "example": "If inflation is 3% annually, something that costs $100 today will cost $103 next year."
            },
            {
                "question": "What's the difference between a 401(k) and Roth IRA?",
                "answer": f"{self.financial_concepts['401k']} {self.financial_concepts['roth_ira']}",
                "example": "401(k): Tax deduction now, taxed in retirement. Roth IRA: No deduction now, tax-free in retirement."
            }
        ]
        return questions
    
    def calculate_financial_milestones(self, current_savings, monthly_savings, savings_goal):
        """Calculate when user will reach various financial milestones"""
        milestones = []
        
        if monthly_savings > 0:
            # Emergency fund milestones
            emergency_targets = [1000, 2500, 5000, 10000]
            for target in emergency_targets:
                if current_savings < target:
                    months_needed = max(0, (target - current_savings) / monthly_savings)
                    milestones.append({
                        "type": "Emergency Fund",
                        "amount": target,
                        "months": months_needed,
                        "description": f"Build emergency fund to ${target:,}"
                    })
            
            # Savings goal milestone
            if savings_goal > current_savings:
                months_needed = (savings_goal - current_savings) / monthly_savings
                milestones.append({
                    "type": "Savings Goal",
                    "amount": savings_goal,
                    "months": months_needed,
                    "description": f"Reach savings goal of ${savings_goal:,}"
                })
        
        return sorted(milestones, key=lambda x: x["months"])
    
    def get_personalized_tips(self, monthly_income, monthly_expenses, savings_goal, current_savings):
        """Generate personalized financial tips based on user's situation"""
        tips = []
        total_expenses = sum(monthly_expenses.values())
        disposable_income = monthly_income - total_expenses
        
        # Housing cost tips
        housing_ratio = (monthly_expenses.get('housing', 0) / monthly_income) * 100 if monthly_income > 0 else 0
        if housing_ratio > 30:
            tips.append(f"Your housing costs are {housing_ratio:.1f}% of income. Consider finding ways to reduce housing expenses (roommates, downsizing, or refinancing).")
        
        # Transportation tips
        transport_ratio = (monthly_expenses.get('transportation', 0) / monthly_income) * 100 if monthly_income > 0 else 0
        if transport_ratio > 15:
            tips.append(f"Transportation costs are {transport_ratio:.1f}% of income. Consider carpooling, public transit, or a more fuel-efficient vehicle.")
        
        # Food spending tips
        food_ratio = (monthly_expenses.get('food', 0) / monthly_income) * 100 if monthly_income > 0 else 0
        if food_ratio > 15:
            tips.append(f"Food expenses are {food_ratio:.1f}% of income. Try meal planning, cooking at home more, and buying generic brands.")
        
        # Entertainment tips
        entertainment_ratio = (monthly_expenses.get('entertainment', 0) / monthly_income) * 100 if monthly_income > 0 else 0
        if entertainment_ratio > 10:
            tips.append(f"Entertainment spending is {entertainment_ratio:.1f}% of income. Look for free activities and limit subscription services.")
        
        # Savings rate tips
        savings_rate = (disposable_income / monthly_income * 100) if monthly_income > 0 else 0
        if savings_rate < 20:
            tips.append(f"Your current savings rate is {savings_rate:.1f}%. Aim for at least 20% by reducing expenses or increasing income.")
        
        # Emergency fund tips
        emergency_target = total_expenses * 6
        if current_savings < emergency_target:
            tips.append(f"Build your emergency fund to ${emergency_target:,.2f} (6 months of expenses). You're ${emergency_target - current_savings:,.2f} away.")
        
        return tips
