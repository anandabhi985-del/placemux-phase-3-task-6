# Task 6: Growth Instrumentation & North-Star Metrics

## Overview
This task establishes PlaceMux's core North-Star Metric (Weekly Active Converting Users), models its mathematical input drivers, and sets automated Guardrail Metrics to ensure healthy, sustainable growth[cite: 5].

## Repository Structure
```text
Task 6/
├── data/
│   ├── generate_task6_data.py         # Growth event log generator
│   └── growth_events.csv              # Raw weekly user interaction events
├── models/
│   └── north_star_growth_model.py     # North-star & guardrail calculation engine
├── reports/
│   ├── north_star_metrics_summary.txt # Weekly metric output summary
│   └── growth_model_and_guardrails.md # Growth equation & guardrail documentation
└── README.md