def create_features(df):

    df["potential_gap"] = df["potential"] - df["overall"]

    df["is_young_player"] = df["age"] < 2

    df["is_elite_player"] = df["overall"] >= 85

    df["primary_position"] = df["position"].str.split("|").str[0]

    return df