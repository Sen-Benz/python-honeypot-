# Quick Start Guide

Get your honeypot up and running in 5 minutes!

## Prerequisites
- Windows, Mac, or Linux
- Python 3.7+ installed
- ~30 MB disk space

## Step 1: Check Python (1 minute)

```powershell
python --version
```

Should show `Python 3.7+`. If not, install from https://www.python.org/downloads/

## Step 2: Navigate to Project (30 seconds)

```powershell
cd "c:\Users\admin\New folder\honeypot-project"
```

Or wherever you saved the honeypot-project folder.

## Step 3: Start Honeypot (1 minute)

```powershell
python src/honeypot_server.py
```

You should see:
```
[2024-01-08 10:15:23] Honeypot starting...
[2024-01-08 10:15:23] Listening on 127.0.0.1:2222
[2024-01-08 10:15:23] Press Ctrl+C to stop
```

✓ Leave this running in the terminal!

## Step 4: Open New Terminal (30 seconds)

Open a second PowerShell/Terminal window.

## Step 5: Test the Honeypot (1 minute)

In the NEW terminal:

```powershell
cd "c:\Users\admin\New folder\honeypot-project"
python tests/test_client.py
```

You should see successful connections and attack logs.

## Step 6: Analyze Results (30 seconds)

```powershell
python analysis/analyze_logs.py
```

You'll see statistics about the attacks!

## Step 7: Generate Report (30 seconds)

```powershell
python analysis/generate_report.py
```

Creates `HONEYPOT_REPORT.md` with professional analysis.

## Done! ✓

You've successfully:
- ✓ Built a honeypot
- ✓ Simulated attacks
- ✓ Analyzed the data
- ✓ Generated a report

### Next Steps

1. **Read the full documentation:**
   - `docs/SETUP.md` - Detailed setup
   - `docs/HOW_IT_WORKS.md` - Technical details
   - `docs/ANALYSIS_GUIDE.md` - How to interpret data

2. **Customize your honeypot:**
   - Edit `config.json` to change port
   - Modify `tests/test_client.py` for different credentials
   - Create custom analysis scripts

3. **Write your project report:**
   - Copy `docs/RESULTS_TEMPLATE.md`
   - Fill in with your actual data
   - Submit to class or add to portfolio

## Troubleshooting

### "Port already in use"
Change port in `config.json` from 2222 to 3333

### "Python not found"
Install Python 3.7+ from python.org

### "No logs created"
Make sure test_client shows "Successful connections: X"

### "Can't connect to honeypot"
Check that honeypot is running in the first terminal

## Quick Reference

```powershell
# Start honeypot
python src/honeypot_server.py

# Test it (new terminal)
python tests/test_client.py

# Analyze data
python analysis/analyze_logs.py

# Generate report
python analysis/generate_report.py

# Stop honeypot (in honeypot terminal)
Ctrl + C
```

---

**Happy honeypot experimenting!** 🔒
