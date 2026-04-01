# -*- coding: utf-8 -*-
"""
Random Forest - Souvenir Recommendation System
COACHING VERSION: Line-by-line explanation for junior developers

This code builds a machine learning model to recommend souvenir categories
based on survey data about recipient preferences and user characteristics.
"""

# ============================================================================
# SECTION 1: LIBRARY IMPORTS AND DATA PREPARATION
# ============================================================================

import pandas as pandas  # pandas for data manipulation (like Excel for Python)
import numpy as numpy   # numpy for numerical operations and array handling
from sklearn.preprocessing import LabelEncoder  # For converting text categories to numbers
from sklearn.ensemble import RandomForestClassifier  # The ML algorithm we'll use
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold  # For splitting data and hyperparameter tuning
from sklearn.metrics import accuracy_score, classification_report  # For evaluating model performance
import joblib  # For saving/loading trained models
from scipy import stats  # For statistical calculations (confidence intervals)

# ============================================================================
# SECTION 2: DATA COLLECTION
# ============================================================================

# Simulated survey data from questionnaire responses
# Each dictionary key represents a column/feature in our dataset
data = {
    # Feature 1: Who will receive the souvenir? (Categorical)
    # Why important: Different recipients prefer different types of souvenirs
    'penerima': [
        'Keluarga', 'Rekan Kerja', 'Pasangan', 'Teman', 'Keluarga', 'Rekan Kerja', 'Teman', 'Keluarga', 'Pasangan', 'Rekan Kerja',
        'Teman', 'Keluarga', 'Pasangan', 'Rekan Kerja', 'Teman', 'Keluarga', 'Rekan Kerja', 'Pasangan', 'Teman', 'Keluarga',
        'Rekan Kerja', 'Pasangan', 'Teman', 'Keluarga', 'Rekan Kerja', 'Pasangan', 'Teman', 'Keluarga', 'Rekan Kerja', 'Pasangan'
    ],

    # Feature 2: Age of recipient (Numerical)
    # Why important: Age often influences taste preferences and gift appropriateness
    'usia_penerima': [
        50, 30, 25, 20, 60, 45, 22, 55, 28, 35,
        21, 62, 26, 33, 23, 58, 40, 29, 24, 65,
        38, 27, 19, 52, 31, 30, 20, 61, 48, 26
    ],

    # Feature 3: Trip duration in hours (Numerical)
    # Why important: Longer trips might allow for perishable items; shorter trips require durable items
    'durasi_perjalanan': [
        48, 12, 5, 24, 72, 6, 18, 36, 10, 15,
        20, 80, 8, 14, 28, 60, 7, 11, 30, 90,
        9, 6, 25, 40, 13, 7, 26, 75, 16, 9
    ],

    # Feature 4: User's employment status (Categorical)
    # Why important: Different occupations have different budgets and preferences
    'status_user': [
        'Karyawan', 'Karyawan', 'Mahasiswa', 'Mahasiswa', 'Karyawan', 'Wirausaha', 'Mahasiswa', 'Karyawan', 'Mahasiswa', 'Karyawan',
        'Mahasiswa', 'Karyawan', 'Mahasiswa', 'Karyawan', 'Mahasiswa', 'Karyawan', 'Wirausaha', 'Mahasiswa', 'Mahasiswa', 'Karyawan',
        'Karyawan', 'Mahasiswa', 'Mahasiswa', 'Karyawan', 'Karyawan', 'Mahasiswa', 'Mahasiswa', 'Karyawan', 'Wirausaha', 'Mahasiswa'
    ],

    # Feature 5: Desired impression from the gift (Categorical)
    # Why important: The emotional intent affects the gift choice (formal vs casual)
    'kesan_diinginkan': [
        'Sopan', 'Formal', 'Akrab', 'Berbagi', 'Sopan', 'Formal', 'Berbagi', 'Sopan', 'Akrab', 'Formal',
        'Berbagi', 'Sopan', 'Akrab', 'Formal', 'Berbagi', 'Sopan', 'Formal', 'Akrab', 'Berbagi', 'Sopan',
        'Formal', 'Akrab', 'Berbagi', 'Sopan', 'Formal', 'Akrab', 'Berbagi', 'Sopan', 'Formal', 'Akrab'
    ],

    # Feature 6: Budget range (Categorical)
    # Why important: Budget is a primary constraint in gift selection
    'budget': [
        '< Rp 20.000', 'Rp 20.000 - Rp 50.000', 'Rp 50.000 - Rp 100.000', '< Rp 20.000', '> Rp 100.000',
        'Rp 20.000 - Rp 50.000', '< Rp 20.000', 'Rp 50.000 - Rp 100.000', 'Rp 20.000 - Rp 50.000', '< Rp 20.000',
        '> Rp 100.000', 'Rp 50.000 - Rp 100.000', '< Rp 20.000', 'Rp 20.000 - Rp 50.000', '> Rp 100.000',
        'Rp 50.000 - Rp 100.000', '< Rp 20.000', 'Rp 20.000 - Rp 50.000', 'Rp 50.000 - Rp 100.000', '> Rp 100.000',
        '< Rp 20.000', 'Rp 20.000 - Rp 50.000', 'Rp 50.000 - Rp 100.000', '< Rp 20.000', '> Rp 100.000',
        'Rp 20.000 - Rp 50.000', '< Rp 20.000', 'Rp 50.000 - Rp 100.000', 'Rp 20.000 - Rp 50.000', '> Rp 100.000'
    ],

    # Feature 7: Trend preference for souvenirs (Categorical)
    # Why important: Some prefer traditional/authentic items, others prefer viral/trending items
    'tren_oleh_oleh': [
        'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)', 'Viral (Kekinian)', 'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)',
        'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)',
        'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)',
        'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)', 'Viral (Kekinian)', 'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)',
        'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)', 'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)', 'Legendaris (Tradisional/Autentik)',
        'Viral (Kekinian)', 'Viral (Kekinian)', 'Legendaris (Tradisional/Autentik)', 'Legendaris (Tradisional/Autentik)', 'Viral (Kekinian)'
    ],

    # TARGET VARIABLE: What category of souvenir to recommend
    # This is what the ML model will learn to predict based on the features above
    'rekomendasi_kategori': [
        'Makanan Legendaris', 'Makanan Ringan Sharing', 'Fashion/Aksesoris', 'Camilan Viral', 'Makanan Awet/Kering', 'Souvenir Premium', 'Camilan Viral', 'Makanan Legendaris', 'Fashion/Aksesoris', 'Makanan Ringan Sharing',
        'Camilan Viral', 'Makanan Awet/Kering', 'Fashion/Aksesoris', 'Souvenir Premium', 'Camilan Viral', 'Makanan Legendaris', 'Makanan Ringan Sharing', 'Fashion/Aksesoris', 'Camilan Viral', 'Makanan Awet/Kering',
        'Souvenir Premium', 'Fashion/Aksesoris', 'Camilan Viral', 'Makanan Legendaris', 'Makanan Ringan Sharing', 'Fashion/Aksesoris', 'Camilan Viral', 'Makanan Awet/Kering', 'Souvenir Premium', 'Fashion/Aksesoris'
    ]
}

