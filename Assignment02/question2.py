# Adam Edwards
# CS 417 Assignment 02
# 9/09/2026 
# Used ChatGPT and Claude AI to help with this assignment.

# Given a month and the day of the week that’s the first of that month entered as arguments on the command
# line, write a program that prints a calendar for the month.

import sys

def main():
    month = sys.argv[1]
    first_day = sys.argv[2]

    month_days = {
        "January": 31,
        "February": 28,
        "March": 31,
        "April": 30,
        "May": 31,
        "June": 30,
        "July": 31,
        "August": 31,
        "September": 30,
        "October": 31,
        "November": 30,
        "December": 31
    }

    days = month_days[month]

    week_days = {
        "Sunday": 0,
        "Monday": 1,
        "Tuesday": 2,
        "Wednesday": 3,
        "Thursday": 4,
        "Friday": 5,
        "Saturday": 6
    }
    

    start_day = week_days[first_day]

    print("Month:", month)
    print()
    print("Sun Mon Tue Wed Thu Fri Sat")

    for i in range(start_day):
        print("    ", end="")

    for i in range(1, days + 1):
        print(f"{i:2d} ", end="")
        if (i + start_day) % 7 == 0:
            print()

if __name__ == "__main__":
    main()