# 🖥️ Server Health Monitoring Tool (Python)

A lightweight Python script to monitor system health by tracking CPU, Memory (RAM), and Disk usage in real-time.  
This project is designed to support proactive system monitoring and automation for system administrators.

---

## 📌 Overview

In day-to-day system administration, monitoring server performance is critical to prevent downtime and performance issues.  
This tool helps in identifying resource utilization and provides alerts when usage exceeds defined thresholds.

---

## 🚀 Features

- Monitor CPU usage (%)
- Monitor Memory (RAM) utilization (%)
- Monitor Disk usage (%)
- Threshold-based warning alerts
- Simple and easy-to-use script
- No external dependencies except `psutil`

---

## 🛠️ Tech Stack

- **Language:** Python 3  
- **Library:** psutil  

---

## 📂 Project Structure

.
├── monitor.py
└── README.md

---

## ⚙️ Installation

### 1. Clone the Repository

git clone https://github.com/your-username/server-health-monitor.git  
cd server-health-monitor  

### 2. Install Dependencies

pip install psutil

---

## ▶️ Usage

Run the script using:

python monitor.py

---

## 📊 Example Output

🔍 System Health Check

CPU Usage: 45%  
Memory Usage: 62%  
Disk Usage: 70%  

⚠️ If any resource usage exceeds 80%, a warning message will be displayed.

---

## 🎯 Use Case

This project is useful for:
- System Administrators
- DevOps Engineers
- Beginners learning Python automation
- Monitoring local or server environments

---

## 📈 Future Enhancements

- Email alert integration  
- Scheduled monitoring (cron / task scheduler)  
- Log file generation  
- Web-based dashboard using Flask  
- Integration with monitoring tools  

---

## 👨‍💻 Author

Akshay Dandge  
System Administrator | Aspiring DevOps Engineer  

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub.
