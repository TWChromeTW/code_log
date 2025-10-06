from logParser import load_and_prepare_data
from analyzIP import analyze_ips
from analyzRequestsWords import most_popular_req, average_words
from analyzRequestsTime import analyz_time

if __name__ == "__main__":
    LOG_FILE_PATH = "spcd.log.11"

    main_df = load_and_prepare_data(LOG_FILE_PATH) #return table for work (DataFrame)

#separate function for tasks
    ip_list = analyze_ips(main_df)
    print("All ip:")
    for elem in ip_list: print('\t', elem, ", ")
    print(f"Count of ip: {len(ip_list)}")

    popular_req = most_popular_req(main_df)
    print(popular_req)

    avg_words = average_words(main_df)
    print(avg_words)

    list_of_time = analyz_time(main_df)
    for elem in list_of_time: print(elem)