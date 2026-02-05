import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess_data(df):
    """
    Cleans data and maps generation shortfall to load shedding stages.
    Stage 0: No/Low Shedding
    Stage 4: Critical Shedding
    """
    
    def map_shortfall_to_stage(shortfall):
        # Based on dataset distribution (-1043MW to -320MW)
        if shortfall > -450:
            return 0  # Minimal risk
        elif shortfall > -600:
            return 1  # Stage 1
        elif shortfall > -750:
            return 2  # Stage 2
        elif shortfall > -900:
            return 3  # Stage 3
        else:
            return 4  # Stage 4+

    # Apply stage labeling
    df['stage'] = df['avg_generation_shortfall_mw'].apply(map_shortfall_to_stage)
    
    # Encoding Categorical Features
    le_city = LabelEncoder()
    df['city_encoded'] = le_city.fit_transform(df['city'])
    
    le_season = LabelEncoder()
    df['season_encoded'] = le_season.fit_transform(df['season'])
    
    return df, le_city, le_season

def get_features_and_target(df):
    """
    Selects the features for the ML model.
    """
    features = [
        'city_encoded', 
        'month', 
        'avg_temperature_c', 
        'total_rainfall_mm', 
        'season_encoded', 
        'maintenance_outage_mw'
    ]
    target = 'stage'
    return df[features], df[target]