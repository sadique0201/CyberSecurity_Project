Project Idea: Basic SIEM Log Monitoring System
🎯 Goal
Simulate how a SOC analyst detects suspicious activity by collecting logs, analyzing them, and generating alerts for anomalies.

🛠️ Components
Log collection → Use sample system logs (Linux auth logs, web server logs, or dummy logs you generate).

Log parsing → Write a Python script to parse logs for failed login attempts, unusual IP addresses, or repeated errors.

Alert generation → If a threshold is crossed (e.g., 5 failed logins in 1 minute), trigger an alert (print to console, send email, or log to a file).

Visualization → Optional: Use a simple dashboard (like Streamlit or Grafana) to show alerts and statistics.