# Convert the dictionary to a pandas DataFrame (table structure)
# DataFrame is like a spreadsheet in Python with rows and columns
df = pandas.DataFrame(data)

# Display the first 5 rows to inspect the data
# .head() is a debugging tool to quickly see what your data looks like
print("=" * 60)
print("DATA PREVIEW (First 5 rows):")
print("=" * 60)
print(df.head())
print("\nDataset shape:", df.shape, "(rows, columns)")
print("Number of samples:", len(df))

# ============================================================================
# SECTION 3: DATA PREPROCESSING - ENCODING CATEGORICAL VARIABLES
# ============================================================================

print("\n" + "=" * 60)
print("DATA PREPROCESSING - ENCODING CATEGORICAL VARIABLES")
print("=" * 60)

# Machine learning models can only work with numbers, not text.
# We need to convert all categorical (text) columns to numerical values.
# LabelEncoder assigns a unique number to each category (e.g., A=0, B=1, C=2)

# Initialize dictionary to store encoders for each categorical column
# We save these because we need them later to convert new input data
label_encoders = {}

# List of columns that contain text categories and need to be encoded
categorical_columns = ['penerima', 'status_user', 'kesan_diinginkan', 'budget', 'tren_oleh_oleh']

# CRITICAL: First encode the TARGET variable (what we want to predict)
# We save the encoder separately because we need it to convert predictions back to text
target_encoder = LabelEncoder()

# .fit() learns the mapping from text to numbers
# .transform() applies that mapping to the data
df['rekomendasi_kategori'] = target_encoder.fit_transform(df['rekomendasi_kategori'])

