"""
file to parse log in table (DataFrame)
struct:
    raw_line - full line's text
    month
    day
    time (hours:minute:second)
    host
    service
    id
    level (in this log only INFO)
    message - text after level
    category
"""

import re
import pandas as pd

#func to split each msg to category
def classify_message(msg: str) -> str:
    if not isinstance(msg, str): #if msg not string
        return "Other"
    msg = msg.lower()

#general part
    if "incoming conn" in msg:
        return "Connection"
    elif "on conn" in msg and "new query" in msg:
        return "Create request"
    elif "-" in msg:
        return "Request's text"
    elif "sending query" in msg:
        return "Send request"
    elif "result has been taken from memcached" in msg:
        return "Take from cache"
    elif "result has been set to memcached" in msg:
        return "Save in cache"
    elif "end query" in msg:
        return "End request"
    elif "spcd::handlerequest" in msg:
        return "Request processing"
    else:
        return "Other"

#func for create table (DataFrame)
def load_and_prepare_data(file_path: str):
    with open(file_path, "r") as f:
        lines = f.readlines()

    df = pd.DataFrame(lines, columns=["raw_line"])

    pattern = re.compile(
        r"^(?P<month>\w{3})\s+(?P<day>\d{1,2})\s+(?P<time>\d{2}:\d{2}:\d{2})\s+(?P<host>\S+)\s+(?P<service>\S+):\s+(?P<id>\[[^\]]+\])\s+\[[^\]]+\]\s+(?P<level>\w+):\s+(?P<message>.*)$"
    ) #regular phrase - pattern for table

    parsed = df["raw_line"].str.extract(pattern) #use pattern

    df_parsed = pd.concat([df, parsed], axis=1)

    df_parsed["message"] = df_parsed["message"].fillna('')

    df_parsed["category"] = df_parsed["message"].apply(classify_message)

    return df_parsed