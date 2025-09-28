import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# --- Step 1: Load and Clean ---
df = pd.read_csv('ipl_master_dataset_final.csv')
df.fillna(0, inplace=True)
# Let's keep 'player_name' for now!

# --- Step 2: Feature Engineering ---
# We still need the player_name to be a feature for a moment
# to help with tracking. We'll set it as the index.
df_encoded = pd.get_dummies(df, columns=['team_name'], drop_first=True)
print(df_encoded)

# --- Step 3: Define X and y ---
y = df_encoded['price']
# Drop the target and the string columns that can't be used in the model
X = df_encoded.drop(['price', 'player_name', 'best_bowling'], axis=1)

# --- Step 4: Time-Based Split ---
X_train = X[X['year'] < 2025]
y_train = y[X['year'] < 2025]
X_test = X[X['year'] == 2025]
y_test = y[X['year'] == 2025]

# --- THE KEY STEP: SAVE THE PLAYER NAMES FROM THE TEST SET ---
# Before we drop the 'year' column, we save the names and years
# of the players in our test set. The index of X_test and y_test
# are aligned, so we can use y_test.index to get the correct rows.
test_info = df.loc[y_test.index, ['year', 'player_name']]

# Now we can safely drop the 'year' column for training
X_train = X_train.drop('year', axis=1)
X_test = X_test.drop('year', axis=1)

# --- Step 5: Train the Model ---
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# --- Step 6: Make Predictions ---
y_pred = model.predict(X_test)

# --- Step 7: Create a Final Results DataFrame ---
# This is where we stitch everything back together!

# Create a new DataFrame using the player info we saved earlier
results_df = test_info.copy()

# Add the actual prices from the test set
results_df['actual_price'] = y_test

# Add the model's predicted prices
results_df['predicted_price'] = y_pred

# Now we can calculate the 'value_gap' to find undervalued players
results_df['value_gap_inr'] = results_df['actual_price'] - results_df['predicted_price']

print("\n--- Final Results with Player Names ---")
# Let's see the players the model thought were most undervalued
print("Top 10 Most Undervalued Players in 2025:")
print(results_df.sort_values('value_gap_inr', ascending=False).head(10))

print("\nTop 10 Most Overvalued Players in 2025:")
print(results_df.sort_values('value_gap_inr', ascending=True).head(10))


# This is causing problems as it is causing the issue and it does not match the reality
# it is giving the most priority to the price as far as it think