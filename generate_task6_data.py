import os
import pandas as pd
import numpy as np
import uuid
from datetime import datetime, timedelta

# Set seed for clean, reproducible results
np.random.seed(606)

start_time = datetime(2026, 8, 1, 0, 0, 0)
total_weeks = 4
sessions_per_week = 1000

rows = []

for week in range(total_weeks):
    week_start = start_time + timedelta(weeks=week)
    
    for _ in range(sessions_per_week):
        sess_id = f"sess_{uuid.uuid4().hex[:8]}"
        usr_id = f"usr_{np.random.randint(100, 500)}"
        sess_time = week_start + timedelta(days=int(np.random.randint(0, 7)), minutes=int(np.random.randint(0, 1440)))
        
        # 1. Page View
        rows.append([sess_id, usr_id, sess_time, 'page_view', 200, int(np.random.normal(250, 50)), 0.0, week + 1])
        
        # 2. Search Event (Input Driver 1)
        if np.random.rand() < 0.70:
            search_time = sess_time + timedelta(seconds=15)
            rows.append([sess_id, usr_id, search_time, 'search_performed', 200, int(np.random.normal(300, 60)), 0.0, week + 1])
            
            # 3. Checkout Initiated (Input Driver 2)
            if np.random.rand() < 0.45:
                checkout_time = search_time + timedelta(seconds=30)
                
                # Introduce occasional high latency/errors (Guardrail check)
                is_slow = np.random.rand() < 0.12
                latency = int(np.random.normal(2200, 300)) if is_slow else int(np.random.normal(450, 100))
                status = 500 if (is_slow and np.random.rand() < 0.30) else 200
                
                rows.append([sess_id, usr_id, checkout_time, 'checkout_initiated', status, latency, 0.0, week + 1])
                
                # 4. Payment Completed (North-Star Driver)
                if status == 200 and np.random.rand() < 0.65:
                    pay_time = checkout_time + timedelta(seconds=20)
                    revenue = float(np.random.choice([29.99, 69.99, 129.99], p=[0.5, 0.35, 0.15]))
                    rows.append([sess_id, usr_id, pay_time, 'payment_completed', 200, 200, revenue, week + 1])

df = pd.DataFrame(rows, columns=[
    'session_id', 'user_id', 'timestamp', 'event_name', 
    'http_status', 'latency_ms', 'revenue', 'week_number'
])

output_dir = os.path.dirname(os.path.abspath(__file__))
output_file = os.path.join(output_dir, 'growth_events.csv')
df.to_csv(output_file, index=False)

print(f"Task 6 dataset generated successfully: {len(df)} event logs saved to '{output_file}'.")