import pandas as pd
import re

def analyz_time(df: pd.DataFrame):
    pattern = re.compile(r"done, spent") #pattern for search line only with "done, spent"

    start_time = int(df["raw_line"].to_list()[0].split(' ')[2][-2:])
    end_time = int(df["raw_line"].to_list()[-1].split(' ')[2][-2:])

    df_msg_req = df.explode("message")

    df_msg_req = df_msg_req.drop(
        columns=[col for col in df_msg_req.columns if col != "message"]
    ) #save only column - message

    df_msg_req = df_msg_req[df_msg_req["message"].str.contains(pattern, na=False)] #save only msg with pattern

    df_msg_req.rename(columns={"message" : "time"}, inplace=True)

    time_list = df_msg_req["time"].to_list() #all request's time in list (str)

    all_time = [float(elem.split(' ')[6]) for elem in time_list] #all request's time in list (float)

#return results
    avg_req = f"Average request's time: {round((sum(all_time) / len(all_time)), 2)} ms"
    max_req = f"Max request's time: {max(all_time)} ms"
    avg_req_in_sec = f"Average request's time in second: {round((len(all_time) / (end_time - start_time + 1)), 2)}"

    return [avg_req, max_req, avg_req_in_sec]