import pandas as pd
import pickle
import os
from sklearn.ensemble import RandomForestClassifier
# We will put the utils inside this file to avoid "Import Errors"
from sklearn.preprocessing import LabelEncoder

# --- EMBEDDED UTILS (To fix import errors) ---
def preprocess_and_train():
    # USE THE ABSOLUTE PATH TO YOUR CSV
    path = r"C:\Users\Ansie\powerwatchzw\zimbabwe_load_shedding_monthly_2020_2025.csv"
    
    if not os.path.exists(path):
        print(f"❌ STILL NOT FOUND: Looked in {path}")
        return

    print("✅ File found! Training starting...")
    df = pd.read_csv(path)

    # Simple logic to create stages
    def get_stage(val):
        if val < -850: return 4
        if val < -700: return 3
        if val < -550: return 2
        if val < -400: return 1
        return 0

    df['stage'] = df['avg_generation_shortfall_mw'].apply(get_stage)

    # Encode Text to Numbers
    le_city = LabelEncoder()
    df['city_encoded'] = le_city.fit_transform(df['city'])
    le_season = LabelEncoder()
    df['season_encoded'] = le_season.fit_transform(df['season'])

    # Select Features
    features = ['city_encoded', 'month', 'avg_temperature_c', 'total_rainfall_mm', 'season_encoded', 'maintenance_outage_mw']
    X = df[features]
    y = df['stage']

    # Train
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)

    # Save
    with open('saved_model.pkl', 'wb') as f:
        pickle.dump({'model': model, 'le_city': le_city, 'le_season': le_season}, f)
    
    print("✅ SUCCESS: saved_model.pkl has been created!")

if __name__ == "__main__":
    preprocess_and_train()