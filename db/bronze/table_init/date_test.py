from datetime import datetime




my_time=datetime.now()
my_time_minus_year=datetime.now()
if __name__=="__main__":
    print("Our current time is:")
    print(my_time)
    print("The date is :")
    print(my_time.date)