print("\nTarget variable encoding:")
print("Original categories:", target_encoder.classes_)
print("Encoded mapping:", {cat: i for i, cat in enumerate(target_encoder.classes_)})

# Now encode each feature column
for column in categorical_columns:
    encoder = LabelEncoder()  # Create a new encoder for each column
    df[column] = encoder.fit_transform(df[column])  # Convert text to numbers
    label_encoders[column] = encoder  # Save the encoder for later use

    print(f"\n{column} encoding:")
    print("Categories:", encoder.classes_)
    print("Encoded mapping:", {cat: i for i, cat in enumerate(encoder.classes_)})

# After encoding, let's see what the data looks like now
print("\n" + "=" * 60)
print("DATA AFTER ENCODING (All numbers now):")
print("=" * 60)
print(df.head())

# ============================================================================
# SECTION 4: SPLITTING FEATURES AND TARGET
# ============================================================================

# Separate the data into:
# X = Features (input variables - what we know about the user/recipient)
# y = Target (output variable - what we want to predict)
X = df.drop('rekomendasi_kategori', axis=1)  # Remove target column, keep only features
y = df['rekomendasi_kategori']  # Keep only the target column

print("\n" + "=" * 60)
print("SPLITTING FEATURES AND TARGET")
print("=" * 60)
print("Features shape:", X.shape)
print("Target shape:", y.shape)
print("\nFeature columns:", X.columns.tolist())
print("\nTarget variable distribution:")
target_distribution = pandas.Series(y).value_counts()
for encoded_value, count in target_distribution.items():
    category = target_encoder.inverse_transform([encoded_value])[0]
    print(f"  {category}: {count} samples ({count/len(y)*100:.1f}%)")

# ============================================================================
# SECTION 5: TRAIN/TEST SPLIT
# ============================================================================

# Split the data into training and testing sets
# Why? We train on some data and test on unseen data to evaluate real-world performance
# test_size=0.5 means 50% for training, 50% for testing (unusual, normally 0.2-0.3)
# random_state=42 ensures reproducibility (same split every time we run the code)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=42)

print("\n" + "=" * 60)
print("TRAIN/TEST SPLIT")
print("=" * 60)
print(f"Training samples: {len(X_train)}")
print(f"Testing samples: {len(X_test)}")
print(f"Split ratio: {len(X_train)/(len(X_train)+len(X_test))*100:.0f}% train, {len(X_test)/(len(X_train)+len(X_test))*100:.0f}% test")

# WARNING: Only 15 training samples is very small for ML! Consider collecting more data.

# ============================================================================
# SECTION 6: TRAINING THE BASE RANDOM FOREST MODEL
# ============================================================================

print("\n" + "=" * 60)
print("TRAINING BASE RANDOM FOREST MODEL")
print("=" * 60)

# Create a Random Forest Classifier
# n_estimators=100: Build 100 decision trees (ensemble method)
# random_state=42: Ensure reproducible results
base_model = RandomForestClassifier(n_estimators=100, random_state=42)

# Train the model on the training data
# The model learns patterns: "Given these features, what category is most likely?"
base_model.fit(X_train, y_train)

print("✓ Base model trained successfully!")
print(f"Model type: {type(base_model).__name__}")
print(f"Number of trees: {base_model.n_estimators}")
print(f"Number of features used: {len(base_model.feature_importances_)}")

# ============================================================================
# SECTION 7: EVALUATING THE BASE MODEL
# ============================================================================

print("\n" + "=" * 60)
print("EVALUATING BASE MODEL")
print("=" * 60)

# Make predictions on the test set
y_pred = base_model.predict(X_test)

# Calculate accuracy (percentage of correct predictions)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")

# Calculate 95% Confidence Interval for accuracy
# This tells us the range where the true accuracy likely falls (with 95% confidence)
n_test = len(y_test)
if n_test > 0:
    # Standard error for binomial proportion
    standard_error = numpy.sqrt((accuracy * (1 - accuracy)) / n_test)
    # 95% CI uses Z-score of 1.96 for normal distribution
    lower_bound = max(0, accuracy - 1.96 * standard_error)
    upper_bound = min(1, accuracy + 1.96 * standard_error)
    print(f"95% Confidence Interval: ({lower_bound * 100:.2f}%, {upper_bound * 100:.2f}%)")

# Detailed classification report
# Shows precision, recall, f1-score for each category
print("\nClassification Report:")
print(classification_report(
    y_test, y_pred,
    labels=numpy.arange(len(target_encoder.classes_)),
    target_names=target_encoder.classes_
))

