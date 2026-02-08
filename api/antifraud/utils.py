import pandas as pd
from numpy import radians, cos, sin, asin, sqrt


def process_text(text, vectorizer):
    if not text:
        text = ""
    return vectorizer.transform([text])


def get_distance(lat1, long1, lat2, long2):
    lat1, long1, lat2, long2 = map(radians, [lat1, long1, lat2, long2])
    dlat = lat2 - lat1 
    dlong = long2 - long1 
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlong/2)**2
    c = 2 * asin(sqrt(a)) 
    r = 6371
    return c * r

def build_features(transaction, vectorizer):
    tx_dt = transaction.transaction_datetime
    dob = transaction.dob

    base_df = pd.DataFrame({
        "category": [transaction.category],
        "amt": [transaction.amt],
        "gender": [transaction.gender],
        "state": [transaction.state],
        "city_pop": [transaction.city_pop],

        "hour": [tx_dt.hour],
        "day_of_week": [tx_dt.weekday()],
        "month": [tx_dt.month],

        "age": [(tx_dt - dob).days // 365],

        "distance_km": [
            get_distance(
                transaction.user_lat,
                transaction.user_long,
                transaction.merch_lat,
                transaction.merch_long
            )
        ],

        "tx_count_before": [0],
        "amt_mean_before": [0],
        "amt_std_before": [0],
        "time_since_last_tx": [0],
    })

    job_vector = process_text(transaction.job, vectorizer)

    job_feature_names = [
        f"job_{name}" for name in vectorizer.get_feature_names_out()
    ]

    job_df = pd.DataFrame(
        job_vector.toarray(),
        columns=job_feature_names
    )
    
    X = pd.concat([base_df, job_df], axis=1)

    return X