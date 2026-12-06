def get_season(month):
    if month in (12, 1, 2):
        return "winter"
    elif month in (3, 4, 5):
        return "spring"
    elif month in (6, 7, 8):
        return "summer"
    elif month in (9, 10, 11):
        return "autumn"
    else:
        return "unknown"
    
print(get_season(6))   
print(get_season(2))   
print(get_season(9))   
print(get_season(3))   
print(get_season(15))  