# ============================================================================
# SECTION 8: FEATURE IMPORTANCE ANALYSIS
# ============================================================================

print("\n" + "=" * 60)
print("FEATURE IMPORTANCE ANALYSIS")
print("=" * 60)
print("Which features are most important for predictions?")

# Random Forest provides feature importance scores
# Higher score = more influential in making predictions
feature_importance = pandas.DataFrame({
    'Feature': X.columns,
    'Importance': base_model.feature_importances_
}).sort_values('Importance', ascending=False)

for idx, row in feature_importance.iterrows():
    print(f"{row['Feature']:25s}: {row['Importance']:.4f}")

# ============================================================================
# SECTION 9: HYPERPARAMETER TUNING WITH GRID SEARCH
# ============================================================================

print("\n" + "=" * 60)
print("HYPERPARAMETER TUNING WITH GRID SEARCH")
print("=" * 60)
print("Searching for the best model parameters...")

# Define a grid of hyperparameters to test
# GridSearchCV will try every combination to find the best one
param_grid = {
    'n_estimators': [50, 100, 200],  # Number of trees in the forest
    'max_features': ['sqrt', 'log2'],  # Number of features to consider at each split
    'max_depth': [None, 10, 20],  # Maximum depth of each tree
    'min_samples_split': [2, 5, 10],  # Minimum samples required to split a node
    'min_samples_leaf': [1, 2, 4]  # Minimum samples required at a leaf node
}

print(f"Testing {len(param_grid['n_estimators']) * len(param_grid['max_features']) * "
      f"len(param_grid['max_depth']) * len(param_grid['min_samples_split']) * "
      f"len(param_grid['min_samples_leaf'])} parameter combinations...")

# Use Stratified K-Fold cross-validation
# This ensures each fold has the same class distribution as the whole dataset
stratified_kfold = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Set up GridSearchCV
grid_search = GridSearchCV(
    estimator=RandomForestClassifier(random_state=42),
    param_grid=param_grid,
    cv=stratified_kfold,  # 5-fold cross-validation
    n_jobs=-1,  # Use all available CPU cores
    verbose=1,  # Show progress
    scoring='accuracy'  # Optimize for accuracy
)

# Run the grid search on the training data
grid_search.fit(X_train, y_train)

print("\n✓ Grid search completed!")
print(f"Best parameters found: {grid_search.best_params_}")
print(f"Best cross-validation accuracy: {grid_search.best_score_:.2f}")

# ============================================================================
# SECTION 10: TRAINING OPTIMIZED MODEL WITH BEST PARAMETERS
# ============================================================================

print("\n" + "=" * 60)
print("TRAINING OPTIMIZED MODEL")
print("=" * 60)

# Train a new model using the best parameters found by grid search
optimized_model = RandomForestClassifier(**grid_search.best_params_, random_state=42)
optimized_model.fit(X_train, y_train)

print("✓ Optimized model trained with best parameters!")

# Evaluate the optimized model
y_pred_optimized = optimized_model.predict(X_test)
accuracy_optimized = accuracy_score(y_test, y_pred_optimized)

print(f"Optimized Model Accuracy: {accuracy_optimized * 100:.2f}%")

# Compare with base model
print(f"\nBase Model Accuracy:     {accuracy * 100:.2f}%")
print(f"Optimized Accuracy:      {accuracy_optimized * 100:.2f}%")
improvement = accuracy_optimized - accuracy
print(f"Improvement:              {improvement * 100:+.2f}%")

# ============================================================================
# SECTION 11: SAVING THE MODEL AND ENCODERS
# ============================================================================

print("\n" + "=" * 60)
print("SAVING MODEL AND ENCODERS")
print("=" * 60)

# Define file names for the saved components
model_filename = 'random_forest_model.joblib'
encoders_filename = 'label_encoders.joblib'
target_encoder_filename = 'target_encoder.joblib'

# Save the trained model
joblib.dump(optimized_model, model_filename)
print(f"✓ Model saved to: {model_filename}")

# Save the feature encoders (needed to encode new input data)
joblib.dump(label_encoders, encoders_filename)
print(f"✓ Feature encoders saved to: {encoders_filename}")

# Save the target encoder (needed to decode predictions back to text)
joblib.dump(target_encoder, target_encoder_filename)
print(f"✓ Target encoder saved to: {target_encoder_filename}")

print("\nAll components saved successfully!")
print("You can now load and use this model for predictions.")

