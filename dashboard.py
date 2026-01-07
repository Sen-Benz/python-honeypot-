#!/usr/bin/env python3
"""
Interactive Honeypot Dashboard

A web-based visualization of honeypot attack data using Streamlit.
Shows real-time statistics, charts, and recent attack logs.

Run with:
  streamlit run dashboard.py
"""

import streamlit as st
import json
from pathlib import Path
from datetime import datetime
import pandas as pd
from analysis.analyze_logs import HoneypotAnalyzer

# Page configuration
st.set_page_config(
    page_title="SSH Honeypot Dashboard",
    page_icon="🍯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("🍯 SSH Honeypot Dashboard")
st.markdown("Real-time visualization of SSH honeypot attack data")

# Initialize analyzer
analyzer = HoneypotAnalyzer()

# Check if logs exist
if not analyzer.logs:
    st.warning("⚠️ No logs found yet!")
    st.info("""
    To generate data:
    1. Start the honeypot: `python src/honeypot_server.py`
    2. Run the test client: `python tests/test_client.py`
    3. Refresh this dashboard
    """)
    st.stop()

# Sidebar controls
st.sidebar.title("⚙️ Controls")
if st.sidebar.button("🔄 Refresh Data"):
    st.rerun()

# Auto-refresh toggle
auto_refresh = st.sidebar.checkbox("Auto-refresh (5s)", value=False)
if auto_refresh:
    st.write("Auto-refresh enabled")

# Main metrics row
st.header("📊 Overview Statistics")
col1, col2, col3, col4 = st.columns(4)

total_attacks = analyzer.get_total_attacks()
unique_ips = analyzer.get_unique_ips()
unique_usernames = len(set(log.get('username', 'unknown') for log in analyzer.logs))
unique_passwords = len(set(log.get('password', 'unknown') for log in analyzer.logs))

col1.metric("🎯 Total Attacks", total_attacks, delta=None)
col2.metric("🌐 Unique IPs", unique_ips, delta=None)
col3.metric("👤 Unique Usernames", unique_usernames, delta=None)
col4.metric("🔑 Unique Passwords", unique_passwords, delta=None)

# Time range info
if analyzer.logs:
    timestamps = [log.get('timestamp', '') for log in analyzer.logs if log.get('timestamp')]
    if timestamps:
        st.sidebar.divider()
        st.sidebar.subheader("📅 Data Range")
        first_attack = min(timestamps)
        last_attack = max(timestamps)
        st.sidebar.text(f"First: {first_attack}")
        st.sidebar.text(f"Last:  {last_attack}")

# Charts section
st.divider()
st.header("📈 Attack Analysis")

# Create columns for charts
chart_col1, chart_col2 = st.columns(2)

# Top Usernames Chart
with chart_col1:
    st.subheader("👤 Top Targeted Usernames")
    top_users = analyzer.get_most_common_usernames(10)
    
    if top_users:
        user_data = {name: count for name, count in top_users}
        user_df = pd.DataFrame(list(user_data.items()), columns=['Username', 'Attempts'])
        st.bar_chart(user_df.set_index('Username'), use_container_width=True)
    else:
        st.info("No username data available")

# Top IPs Chart
with chart_col2:
    st.subheader("🌐 Top Attacking IPs")
    ip_data = dict(sorted(
        analyzer.get_attacks_by_ip().items(),
        key=lambda x: x[1],
        reverse=True
    )[:10])
    
    if ip_data:
        ip_df = pd.DataFrame(list(ip_data.items()), columns=['IP Address', 'Attacks'])
        st.bar_chart(ip_df.set_index('IP Address'), use_container_width=True)
    else:
        st.info("No IP data available")

# Passwords and pairs section
st.divider()
st.header("🔐 Credential Analysis")

password_col, pairs_col = st.columns(2)

# Top Passwords (redacted for display)
with password_col:
    st.subheader("🔑 Most Attempted Passwords")
    top_passes = analyzer.get_most_common_passwords(10)
    
    if top_passes:
        pass_data = []
        for idx, (password, count) in enumerate(top_passes, 1):
            display = '[REDACTED]' if password != 'unknown' else 'unknown'
            pass_data.append({'Rank': idx, 'Password': display, 'Attempts': count})
        
        pass_df = pd.DataFrame(pass_data)
        st.dataframe(pass_df, use_container_width=True, hide_index=True)
    else:
        st.info("No password data available")

# Username/Password pairs
with pairs_col:
    st.subheader("📋 Most Common Pairs")
    top_pairs = analyzer.get_most_common_pairs(10)
    
    if top_pairs:
        pairs_data = []
        for idx, ((username, password), count) in enumerate(top_pairs, 1):
            display_pass = '[REDACTED]' if password != 'unknown' else 'unknown'
            pairs_data.append({'Rank': idx, 'Username': username, 'Password': display_pass, 'Attempts': count})
        
        pairs_df = pd.DataFrame(pairs_data)
        st.dataframe(pairs_df, use_container_width=True, hide_index=True)
    else:
        st.info("No pair data available")

# Timeline section
st.divider()
st.header("📅 Timeline")
timeline = analyzer.get_attack_timeline()

if len(timeline) > 1:
    timeline_df = pd.DataFrame(list(timeline.items()), columns=['Date', 'Attacks'])
    st.line_chart(timeline_df.set_index('Date'), use_container_width=True)
else:
    st.info("Not enough timeline data to display")

# Recent attacks table
st.divider()
st.header("📋 Recent Attack Logs")

# Allow user to filter
num_logs = st.slider("Show last N logs:", 5, 100, 20)
recent_logs = analyzer.logs[-num_logs:]

if recent_logs:
    # Create a more readable dataframe
    log_data = []
    for log in recent_logs:
        log_data.append({
            'Timestamp': log.get('timestamp', 'N/A'),
            'IP Address': log.get('ip_address', 'unknown'),
            'Username': log.get('username', 'unknown'),
            'Password': '[REDACTED]' if log.get('password') and log.get('password') != 'unknown' else 'unknown',
            'Attempt #': log.get('attempt_number', 'N/A')
        })
    
    log_df = pd.DataFrame(log_data)
    st.dataframe(log_df, use_container_width=True, hide_index=True)
else:
    st.info("No attack logs to display")

# Export section
st.divider()
st.header("💾 Export Data")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📊 Export to CSV"):
        analyzer.export_to_csv()
        st.success("✓ Exported to logs/honeypot_logs.csv")

with col2:
    if st.button("📄 Generate Report"):
        st.info("Generate report using: python analysis/generate_report.py")

with col3:
    if st.button("🔄 Refresh All Data"):
        st.rerun()

# Footer
st.divider()
st.markdown("""
---
**Educational SSH Honeypot Dashboard**

This dashboard displays data from your local honeypot server.
Data is stored in: `logs/honeypot_logs.json` and `logs/honeypot_logs.csv`

For detailed analysis and report generation, see the project documentation.
""")
