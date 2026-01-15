import os
from datetime import datetime

LOG_DIRECTORY = "logs"  #This tells the program where the log files are located

# Global in-memory storage
LOGS = []   #This list stores all parsed logs


def load_logs():
    """
    Reads all log files from directory and parses them.
    This runs once when server starts.
    """
    LOGS.clear() #Ensures logs are not duplicated if the function runs again
    log_id = 1

    for filename in os.listdir(LOG_DIRECTORY):  #Reads all files inside logs directory
        file_path = os.path.join(LOG_DIRECTORY, filename)  #Create file path

        with open(file_path, "r") as file:   #Opens the file in read mode and with ensures the file is closed automatically
            for line in file:       #Reads one log entry at a time
                parts = line.strip().split("\t") #Removes extra spaces/newlines and Splits the line using tab character and get timestamp, level, component, message

                # Skip invalid lines
                if len(parts) != 4:
                    continue

                timestamp, level, component, message = parts

                LOGS.append({           # All logs are stored in LOGS
                    "id": log_id,
                    "timestamp": datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S"),
                    "level": level,
                    "component": component,
                    "message": message
                })

                log_id += 1
