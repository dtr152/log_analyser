#Script name: log_analyser.py
#Python script to analyser authentication logs for suspicious activity
#Author: David R.

#create function to read log file
def read_log():
    with open("sample.log", "r") as f:
        lines = f.readlines()
        for line in lines:
            if "Failed password" in line:
                parts = line.split()
                print(f"Time: {parts[2]} | IP: {parts[12]}")

read_log()