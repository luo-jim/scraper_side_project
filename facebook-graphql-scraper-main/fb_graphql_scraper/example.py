# -*- coding: utf-8 -*-
from fb_graphql_scraper.facebook_graphql_scraper import FacebookGraphqlScraper as fb_graphql_scraper
import csv

# Example.1 - without logging in
if __name__ == "__main__":
    facebook_user_name = "groups/577850223315906"
    facebook_user_id = "577850223315906"
    days_limit = 100 # Number of days within which to scrape posts
    driver_path = R"C:\Users\t0930\Desktop\fb_scan\chromedriver-win64\chromedriver.exe"
    fb_spider = fb_graphql_scraper(driver_path=driver_path, open_browser=True)
    res = fb_spider.get_user_posts(fb_username_or_userid=facebook_user_id, days_limit=days_limit,display_progress=True)
    def print_post_dict(dict_value):
        print("data type", type(dict_value) )
        # print("post type", type(dict_value[0]))
        for key,value in dict_value.items():
            if isinstance(value, dict):
                print("this key is dict" ,key)
                print_post_dict(dict_value[key])
            else : 
                print(f" {key} : {value}")
    print("-----------------------------\n\n")
    print("-----------------------------\n\n")
    # print("result all",res)
    print("fb_username_or_userid",res["fb_username_or_userid"])
    print("profile",res["profile"])
    data = res["data"]
    print(type(data))
    print("-----------------------------\n\n")
    # print("data",data)
    
    print("-----------------------------\n\n")
    for i in range(0,2):
        print("data type", type(data) )
        print("post type", type(data[i]))
        print("post : ", data[i])
        for key,value in data[i].items():
            if isinstance(value, dict):
                print("this key is dict" ,key)
                print_post_dict(value)
            else : 
                print(f" {key} : {value}")
        print("-----------------------------\n\n")
    print("-----------------------------\n\n")

    print("data[0]",data[0])
    
    print("-----------------------------\n\n")
    
    
        


    # print("post_id",data[0]["post_id"])
    # print("post_url",data[0].get("post_url"))
    # print("-----------------------------")
    # print("post_id",res["data"].get("post_id"))
    # print("-----------------------------")
    # print("post_url",res["data"].get("post_url"))



    
    
    
    # with 
# ## Example.2 - login in your facebook account to collect data
# if __name__ == "__main__":
#     facebook_user_name = "love.yuweishao"
#     facebook_user_id = "100044253168423"
#     fb_account = "09130306jim@gmail.com"
#     fb_pwd = "tkdy1234"
#     days_limit = 30 # Number of days within which to scrape posts
#     driver_path = R"C:\Users\t0930\Desktop\fb_scan\chromedriver-win64\chromedriver.exe"
#     fb_spider = fb_graphql_scraper(fb_account=fb_account,fb_pwd=fb_pwd, driver_path=driver_path, open_browser=True)
#     res = fb_spider.get_user_posts(fb_username_or_userid=facebook_user_name, days_limit=days_limit,display_progress=True)
#     print("result all",res)
#     print("fb_username_or_userid",res["fb_username_or_userid"])
#     print("profile",res["profile"])
#     data = res["data"]
#     print(type(data))
#     print("-----------------------------")
#     print("data",data)
#     print("data(0)",data(0))
#     print("post_id",data(0)["post_id"])
#     print("post_url",data(0).get("post_url"))
#     print("-----------------------------")
#     print("post_id",res["data"].get("post_id"))
#     print("-----------------------------")
#     print("post_url",res["data"].get("post_url"))

    
