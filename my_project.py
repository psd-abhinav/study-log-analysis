import pandas as pd
import numpy as np
from  matplotlib import pyplot as plt
import seaborn as sns
import scipy as sp
from scipy.stats import norm

df = pd.read_excel(r"C:\Users\Abhinav Prasad\OneDrive\Desktop\study log.xlsx",
                   usecols=["Date", "Total Time Spent"])
# Load both columns
'''
# Randomly pick 10 rows (date + figure stay paired)
sample = df.sample(n=12, replace=False,ignore_index=True)
print(sample,"\n")
print("Sample mean is",np.round(np.mean(sample["Total Time Spent"]),2))
print("Sample variance is",np.round(np.var(sample["Total Time Spent"]),2),"\n")
print("Population mean is", np.round(np.mean(df['Total Time Spent']),2))
print("Population variance is",np.round(np.var(df["Total Time Spent"]),2),"\n")
print(f"Probability for estimation is {(np.mean(sample["Total Time Spent"]/len(sample))):.3g}\n")
sns.histplot(df["Total Time Spent"], kde=True)
plt.show()


df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date').reset_index(drop=True)

# --- Step 1: Collect streak lengths (study days before a leave) ---
streaks = []
count = 0

for i in range(1, len(df)):
    count += 1  # studied this day
    gap = (df['Date'].iloc[i] - df['Date'].iloc[i-1]).days
    if gap > 1:   # leave occurred
        streaks.append(count)
        count = 0  # reset streak

# --- Step 2: Apply Maximum Likelihood Estimation (derivation included) ---
# Likelihood: L(p) = p^n (1-p)^(sum(d)-n)
# LogL(p) = n ln p + (sum(d)-n) ln(1-p)
# d/dp LogL(p) = n/p - (sum(d)-n)/(1-p) = 0
# => p_hat = n / sum(d)
n = len(streaks)
if n > 0:
    p_hat = n / sum(streaks)
    print("Observed streaks:", streaks)
    print(f"Estimated probability of taking leave tomorrow (MLE) = {p_hat:.4f}")
else:
    print("No leaves detected in data, cannot estimate p.")

# --- Step 3: Analytical probability formula ---
def leave_probability(k, p):
    """Probability of leave after k consecutive study days (Geometric distribution)."""
    return ((1 - p) ** (k - 1)) * p

if n > 0:
    print("\nProbability of leave after k days (using MLE p):")
    for k in range(1, 11):
        print(f"k={k}: {leave_probability(k, p_hat):.4f}")

'''
sample = df.sample(n=12, replace=False,ignore_index=True)
std_dev= np.std(df["Total Time Spent"],ddof=1)
sample_std_dev = np.std(sample["Total Time Spent"])
sample_mean=np.round(np.mean(sample["Total Time Spent"]),2)
#print(f"population standard deviation is {std_dev:.2f}\n")
ConfInt_y = 0.975
c = norm.ppf(ConfInt_y)
k = c*sample_std_dev/np.sqrt(12)
ConfInt_U = sample_mean + k
ConfInt_L = sample_mean - k
print(f"Confidence interval for mean for {ConfInt_y*100}% probability is {ConfInt_L:.2f}<⊖<{ConfInt_U:.2f}")
print("Population mean is", np.round(np.mean(df['Total Time Spent']),2))
