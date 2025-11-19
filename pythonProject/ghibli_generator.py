
import pandas as pd
def generate_insights(csv_path):
    df = pd.read_csv(csv_path)
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values(by='date').reset_index(drop=True)

    insights = []

    # Hydration check: Low for 3+ days
    low_hydration_streak = 0
    for i, row in df.iterrows():
        if row['hydration_liters'] < 1.5:
            low_hydration_streak += 1
            if low_hydration_streak == 3:
                insights.append(f"Your hydration has been below 1.5L for 3 consecutive days ending on {row['date'].date()}. Consider increasing your water intake.")
        else:
            low_hydration_streak = 0

    # Sleep pattern drop
    first_half = df.iloc[:7]['sleep_hours'].mean()
    second_half = df.iloc[7:]['sleep_hours'].mean()
    if second_half < first_half - 0.5:
        insights.append("Your average sleep hours have dropped in the second week. Try maintaining consistent sleep.")

    # Mood trend
    negative_moods = ["tired", "stressed", "sad"]
    mood_count_first_half = df.iloc[:7]['mood'].isin(negative_moods).sum()
    mood_count_second_half = df.iloc[7:]['mood'].isin(negative_moods).sum()
    if mood_count_second_half > mood_count_first_half:
        insights.append("You've logged more tired/stressed/sad moods in the second week. You might be experiencing signs of fatigue or stress.")

    # Steps trend
    steps_first_half = df.iloc[:7]['steps'].mean()
    steps_second_half = df.iloc[7:]['steps'].mean()
    if steps_second_half < steps_first_half - 2000:
        insights.append("Your average step count has significantly decreased in the second week. Try to stay more active.")

    # Sleep inconsistency
    sleep_std = df['sleep_hours'].std()
    if sleep_std > 1.2:
        insights.append("Your sleep hours are highly inconsistent. Try to establish a regular sleep schedule.")

    # Low sleep streak
    low_sleep_streak = 0
    for i, row in df.iterrows():
        if row['sleep_hours'] < 6:
            low_sleep_streak += 1
            if low_sleep_streak == 2:
                insights.append(f"You had under 6 hours of sleep for 2 consecutive days ending on {row['date'].date()}. Consider prioritizing rest.")
        else:
            low_sleep_streak = 0

    # Happy mood streak (positive insight)
    happy_mood_streak = 0
    for i, row in df.iterrows():
        if row['mood'] == "happy":
            happy_mood_streak += 1
            if happy_mood_streak == 3:
                insights.append(f"Great job! You've had 3 consecutive days of happy mood ending on {row['date'].date()}. Keep it up!")
        else:
            happy_mood_streak = 0

    return insights


if __name__ == '__main__':
    insights = generate_insights('mock_health_log.csv')
    print("\n".join(insights) if insights else "No notable insights. Keep up the good work!")
