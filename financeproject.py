import streamlit as st

st.set_page_config(page_title="My Finance Dashboard", page_icon="💰")

# Inside the page
st.title("My Finance Dashboard")
st.markdown("""This is a simple dashboard to track your finance. Use the sidebar to input your monthly income and expenses, and see how you are doing against your savings goal.
""")
st.sidebar.header("Financial Inputs")
income = st.sidebar.number_input("Monthly Income ($)",
                        min_value=0.0, value=5000.0, step=100.0)
st.sidebar.subheader("Monthly Expences")
rent = st.sidebar.number_input("Rent/Mortgage", min_value=0.0, value=1200.0)
food = st.sidebar.number_input("Food & Groceries", min_value=0.0, value=400.0)
utilities = st.sidebar.number_input("Utilities", min_value=0.0, value=200.0)
entertainment = st.sidebar.number_input("Entertainment", min_value=0.0, value=150.0)
other = st.sidebar.number_input("Other Expences", min_value=0.0, value=300.0)
savings_goal = st.sidebar.slider("Monthly Savings Goal ($)", min_value=0, max_value=int(income), value=1000)

# Calculations
total_expences = rent + food + utilities + entertainment + other
remaining_balance = income - total_expences
savings_percentage = (remaining_balance / income) * 100 if income > 0 else 0


# Main dashboard layout
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Income", f"${income:,.2f}")
with col2:
    st.metric("Total Expences", f"${total_expences:,.2f}", delta=f"-{total_expences:,.2f}", delta_color="inverse")
with col3:
    st.metric("Remaining Balance", f"${remaining_balance:,.2f}", delta=f"{remaining_balance - savings_goal:,.2f} vs Goal")

st.divider()

# Visualizations
st.subheader("Expence Breakdown")
expence_data = {"Category": ["Rent/Mortgage", "Food & Groceries", "Utilities", "Entertainment", "Other"], "Amount": [rent, food, utilities, entertainment, other]}

# Using Streamlit's built-in bar chart for simplicity
st.bar_chart(data=expence_data, x="Category", y="Amount")

st.subheader("Savings Progress")
if remaining_balance >= savings_goal:
    st.success(f"Congratulations! You have met your savings goal! by {savings_percentage:.2f} % of your income.")
else:
    st.warning(f"You are below your savings goal. Keep working towards it! by {savings_percentage:.2f} % of your income.")

# Data Table
if st.checkbox("Show detailed expences"):
    st.subheader("Detailed Expences")
    st.table(expence_data)

st.divider()

#Footer
st.caption("Created with ❤️ using Streamlit.")

