import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('data.csv')
print("✅ Data loaded successfully")

# Convert timestamp to datetime
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Step 1: Count unique users at each funnel stage
funnel_steps = ['SignUp', 'Login', 'View_Product', 'Purchase']
funnel_data = {}

for step in funnel_steps:
    funnel_data[step] = df[df['event'] == step]['user_id'].nunique()

funnel_df = pd.DataFrame(list(funnel_data.items()), columns=['Stage', 'Unique Users'])
print("\n📊 Funnel Summary:")
print(funnel_df)

# Step 2: Plot funnel chart
plt.figure(figsize=(8,5))
sns.barplot(x='Stage', y='Unique Users', data=funnel_df, palette='Blues_d')
plt.title('User Behavior Funnel')
plt.xlabel('Funnel Stage')
plt.ylabel('Number of Users')
plt.tight_layout()
plt.show()

# Step 3: Conversion Rate
signup_users = funnel_data['SignUp']
purchase_users = funnel_data['Purchase']
conversion_rate = (purchase_users / signup_users) * 100 if signup_users > 0 else 0

print(f"\n💰 Conversion Rate: {conversion_rate:.2f}%")
