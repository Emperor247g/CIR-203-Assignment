import numpy as np

# 1. Create a 2D array (4 branches × 6 months)
# Example transaction volumes (in thousands)
transactions = np.array([
    [120, 135, 150, 160, 170, 180],  # Branch 1
    [200, 210, 190, 220, 230, 240],  # Branch 2
    [90, 100, 95, 105, 110, 115],    # Branch 3
    [300, 320, 310, 330, 340, 350]   # Branch 4
])

print("Transaction volumes (4 branches × 6 months):\n", transactions)

# 2. Calculate total transactions per branch
total_per_branch = transactions.sum(axis=1)
print("\nTotal transactions per branch:", total_per_branch)

# 3. Identify branch with highest total transactions
highest_branch = np.argmax(total_per_branch) + 1  # +1 since branches start from 1
print("\nBranch with highest transactions: Branch", highest_branch)

# 4. Compute average monthly transaction volume across all branches
average_monthly = transactions.mean(axis=0)
print("\nAverage monthly transactions across all branches:", average_monthly)

# 5. Reshape to 3×8
reshaped = transactions.reshape(3, 8)
print("\nReshaped array (3×8):\n", reshaped)

# Explanation:
# Originally: 4 branches × 6 months = 24 data points
# Reshaped: 3 × 8 = 24 data points
# Implication: Data is reorganized into a new structure but values remain the same.
#              It no longer represents "branches vs. months" directly,
#              so interpretation in the banking context is lost.
