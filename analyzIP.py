import pandas as pd
import re

#search and return all IP (str) in list
def find_ips(text: str):
    if not isinstance(text, str):
        return []

    ip_re = re.compile(r"(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}") #find only IP
    return ip_re.findall(text)

def analyze_ips(df: pd.DataFrame):
    df_ips = df
    df_ips["ips"] = df_ips["raw_line"].apply(find_ips)
    df_ips = df.explode("ips")

    df_ips = df_ips.dropna(subset=["ips"]) #delete all collumns than besides ips

    df_ips = df_ips[["ips"]].reset_index(drop=True)
#return results
    return df_ips["ips"].unique()