import os
import sqlite3
import pandas as pd

def run_growth_analysis():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.abspath(os.path.join(script_dir, '..', 'data', 'growth_events.csv'))
    
    conn = sqlite3.connect(':memory:')
    df = pd.read_csv(data_path)
    df.to_sql('raw_event_logs', conn, index=False)
    
    # Query 1: North-Star Metric (WACU) and Input Funnel Drivers
    north_star_query = """
    WITH weekly_funnel AS (
        SELECT 
            week_number,
            COUNT(DISTINCT session_id) AS total_sessions,
            COUNT(DISTINCT CASE WHEN event_name = 'search_performed' THEN session_id END) AS search_sessions,
            COUNT(DISTINCT CASE WHEN event_name = 'checkout_initiated' THEN session_id END) AS checkout_sessions,
            COUNT(DISTINCT CASE WHEN event_name = 'payment_completed' THEN session_id END) AS converting_sessions,
            COUNT(DISTINCT CASE WHEN event_name = 'payment_completed' THEN user_id END) AS north_star_wacu,
            SUM(revenue) AS total_weekly_revenue
        FROM raw_event_logs
        GROUP BY week_number
    )
    SELECT 
        week_number,
        north_star_wacu AS weekly_active_converting_users,
        total_sessions,
        ROUND(100.0 * search_sessions / total_sessions, 2) AS search_rate_pct,
        ROUND(100.0 * checkout_sessions / search_sessions, 2) AS search_to_checkout_pct,
        ROUND(100.0 * converting_sessions / checkout_sessions, 2) AS checkout_to_payment_pct,
        ROUND(total_weekly_revenue, 2) AS gross_revenue_usd
    FROM weekly_funnel
    ORDER BY week_number ASC;
    """
    
    ns_df = pd.read_sql_query(north_star_query, conn)
    
    # Query 2: Guardrail Metrics Check
    guardrail_query = """
    SELECT 
        week_number,
        ROUND(100.0 * SUM(CASE WHEN http_status = 500 THEN 1 ELSE 0 END) / COUNT(*), 2) AS overall_error_rate_pct,
        ROUND(AVG(CASE WHEN event_name = 'checkout_initiated' THEN latency_ms END), 2) AS avg_checkout_latency_ms,
        CASE 
            WHEN (100.0 * SUM(CASE WHEN http_status = 500 THEN 1 ELSE 0 END) / COUNT(*)) > 1.0 THEN 'ALERT - Error SLA Violated'
            WHEN AVG(CASE WHEN event_name = 'checkout_initiated' THEN latency_ms END) > 1000 THEN 'WARNING - Slow Latency'
            ELSE 'HEALTHY'
        END AS guardrail_status
    FROM raw_event_logs
    GROUP BY week_number
    ORDER BY week_number ASC;
    """
    
    gr_df = pd.read_sql_query(guardrail_query, conn)
    
    # Save reports
    reports_dir = os.path.abspath(os.path.join(script_dir, '..', 'reports'))
    os.makedirs(reports_dir, exist_ok=True)
    report_file = os.path.join(reports_dir, 'north_star_metrics_summary.txt')
    
    with open(report_file, 'w') as f:
        f.write("=== TASK 6: NORTH-STAR METRIC & INPUT DRIVERS (BY WEEK) ===\n\n")
        f.write(ns_df.to_string(index=False))
        f.write("\n\n=== GUARDRAIL METRICS MONITORING ===\n\n")
        f.write(gr_df.to_string(index=False))
        
    return ns_df, gr_df, report_file

if __name__ == "__main__":
    df_ns, df_gr, out_path = run_growth_analysis()
    print("=== NORTH-STAR METRICS OUTPUT ===")
    print(df_ns.to_string(index=False))
    print("\n=== GUARDRAIL METRICS OUTPUT ===")
    print(df_gr.to_string(index=False))
    print(f"\nReport successfully saved to: {out_path}")