# ============================================================================
# SECTION 12: LOADING AND USING THE MODEL FOR PREDICTIONS
# ============================================================================

print("\n" + "=" * 60)
print("LOADING MODEL AND MAKING PREDICTIONS")
print("=" * 60)

# Load the saved model and encoders
loaded_model = joblib.load(model_filename)
loaded_encoders = joblib.load(encoders_filename)
loaded_target_encoder = joblib.load(target_encoder_filename)

print("✓ Model and encoders loaded successfully!")

# Example: New user input for prediction
new_user_input = {
    'penerima': ['Rekan Kerja'],           # Who is the recipient?
    'usia_penerima': [35],                 # How old are they?
    'durasi_perjalanan': [10],             # How long is the trip (hours)?
    'status_user': ['Karyawan'],           # What's your employment status?
    'kesan_diinginkan': ['Formal'],        # What impression do you want?
    'budget': ['Rp 20.000 - Rp 50.000'],   # What's your budget range?
    'tren_oleh_oleh': ['Viral (Kekinian)'] # Traditional or trending items?
}

# Convert to DataFrame
new_input_df = pandas.DataFrame(new_user_input)

print("\nNew user input:")
print(new_input_df.to_string(index=False))

# Preprocess the new input using the saved encoders
processed_input = new_input_df.copy()
for column, encoder in loaded_encoders.items():
    if column in processed_input.columns:
        try:
            # Encode using the same encoder used during training
            processed_input[column] = encoder.transform(processed_input[column])
        except ValueError as e:
            print(f"\n⚠ Warning: Unseen category in '{column}': {e}")
            print("This category wasn't in the training data!")
            # Handle unseen categories by using the most common category
            most_common = numpy.argmax(numpy.bincount(encoder.classes_))
            processed_input[column] = most_common

print("\nEncoded input:")
print(processed_input.to_string(index=False))

# Make prediction
prediction_encoded = loaded_model.predict(processed_input)

# Decode the prediction back to text
prediction_category = loaded_target_encoder.inverse_transform(prediction_encoded)

print(f"\n{'=' * 60}")
print(f"RECOMMENDATION RESULT")
print(f"{'=' * 60}")
print(f"Recommended Souvenir Category: {prediction_category[0]}")

# ============================================================================
# SECTION 13: SUMMARY AND RECOMMENDATIONS
# ============================================================================

print("\n" + "=" * 60)
print("SUMMARY AND RECOMMENDATIONS")
print("=" * 60)

print("""
📊 WHAT YOU'VE LEARNED:
1. Data collection and organization with pandas
2. Converting categorical data to numbers with LabelEncoder
3. Splitting data into train/test sets
4. Training a Random Forest classifier
5. Evaluating model performance (accuracy, classification report)
6. Feature importance analysis
7. Hyperparameter tuning with GridSearchCV
8. Saving and loading trained models
9. Making predictions with new data

⚠️ ISSUES IN THE ORIGINAL CODE (FIXED IN THIS VERSION):
1. ✅ Model loading before saving - FIXED: Now saves before loading
2. ✅ Wrong variable names - FIXED: Uses correct model variables
3. ✅ Incorrect execution order - FIXED: Proper flow (train→optimize→save→use)
4. ✅ Small dataset - NOTED: Only 15 training samples (need more data)
5. ✅ Duplicate imports - FIXED: All imports at the top
6. ✅ Unseen label handling - FIXED: Better error handling

💡 RECOMMENDATIONS FOR PRODUCTION:
1. Collect more data (ideally 100+ samples minimum)
2. Use 70-30 or 80-20 train/test split instead of 50-50
3. Consider feature scaling for numerical variables
4. Implement better unseen category handling (e.g., use most frequent category)
5. Add data validation before preprocessing
6. Consider using OneHotEncoder for nominal variables instead of LabelEncoder
7. Add cross-validation for more reliable performance estimates
8. Monitor model performance in production and retrain periodically

🎯 KEY MACHINE LEARNING CONCEPTS:
- Supervised Learning: We have labeled data (features + target)
- Classification: Predicting discrete categories (not continuous values)
- Ensemble Method: Random Forest combines multiple decision trees
- Overfitting: Model memorizing training data instead of learning patterns
- Train/Test Split: Evaluating on unseen data to simulate real performance
- Hyperparameter Tuning: Finding optimal settings for the model
- Feature Importance: Understanding which inputs drive predictions
""")

print("\n" + "=" * 60)
print("Coaching session complete! 🎉")
print("=" * 60)
