import pandas as pd
from scipy.stats import ttest_ind

# Step 1: Load the data
data = {
    'user_id': [1, 2, 3, 4, 5, 6],
    'group': ['A', 'A', 'B', 'B', 'A', 'B'],
    'revenue': [20.0, 0.0, 35.0, 0.0, 50.0, 70.0]
}

df = pd.DataFrame(data)

# Step 2: Calculate average revenue
average_revenue = df.groupby('group')['revenue'].mean()
print("Average Revenue:")
print(average_revenue)

# Step 3: Perform t-test
group_a = df[df['group'] == 'A']['revenue']
group_b = df[df['group'] == 'B']['revenue']

t_stat, p_value = ttest_ind(group_a, group_b)

# Step 4: Output results
print("\nT-Test Results:")
print(f"T-Statistic: {t_stat}")
print(f"P-Value: {p_value}")

if p_value < 0.05:
    print("The difference in average revenue is statistically significant.")
else:
    print("No statistically significant difference in average revenue.")
