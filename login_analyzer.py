import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Dharani Prakash\OneDrive\Desktop\AA Intenship\Login_Attempt_Analyzer\logs.csv")

print("\n===== LOGIN LOG RECORDS =====")
print(df)

total_events = len(df)

successful_logins = len(df[df["Event"] == "Successful Login"])

failed_logins = len(df[df["Event"] == "Failed Login"])

login_attempts = successful_logins + failed_logins

suspicious_users = df[df["Event"] == "Failed Login"]["Username"].unique()

print("\n===== ANALYSIS REPORT =====")
print("Total Events:", total_events)
print("Total Login Attempts:", login_attempts)
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)

print("\nSuspicious Users:")
for user in suspicious_users:
    print(user)

print("\n===== USER LOGIN ATTEMPTS =====")

attempts = df[df["Event"].isin(
    ["Successful Login", "Failed Login"]
)]

user_attempts = attempts.groupby("Username").size()

print(user_attempts)

categories = ["Successful", "Failed"]
counts = [successful_logins, failed_logins]

plt.bar(categories, counts)
plt.title("Login Attempt Analysis")
plt.xlabel("Login Type")
plt.ylabel("Count")
plt.show()