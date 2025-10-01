import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

print("💰 FINANCIAL BUDGET ANALYSIS TOOL")
print("=" * 50)

class BudgetAnalyzer:
    def __init__(self):
        self.transactions = pd.DataFrame()
        self.budget_settings = pd.DataFrame()
        
    def setup_project(self):
        """Create project structure"""
        os.makedirs('data', exist_ok=True)
        os.makedirs('outputs/monthly_reports', exist_ok=True)
        os.makedirs('outputs/charts', exist_ok=True)
        print("✅ Project directories created!")
    
    def create_sample_data(self):
        """Create sample data for demonstration"""
        print("📊 Creating sample data...")
        
        transactions_data = {
            'date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05', 
                    '2024-01-06', '2024-01-07', '2024-01-10', '2024-01-15', '2024-01-20'],
            'description': ['Salary', 'Rent', 'Groceries', 'Gas', 'Netflix', 
                           'Electric Bill', 'Dinner Out', 'Gas Station', 'Shopping', 'Phone Bill'],
            'category': ['Income', 'Housing', 'Food', 'Transportation', 'Entertainment',
                        'Utilities', 'Food', 'Transportation', 'Personal Care', 'Utilities'],
            'type': ['Income', 'Expense', 'Expense', 'Expense', 'Expense',
                    'Expense', 'Expense', 'Expense', 'Expense', 'Expense'],
            'amount': [5000, 1200, 200, 60, 15, 120, 80, 45, 150, 90]
        }
        
        budget_data = {
            'category': ['Income', 'Housing', 'Transportation', 'Food', 'Utilities', 
                        'Entertainment', 'Healthcare', 'Personal Care', 'Savings', 'Other'],
            'monthly_budget': [5000, 1200, 400, 600, 300, 200, 150, 100, 1000, 200]
        }
        
        self.transactions = pd.DataFrame(transactions_data)
        self.budget_settings = pd.DataFrame(budget_data)
        
        self.transactions.to_csv('data/transactions.csv', index=False)
        self.budget_settings.to_csv('data/budget_settings.csv', index=False)
        
        print("✅ Sample data created and saved!")
        print(f"Transactions shape: {self.transactions.shape}")
        print(f"Columns: {list(self.transactions.columns)}")
    
    def load_data(self):
        """Load existing data or create sample data"""
        try:
            if (os.path.exists('data/transactions.csv') and 
                os.path.exists('data/budget_settings.csv') and
                os.path.getsize('data/transactions.csv') > 0):
                
                self.transactions = pd.read_csv('data/transactions.csv')
                self.budget_settings = pd.read_csv('data/budget_settings.csv')
                
                required_columns = ['date', 'description', 'category', 'type', 'amount']
                if not all(col in self.transactions.columns for col in required_columns):
                    print("⚠️  Existing data has missing columns. Creating fresh sample data...")
                    self.create_sample_data()
                else:
                    print("✅ Existing data loaded successfully!")
                    print(f"Loaded {len(self.transactions)} transactions")
            else:
                print("📊 No valid data found. Creating sample data...")
                self.create_sample_data()
                
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            print("Creating fresh sample data...")
            self.create_sample_data()
    
    def auto_categorize(self, description):
        """Automatically categorize transactions"""
        desc = description.lower()
        
        if any(word in desc for word in ['salary', 'income', 'pay']):
            return 'Income'
        elif any(word in desc for word in ['rent', 'mortgage', 'housing']):
            return 'Housing'
        elif any(word in desc for word in ['food', 'grocery', 'restaurant', 'dinner', 'lunch']):
            return 'Food'
        elif any(word in desc for word in ['gas', 'transport', 'car', 'uber']):
            return 'Transportation'
        elif any(word in desc for word in ['electric', 'water', 'internet', 'phone', 'bill']):
            return 'Utilities'
        elif any(word in desc for word in ['movie', 'netflix', 'entertain']):
            return 'Entertainment'
        elif any(word in desc for word in ['doctor', 'medical', 'health']):
            return 'Healthcare'
        elif any(word in desc for word in ['shopping', 'personal', 'care']):
            return 'Personal Care'
        else:
            return 'Other'
    
    def calculate_budget_analysis(self):
        """Perform budget vs actual analysis"""
        print("\n📈 Calculating budget analysis...")
        
        print(f"Available columns: {list(self.transactions.columns)}")
        
        total_income = self.transactions[self.transactions['type'] == 'Income']['amount'].sum()
        total_expenses = self.transactions[self.transactions['type'] == 'Expense']['amount'].sum()
        
        income_budget = self.budget_settings[
            self.budget_settings['category'] == 'Income']['monthly_budget'].values[0]
        expenses_budget = self.budget_settings[
            self.budget_settings['category'] != 'Income']['monthly_budget'].sum()
        
        income_variance = total_income - income_budget
        expense_variance = total_expenses - expenses_budget
        net_savings = total_income - total_expenses
        savings_budget = income_budget - expenses_budget
        savings_variance = net_savings - savings_budget
        
        category_results = []
        for category in self.budget_settings['category']:
            if category != 'Income':
                budget = self.budget_settings[
                    self.budget_settings['category'] == category]['monthly_budget'].values[0]
                actual = self.transactions[
                    (self.transactions['category'] == category) & 
                    (self.transactions['type'] == 'Expense')
                ]['amount'].sum()
                
                variance = actual - budget
                status = "Over Budget" if variance > 0 else "Under Budget"
                
                category_results.append({
                    'category': category,
                    'budget': budget,
                    'actual': actual,
                    'variance': variance,
                    'status': status
                })
        
        return {
            'summary': {
                'total_income': total_income,
                'total_expenses': total_expenses,
                'net_savings': net_savings,
                'income_budget': income_budget,
                'expenses_budget': expenses_budget,
                'savings_budget': savings_budget,
                'income_variance': income_variance,
                'expense_variance': expense_variance,
                'savings_variance': savings_variance
            },
            'categories': pd.DataFrame(category_results)
        }
    
    def display_dashboard(self):
        """Display the budget dashboard"""
        try:
            results = self.calculate_budget_analysis()
            summary = results['summary']
            categories = results['categories']
            
            print("\n" + "="*60)
            print("💰 BUDGET ANALYSIS DASHBOARD")
            print("="*60)
            
            print(f"\n📊 FINANCIAL SUMMARY")
            print(f"Income:    ${summary['total_income']:>8,.2f} (Budget: ${summary['income_budget']:>8,.2f})")
            print(f"Expenses:  ${summary['total_expenses']:>8,.2f} (Budget: ${summary['expenses_budget']:>8,.2f})")
            print(f"Savings:   ${summary['net_savings']:>8,.2f} (Budget: ${summary['savings_budget']:>8,.2f})")
            
            print(f"\n📈 VARIANCE ANALYSIS")
            income_icon = "🟢" if summary['income_variance'] >= 0 else "🔴"
            expense_icon = "🟢" if summary['expense_variance'] <= 0 else "🔴"
            savings_icon = "🟢" if summary['savings_variance'] >= 0 else "🔴"
            
            print(f"Income:    {income_icon} ${summary['income_variance']:>8,.2f}")
            print(f"Expenses:  {expense_icon} ${summary['expense_variance']:>8,.2f}")
            print(f"Savings:   {savings_icon} ${summary['savings_variance']:>8,.2f}")
            
            print(f"\n📋 CATEGORY BREAKDOWN")
            print("-" * 55)
            print(f"{'Category':<15} {'Actual':<10} {'Budget':<10} {'Variance':<12} {'Status':<12}")
            print("-" * 55)
            
            for _, row in categories.iterrows():
                icon = "🔴" if row['variance'] > 0 else "🟢"
                print(f"{row['category']:<15} ${row['actual']:<9.0f} ${row['budget']:<9.0f} "
                      f"{icon} ${row['variance']:<9.0f} {row['status']:<12}")
                      
        except Exception as e:
            print(f"❌ Error displaying dashboard: {e}")
            print("Please try option 2 to add a transaction first.")
    
    def create_charts(self):
        """Create visualization charts"""
        try:
            print("\n📊 Creating charts...")
            
            results = self.calculate_budget_analysis()
            categories = results['categories']
            
            plt.style.use('default')
            fig, axes = plt.subplots(2, 2, figsize=(15, 12))
            fig.suptitle('Financial Budget Analysis Dashboard', fontsize=16, fontweight='bold')
            
            ax1 = axes[0, 0]
            budget_categories = ['Income', 'Expenses', 'Savings']
            budget_values = [
                results['summary']['income_budget'],
                results['summary']['expenses_budget'], 
                results['summary']['savings_budget']
            ]
            actual_values = [
                results['summary']['total_income'],
                results['summary']['total_expenses'],
                results['summary']['net_savings']
            ]
            
            x = np.arange(len(budget_categories))
            width = 0.35
            
            ax1.bar(x - width/2, budget_values, width, label='Budget', color='lightblue', alpha=0.7)
            ax1.bar(x + width/2, actual_values, width, label='Actual', color='lightcoral', alpha=0.7)
            
            ax1.set_xlabel('Category')
            ax1.set_ylabel('Amount ($)')
            ax1.set_title('Budget vs Actual Comparison')
            ax1.set_xticks(x)
            ax1.set_xticklabels(budget_categories)
            ax1.legend()
            ax1.grid(True, alpha=0.3)
            
            ax2 = axes[0, 1]
            expense_data = categories[categories['actual'] > 0]
            if len(expense_data) > 0:
                ax2.pie(expense_data['actual'], labels=expense_data['category'], autopct='%1.1f%%', startangle=90)
                ax2.set_title('Actual Expense Distribution')
            else:
                ax2.text(0.5, 0.5, 'No expense data', ha='center', va='center', transform=ax2.transAxes)
                ax2.set_title('Actual Expense Distribution')
            
            ax3 = axes[1, 0]
            colors = ['red' if v > 0 else 'green' for v in categories['variance']]
            ax3.barh(categories['category'], categories['variance'], color=colors, alpha=0.7)
            ax3.axvline(x=0, color='black', linestyle='-', alpha=0.8)
            ax3.set_xlabel('Variance ($)')
            ax3.set_title('Budget Variance by Category')
            ax3.grid(True, alpha=0.3)
            
            ax4 = axes[1, 1]
            utilization = (categories['actual'] / categories['budget'] * 100).fillna(0)
            colors_util = ['red' if u > 100 else 'green' for u in utilization]
            ax4.barh(categories['category'], utilization, color=colors_util, alpha=0.7)
            ax4.axvline(x=100, color='red', linestyle='--', label='100% Budget')
            ax4.set_xlabel('Budget Utilization (%)')
            ax4.set_title('Budget Utilization by Category')
            ax4.legend()
            ax4.grid(True, alpha=0.3)
            
            plt.tight_layout()
            plt.savefig('outputs/charts/budget_dashboard.png', dpi=300, bbox_inches='tight')
            plt.show()
            
            print("✅ Charts saved to outputs/charts/budget_dashboard.png")
            
        except Exception as e:
            print(f"❌ Error creating charts: {e}")
    
    def add_transaction(self):
        """Add a new transaction"""
        print("\n💳 ADD NEW TRANSACTION")
        print("-" * 30)
        
        try:
            date = input("Date (YYYY-MM-DD): ") or datetime.now().strftime('%Y-%m-%d')
            description = input("Description: ")
            amount = float(input("Amount: "))
            
            category = self.auto_categorize(description)
            transaction_type = "Income" if amount > 0 else "Expense"
            
            new_transaction = pd.DataFrame([{
                'date': date,
                'description': description,
                'category': category,
                'type': transaction_type,
                'amount': abs(amount)
            }])
            
            self.transactions = pd.concat([self.transactions, new_transaction], ignore_index=True)
            
            self.transactions.to_csv('data/transactions.csv', index=False)
            
            print(f"✅ Added: {description} (${amount}) as {category}")
            
        except Exception as e:
            print(f"❌ Error adding transaction: {e}")
    
    def generate_report(self):
        """Generate a monthly report"""
        try:
            print("\n📄 Generating monthly report...")
            
            results = self.calculate_budget_analysis()
            summary = results['summary']
            categories = results['categories']
            
            report = f"""
FINANCIAL BUDGET ANALYSIS REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*50}

OVERALL PERFORMANCE:
• Total Income:    ${summary['total_income']:,.2f}
• Total Expenses:  ${summary['total_expenses']:,.2f}
• Net Savings:     ${summary['net_savings']:,.2f}
• Savings Rate:    {(summary['net_savings']/summary['total_income']*100):.1f}%

BUDGET PERFORMANCE:
• Income Variance:  ${summary['income_variance']:,.2f}
• Expense Variance: ${summary['expense_variance']:,.2f} 
• Savings Variance: ${summary['savings_variance']:,.2f}

CATEGORY ANALYSIS:
"""
            for _, row in categories.iterrows():
                status = "❌ OVER BUDGET" if row['variance'] > 0 else "✅ UNDER BUDGET"
                report += f"• {row['category']}: ${row['actual']:,.0f} of ${row['budget']:,.0f} | {status}\n"
            
            report += f"\nRECENT TRANSACTIONS (Last 5):\n"
            recent_tx = self.transactions.tail(5)
            for _, tx in recent_tx.iterrows():
                report += f"• {tx['date']} {tx['description']}: ${tx['amount']}\n"
            
            report_file = f"outputs/monthly_reports/budget_report_{datetime.now().strftime('%Y_%m')}.txt"
            with open(report_file, 'w') as f:
                f.write(report)
            
            print(f"✅ Report saved to {report_file}")
            
        except Exception as e:
            print(f"❌ Error generating report: {e}")
    
    def show_transactions(self):
        """Display recent transactions"""
        print("\n📋 RECENT TRANSACTIONS")
        print("-" * 60)
        print(f"{'Date':<12} {'Description':<20} {'Category':<15} {'Amount':<10}")
        print("-" * 60)
        
        if len(self.transactions) > 0:
            for _, row in self.transactions.tail(10).iterrows():
                print(f"{row['date']:<12} {row['description']:<20} {row['category']:<15} ${row['amount']:<9.2f}")
        else:
            print("No transactions found. Use option 2 to add transactions.")

def main():
    """Main function"""
    analyzer = BudgetAnalyzer()
    analyzer.setup_project()
    analyzer.load_data()
    
    print("🎯 Budget Analysis Tool Ready!")
    
    while True:
        print("\n" + "="*50)
        print("🔧 MAIN MENU")
        print("="*50)
        print("1. View Dashboard")
        print("2. Add Transaction")
        print("3. View Transactions") 
        print("4. Create Charts")
        print("5. Generate Report")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            analyzer.display_dashboard()
        elif choice == '2':
            analyzer.add_transaction()
        elif choice == '3':
            analyzer.show_transactions()
        elif choice == '4':
            analyzer.create_charts()
        elif choice == '5':
            analyzer.generate_report()
        elif choice == '6':
            print("👋 Thank you for using the Budget Analysis Tool!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    main()
# 3 1 4 2 5