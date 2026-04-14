import pandas as pd

days_df = pd.DataFrame({
    "day_of_week": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "is_weekend": [False, False, False, False, False, True, True]
})