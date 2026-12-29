import glob
import pandas as pd

# Load data (download the CSV from the Kaggle link in the README)
df = pd.read_csv(glob.glob("E-commerce*.csv")[0])

# Data checks
print(df.shape)
print("Blank values:", df.isna().sum().sum())
print("Duplicates:", df.duplicated().sum())

# Verify delay column (early deliveries count as 0)
delay = (df.actual_delivery_days - df.promised_delivery_days).clip(lower=0)
print("Delay column match:", (df.delivery_delay_days == delay).mean())

# Late % overall and by factor
late = df.late_delivery.eq("Yes") * 100
print("Late %:", round(late.mean(), 2))
for col in ["shipping_method", "carrier", "weather_condition", "warehouse_city"]:
    print(late.groupby(df[col]).mean().round(1).sort_values(ascending=False))

df.to_csv("cleaned_data.csv", index=False)
