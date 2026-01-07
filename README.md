# Educational SSH Honeypot Project

A beginner-friendly honeypot for learning cybersecurity fundamentals through hands-on observation of attacker behavior.

## ⚠️ CRITICAL SAFETY & ETHICS NOTICE

### Legal Disclaimer
- **Use this honeypot ONLY on your own systems or authorized networks**
- Honeypots are legal ONLY when:
  - Deployed on YOUR OWN equipment
  - Deployed in ISOLATED environments (local VM or private lab)
  - NOT used to track/hack attackers (leave that to professionals)
  - NOT connected to any network you don't control
  
- **Unauthorized monitoring is ILLEGAL** in most jurisdictions
- Consult your local laws and school policies before deployment
- Never use this to launch counter-attacks or identify attackers for retaliation

### Ethical Considerations
- This project is for **LEARNING ONLY**
- Attackers who interact with your honeypot are potentially committing crimes
- You are NOT responsible for their actions
- Do NOT attempt to prosecute or retaliate
- Do NOT share attacker IP addresses publicly without context
- The goal is to understand threats, not to "catch" attackers

### Safety Rules
1. **Isolate completely**: Run on a local machine or VM with NO network access beyond your control
2. **Monitor resources**: Ensure the honeypot doesn't consume all system resources
3. **Never expose**: Don't accidentally expose this to the real internet
4. **Document everything**: Keep records of what you're doing and why
5. **Get permission**: If in school/work, get written approval before starting

---

## 📚 What is a Honeypot?

A **honeypot** is a security tool that simulates a vulnerable system to attract attackers. Instead of blocking attacks, it:

1. **Welcomes** the attacker safely
2. **Records** their behavior
3. **Allows** observation without risk

### Why Learn This?
- Understand how attackers work
- Learn about common attack techniques
- See real-world exploitation patterns
- Practice incident response
- Build defensive skills

### Types of Honeypots
- **Low-interaction**: Simulates a service (like SSH) - SAFE for beginners ✅
- **High-interaction**: Full fake OS - requires expertise ❌

**This project uses LOW-INTERACTION**, which is safe for learning.

---

## 🎯 Project Overview

### What This Honeypot Does

```
Attacker → [Honeypot SSH Service] → Logs Everything → Safe Analysis
```

### Key Features

| Feature | Details |
|---------|---------|
| **Service** | Fake SSH server on port 2222 |
| **Auth** | Always rejects login (no real access) |
| **Logging** | Captures IP, username, password, timestamp |
| **Format** | JSON & CSV for easy analysis |
| **Safety** | No shell access ever granted |
| **Isolation** | Runs locally only |

---

## 📦 Project Structure

```
honeypot-project/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── src/
│   ├── honeypot_server.py   # Main SSH honeypot
│   └── logger.py            # Logging utilities
├── logs/
│   ├── honeypot_logs.json   # Raw attack logs
│   └── honeypot_logs.csv    # CSV export
├── analysis/
│   ├── analyze_logs.py      # Log analysis tool
│   └── generate_report.py   # Report generation
├── docs/
│   ├── SETUP.md             # Installation guide
│   ├── HOW_IT_WORKS.md      # Technical details
│   ├── ANALYSIS_GUIDE.md    # How to analyze logs
│   └── RESULTS_TEMPLATE.md  # Project report template
├── tests/
│   ├── test_client.py       # Safe testing script
│   └── test_server.py       # Unit tests
└── config.json              # Configuration file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Windows, macOS, or Linux
- ~50 MB disk space
- No special network setup needed

### 5-Minute Setup

```bash
# 1. Clone or download this project
cd honeypot-project

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the honeypot
python src/honeypot_server.py

# 4. In another terminal, test it
python tests/test_client.py

