#Script name: log_analyser.py
#Python script to analyser authentication logs for suspicious activity
#Author: David R.



#create function to read log file
def read_log(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        for line in lines:
            if "Failed password" in line:
                parts = line.split()
                print(f"Time: {parts[2]} | IP: {parts[12]}")

log_file = input("Enter full file path with filename: ")
read_log(log_file)