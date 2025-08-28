import streamlit as st
from typing import Dict, List, Tuple
import json
from datetime import datetime, timedelta

class BudgetAnalyzer:
    def __init__(self):
        self.expense_categories = {
            "housing": {"name": "Housing", "recommended_max": 30, "essential": True},
            "food": {"name": "Food & Groceries", "recommended_max": 15, "essential": True},
            "transportation": {"name": "Transportation", "recommended_max": 15, "essential": True},
            "utilities": {"name": "Utilities", "recommended_max": 10, "essential": True},
            "healthcare": {"name": "Healthcare", "recommended_max": 8, "essential": True},
            "debt": {"name": "Debt Payments", "recommended_max": 20, "essential": True},
            "entertainment": {"name": "Entertainment", "recommended_max": 10, "essential": False},
            "other": {"name": "Other", "recommended_max": 5, "essential": False}
        }
        
        self.savings_benchmarks = {
            "emergency_fund": {
                "months": 6,
                "description": "Emergency fund (6 months expenses)"
            },
            "retirement": {
                "percentage": 10,
                "description": "Retirement savings (10% of income)"
            },
            "general_savings": {
                "percentage": 20,
                "description": "Total savings rate (20% of income)"
            }
        }
    
    def analyze_budget(self, monthly_income: float, monthly_expenses: Dict[str, float], 
                      savings_goal: float, timeline: int, current_savings: float) -> Dict:
        """Comprehensive budget analysis"""
        analysis = {}
        
        # Basic calculations
        total_expenses = sum(monthly_expenses.values())
        disposable_income = monthly_income - total_expenses
        
        # Expense ratio and savings rate
        expense_ratio = (total_expenses / monthly_income * 100) if monthly_income > 0 else 0
        savings_rate = (disposable_income / monthly_income * 100) if monthly_income > 0 else 0
        
        analysis.update({
            "total_expenses": total_expenses,
            "disposable_income": disposable_income,
            "expense_ratio": expense_ratio,
            "savings_rate": savings_rate
        })
        
        # Budget status assessment
        analysis["budget_status"] = self._assess_budget_status(expense_ratio, savings_rate)
        
        # Category analysis
        analysis["category_analysis"] = self._analyze_expense_categories(monthly_income, monthly_expenses)
        
        # Emergency fund analysis
        analysis["emergency_fund_status"] = self._analyze_emergency_fund(total_expenses, current_savings)
        
        # Savings goal analysis
        analysis["goal_feasibility"] = self._analyze_savings_goal(
            savings_goal, timeline, current_savings, disposable_income
        )
        
        # Debt analysis
        analysis["debt_analysis"] = self._analyze_debt_situation(monthly_income, monthly_expenses)
        
        # Financial ratios
        analysis["financial_ratios"] = self._calculate_financial_ratios(monthly_income, monthly_expenses, current_savings)
        
        # Recommendations
        analysis["recommendations"] = self._generate_recommendations(
            monthly_income, monthly_expenses, savings_goal, timeline, current_savings, analysis
        )
        
        # Future projections
        analysis["projections"] = self._calculate_projections(disposable_income, savings_goal, timeline, current_savings)
        
        return analysis
    
    def _assess_budget_status(self, expense_ratio: float, savings_rate: float) -> str:
        """Assess overall budget health"""
        if expense_ratio <= 70 and savings_rate >= 20:
            return "Excellent - You're living well within your means with strong savings"
        elif expense_ratio <= 80 and savings_rate >= 15:
            return "Good - Solid financial foundation with room for improvement"
        elif expense_ratio <= 90 and savings_rate >= 10:
            return "Fair - Meeting basic needs but savings could be stronger"
        elif expense_ratio <= 100 and savings_rate >= 5:
            return "Concerning - Very tight budget with minimal savings"
        else:
            return "Critical - Expenses exceed income or no savings capacity"
    
    def _analyze_expense_categories(self, monthly_income: float, monthly_expenses: Dict[str, float]) -> Dict:
        """Analyze each expense category against benchmarks"""
        category_analysis = {}
        
        for category, amount in monthly_expenses.items():
            if category in self.expense_categories:
                category_info = self.expense_categories[category]
                percentage = (amount / monthly_income * 100) if monthly_income > 0 else 0
                recommended_max = category_info["recommended_max"]
                
                status = "optimal" if percentage <= recommended_max else "high"
                if percentage > recommended_max * 1.5:
                    status = "excessive"
                
                category_analysis[category] = {
                    "amount": amount,
                    "percentage": percentage,
                    "recommended_max": recommended_max,
                    "status": status,
                    "essential": category_info["essential"],
                    "overage": max(0, percentage - recommended_max)
                }
        
        return category_analysis
    
    def _analyze_emergency_fund(self, total_expenses: float, current_savings: float) -> str:
        """Analyze emergency fund adequacy"""
        if total_expenses == 0:
            return "Cannot assess - no expense data"
        
        months_covered = current_savings / total_expenses if total_expenses > 0 else 0
        
        if months_covered >= 6:
            return f"Excellent - {months_covered:.1f} months of expenses covered"
        elif months_covered >= 3:
            return f"Good - {months_covered:.1f} months covered, aim for 6 months"
        elif months_covered >= 1:
            return f"Fair - {months_covered:.1f} months covered, needs improvement"
        else:
            return "Critical - Emergency fund is insufficient"
    
    def _analyze_savings_goal(self, savings_goal: float, timeline: int, current_savings: float, disposable_income: float) -> str:
        """Analyze savings goal feasibility"""
        if savings_goal <= current_savings:
            return "Already achieved - Consider setting a new goal"
        
        remaining = savings_goal - current_savings
        monthly_needed = remaining / timeline if timeline > 0 else 0
        
        if monthly_needed <= 0:
            return "No timeline specified"
        elif monthly_needed <= disposable_income * 0.8:
            return f"Highly achievable - Need ${monthly_needed:.2f}/month ({monthly_needed/disposable_income*100:.1f}% of disposable income)"
        elif monthly_needed <= disposable_income:
            return f"Achievable with discipline - Need ${monthly_needed:.2f}/month ({monthly_needed/disposable_income*100:.1f}% of disposable income)"
        elif monthly_needed <= disposable_income * 1.2:
            return f"Challenging - Need ${monthly_needed:.2f}/month, may require expense cuts"
        else:
            return f"Unrealistic - Need ${monthly_needed:.2f}/month, significantly exceeds disposable income"
    
    def _analyze_debt_situation(self, monthly_income: float, monthly_expenses: Dict[str, float]) -> Dict:
        """Analyze debt situation"""
        debt_payments = monthly_expenses.get("debt", 0)
        debt_ratio = (debt_payments / monthly_income * 100) if monthly_income > 0 else 0
        
        if debt_ratio == 0:
            status = "Excellent - No debt payments"
        elif debt_ratio <= 15:
            status = "Good - Manageable debt load"
        elif debt_ratio <= 25:
            status = "Fair - Moderate debt burden"
        elif debt_ratio <= 35:
            status = "Concerning - High debt payments"
        else:
            status = "Critical - Excessive debt burden"
        
        return {
            "monthly_payments": debt_payments,
            "debt_ratio": debt_ratio,
            "status": status,
            "recommended_max": 20
        }
    
    def _calculate_financial_ratios(self, monthly_income: float, monthly_expenses: Dict[str, float], current_savings: float) -> Dict:
        """Calculate key financial ratios"""
        total_expenses = sum(monthly_expenses.values())
        housing_costs = monthly_expenses.get("housing", 0)
        
        return {
            "housing_ratio": (housing_costs / monthly_income * 100) if monthly_income > 0 else 0,
            "debt_to_income": (monthly_expenses.get("debt", 0) / monthly_income * 100) if monthly_income > 0 else 0,
            "savings_to_income": ((monthly_income - total_expenses) / monthly_income * 100) if monthly_income > 0 else 0,
            "emergency_fund_ratio": (current_savings / total_expenses) if total_expenses > 0 else 0
        }
    
    def _generate_recommendations(self, monthly_income: float, monthly_expenses: Dict[str, float], 
                                savings_goal: float, timeline: int, current_savings: float, analysis: Dict) -> List[str]:
        """Generate personalized recommendations"""
        recommendations = []
        
        # Budget optimization recommendations
        category_analysis = analysis.get("category_analysis", {})
        for category, data in category_analysis.items():
            if data["status"] == "excessive":
                recommendations.append(
                    f"Reduce {self.expense_categories[category]['name']} spending by ${data['overage'] * monthly_income / 100:.2f}/month "
                    f"(currently {data['percentage']:.1f}%, recommended max {data['recommended_max']}%)"
                )
        
        # Emergency fund recommendations
        emergency_status = analysis.get("emergency_fund_status", "")
        if "Critical" in emergency_status or "Fair" in emergency_status:
            target_emergency = sum(monthly_expenses.values()) * 6
            needed = target_emergency - current_savings
            recommendations.append(
                f"Build emergency fund to ${target_emergency:,.2f} (${needed:,.2f} more needed)"
            )
        
        # Savings goal recommendations
        goal_feasibility = analysis.get("goal_feasibility", "")
        if "Unrealistic" in goal_feasibility:
            recommendations.append(
                f"Consider extending savings timeline or reducing target amount for more realistic goal"
            )
        elif "Challenging" in goal_feasibility:
            recommendations.append(
                f"Focus on expense reduction to free up more money for savings goal"
            )
        
        # Debt recommendations
        debt_analysis = analysis.get("debt_analysis", {})
        if debt_analysis.get("debt_ratio", 0) > 25:
            recommendations.append(
                f"Consider debt consolidation or aggressive payoff strategy (debt ratio is {debt_analysis['debt_ratio']:.1f}%)"
            )
        
        # Income optimization
        savings_rate = analysis.get("savings_rate", 0)
        if savings_rate < 10:
            recommendations.append(
                f"Explore income-boosting opportunities (side hustle, skills development, job change)"
            )
        
        # Automation recommendations
        disposable_income = analysis.get("disposable_income", 0)
        if disposable_income > 0:
            recommendations.append(
                f"Automate savings of ${disposable_income * 0.8:.2f}/month to reach goals consistently"
            )
        
        return recommendations[:8]  # Limit to top 8 recommendations
    
    def _calculate_projections(self, disposable_income: float, savings_goal: float, timeline: int, current_savings: float) -> Dict:
        """Calculate future financial projections"""
        projections = {}
        
        # Monthly savings projections
        monthly_savings = disposable_income * 0.8  # Assume 80% of disposable income can be saved
        
        # Goal achievement projection
        if savings_goal > current_savings and monthly_savings > 0:
            months_to_goal = (savings_goal - current_savings) / monthly_savings
            projections["months_to_goal"] = months_to_goal
            projections["goal_date"] = (datetime.now() + timedelta(days=months_to_goal * 30)).strftime("%B %Y")
        
        # 1-year projection
        savings_in_year = current_savings + (monthly_savings * 12)
        projections["one_year_savings"] = savings_in_year
        
        # 5-year projection (assuming 5% annual growth)
        compound_growth = 1.05
        five_year_savings = current_savings * (compound_growth ** 5)
        for year in range(1, 6):
            five_year_savings += monthly_savings * 12 * (compound_growth ** (5 - year))
        projections["five_year_savings"] = five_year_savings
        
        return projections
    
    def generate_budget_report(self, analysis: Dict) -> str:
        """Generate a comprehensive budget report"""
        report = f"""
# Budget Analysis Report

## Overall Financial Health
- **Budget Status**: {analysis.get('budget_status', 'N/A')}
- **Expense Ratio**: {analysis.get('expense_ratio', 0):.1f}%
- **Savings Rate**: {analysis.get('savings_rate', 0):.1f}%
- **Monthly Disposable Income**: ${analysis.get('disposable_income', 0):,.2f}

## Emergency Fund Status
{analysis.get('emergency_fund_status', 'N/A')}

## Savings Goal Analysis
{analysis.get('goal_feasibility', 'N/A')}

## Top Recommendations
"""
        
        for i, rec in enumerate(analysis.get('recommendations', [])[:5], 1):
            report += f"{i}. {rec}\n"
        
        return report