# 5. Analyze logs
python analysis/analyze_logs.py
```

See `docs/SETUP.md` for detailed instructions.

---

## 📖 Key Concepts (For Beginners)

### SSH (Secure Shell)
- Remote access protocol - like using a computer from far away
- Normally uses port 22
- Our honeypot uses port 2222 to avoid conflicts

### Attack Pattern: Brute Force
Attacker tries many username/password combinations:

```
Try: root/123456
Try: admin/password
Try: user/12345
... (repeat thousands of times)
```

Our honeypot **logs this** but **always rejects it** safely.

### Why Port 2222?
- Port 22 might be in use
- Lower ports need special permissions
- Port 2222 is higher and safer for learning
- Real SSH stays untouched

---

## 📋 Files Overview

### Main Files You'll Use

1. **honeypot_server.py** - The actual honeypot
   - Listens on port 2222
   - Accepts SSH connections
   - Rejects all logins
   - Logs everything

2. **analyze_logs.py** - Data analysis
   - Shows most common usernames
   - Shows most common passwords
   - Lists IPs by attack count
   - Generates statistics

3. **test_client.py** - Safe testing
   - Tests your honeypot locally
   - Simulates attacker behavior
   - Doesn't require real SSH client

---

## 🔍 What You'll Learn

By completing this project, you'll understand:

- ✅ How honeypots work
- ✅ SSH basics and common attacks
- ✅ Logging and monitoring
- ✅ Data analysis fundamentals
- ✅ Security testing principles
- ✅ Incident response basics
- ✅ Ethical hacking constraints

---

## 📚 Complete Documentation

- **[SETUP.md](docs/SETUP.md)** - Step-by-step installation
- **[HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md)** - Technical architecture
- **[ANALYSIS_GUIDE.md](docs/ANALYSIS_GUIDE.md)** - Analyzing your data
- **[RESULTS_TEMPLATE.md](docs/RESULTS_TEMPLATE.md)** - Your final project report

---

## ⚡ Running the Honeypot

### Start the Server
```bash
python src/honeypot_server.py
```

Expected output:
```
[2024-01-08 10:15:23] Honeypot starting...
[2024-01-08 10:15:23] Listening on 0.0.0.0:2222
[2024-01-08 10:15:23] Press Ctrl+C to stop
```

### Test Locally (Safe Way)
```bash
python tests/test_client.py
```

### Stop the Server
```bash
Press Ctrl+C in the terminal
```

---

## 📊 Analyzing Results

### View Logs (JSON)
```bash
python analysis/analyze_logs.py
```

### Generate Report
```bash
python analysis/generate_report.py
```

### Export to CSV
The CSV file is auto-generated in `logs/honeypot_logs.csv`

---

## ⚙️ Configuration

Edit `config.json` to change:
```json
{
  "port": 2222,
  "listen_address": "0.0.0.0",
  "timeout": 10,
  "log_format": "json"
}
```

⚠️ **Important**: Always use `"0.0.0.0"` only for local testing or VMs!

---

## 🛡️ Safety Checklist

Before you start, verify:

- [ ] I have read the Legal Disclaimer section
- [ ] This is on MY personal computer or authorized VM
- [ ] The VM/machine is NOT connected to any real network
- [ ] I have written permission (if required by school/work)
- [ ] I understand I'm learning, not law enforcement
- [ ] I will NOT attempt to hack back or track attackers
- [ ] I will NOT share logs without removing sensitive data

**If you cannot check all boxes, DO NOT proceed.**

---

## 🔧 Troubleshooting

### "Port Already in Use"
```bash
# Use a different port in config.json (e.g., 3333)
```

### "Permission Denied"
```bash
# On Linux/Mac, you might need:
sudo python src/honeypot_server.py
```

### "Module Not Found"
```bash
# Reinstall dependencies:
pip install --upgrade -r requirements.txt
```

### "Can't connect from outside"
```bash
# This is GOOD! Honeypot is isolated as intended.
# Only test from the same machine.
```

---

## 📝 Project Report Structure

Your final submission should include:

1. **Objectives** - What you wanted to learn
2. **Methodology** - How you built the honeypot
3. **Results** - What you observed
4. **Conclusion** - What you learned
5. **Logs & Analysis** - Data from your honeypot
6. **Lessons Learned** - Security insights

See `docs/RESULTS_TEMPLATE.md` for a complete template.

---

## 🎓 Learning Path

### Phase 1: Setup (30 minutes)
- Install Python
- Install dependencies
- Start honeypot

### Phase 2: Testing (30 minutes)
- Run test client
- Generate some logs
- View logs

### Phase 3: Analysis (1-2 hours)
- Analyze log patterns
- Create summary statistics
- Generate report

### Phase 4: Documentation (1-2 hours)
- Write objectives
- Document methodology
- Create conclusions
- Compile final report

**Total Time: 3-5 hours**

---

## 📚 Additional Resources

### Learn More About
- [What is SSH?](https://en.wikipedia.org/wiki/Secure_Shell)
- [Honeypots in Practice](https://en.wikipedia.org/wiki/Honeypot_(computing))
- [Ethical Hacking Ethics](https://en.wikipedia.org/wiki/Computer_security)
- [Password Security](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

---

## 📞 Getting Help

If something doesn't work:

1. Check `docs/SETUP.md` for setup issues
2. Check `docs/HOW_IT_WORKS.md` for technical questions
3. Review error messages carefully
4. Check that Python 3.7+ is installed: `python --version`

---

## ✅ Next Steps

1. Read `docs/SETUP.md` for installation
2. Follow the setup instructions
3. Run the honeypot
4. Test with `test_client.py`
5. Analyze your logs
6. Write your project report
7. Submit with confidence!

---

## 📄 License & Attribution

This educational project is provided for learning purposes.
Modify and adapt as needed for your school/portfolio.

---

**Remember: This is for learning. Use it responsibly. Stay ethical. Stay safe.** 🔒

---

*Last Updated: January 2024*
*Designed for Beginners in Cybersecurity*
