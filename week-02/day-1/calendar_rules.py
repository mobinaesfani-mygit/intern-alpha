# this program take a year and month  then  checked is that leap or not and  give days and season your data

year = int(input("Year: "))
month = int(input("Month (1-12): "))

is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if month < 1 or month > 12 :
    print("Error: month must be between 1 and 12")

else:
    match month:
        case 2:
            if is_leap:
                days = 29
            else:
                days = 28

        case 4 | 6 | 9 | 11:
            days = 30

        case _:
            days = 31

    
    match month:
        case 12 | 1 | 2:
            season = "winter"
        case 3 | 4 | 5:
            season = "spring"
        case 6 | 7 | 8:
            season = "summer"
        case 9 | 10 | 11:
            season = "autumn"

    print(
        f"year: {year}  month: {month}  "
        f"=>  Leap: {is_leap}, days: {days}, season: {season}"
    )