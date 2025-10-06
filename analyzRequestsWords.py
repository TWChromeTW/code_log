import pandas as pd

#filtred table (DataFrame)
def save_only_2columns(df: pd.DataFrame):
    df_filtred = df.explode("message")

    df_filtred = df_filtred.drop(
        columns=[col for col in df_filtred.columns if col not in ["message", "category"]]
    ) #save only msg and category columns

    df_filtred = df_filtred[df_filtred["category"].isin(["Create request"])] #search and save only Create request msg

    return df_filtred

def most_popular_req(df: pd.DataFrame):
    df_txt_req = save_only_2columns(df)

    df_txt_req["message"] = df_txt_req["message"].str.split(':', n = 1).str[1] #split by ':', because i need text only after ':'

    txt_req_counts = df_txt_req["message"].value_counts().reset_index() #count each requset (from largest to smallest)
    txt_req_counts.columns = ["message", "count"] #rename (just for me :) )

#return results
    res = f"The most popular requset:{txt_req_counts["message"].to_list()[0]}" + f" ({txt_req_counts["count"].to_list()[0]} times)"

    return res

def average_words(df: pd.DataFrame):
    df_txt_req = save_only_2columns(df)

    df_txt_req = df_txt_req.drop(columns=["category"]) #delete category

    df_txt_req["message"] = df_txt_req["message"].str.split(': ', n = 1).str[1] #split by ':', because i need text only after ':'

#change column "message" to list and work with him
    message_list = df_txt_req["message"].to_list()

#return results
    res = f"Average words in request: {round((len(' '.join(message_list).split(' ')) / len(message_list)), 2)}"

    return res