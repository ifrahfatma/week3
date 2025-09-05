from datetime import datetime
import pytz

timezone = pytz.timezone('Asia/Kolkata')  # You can change to any timezone
time_in_timezone = datetime.now(timezone)
print("Current time in Asia/Kolkata:", time_in_timezone.strftime('%Y-%m-%d %H:%M:%S'))
