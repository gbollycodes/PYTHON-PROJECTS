from datetime import datetime

def get_day_of_week(year, month, day):
    """
    Returns the day of the week for a given date.
    """
    try:
        date = datetime(year, month, day)
        return date.strftime("%A")
    except ValueError:
        return None


def get_user_birthday():
    """
    Ask user to input their birthday (day, month, and birth year)
    """
    print("🎂 Birthday Information")
    print("-" * 40)
    
    while True:
        try:
            day = int(input("Enter birth day (1-31): "))
            month = int(input("Enter birth month (1-12): "))
            year = int(input("Enter birth year (e.g. 1995): "))
            
            # Basic validation
            if month < 1 or month > 12:
                print("❌ Month must be between 1 and 12.")
                continue
            if day < 1 or day > 31:
                print("❌ Day must be between 1 and 31.")
                continue
            if year < 1900 or year > datetime.now().year:
                print("❌ Please enter a valid birth year.")
                continue
                
            # Validate the actual date
            if get_day_of_week(year, month, day) is None:
                print("❌ Invalid date. Please check your input.")
                continue
                
            print(f"✅ Birthday set to: {month:02d}/{day:02d}/{year}\n")
            return day, month, year
            
        except ValueError:
            print("❌ Please enter valid numbers.")


def print_future_birthdays(birth_day, birth_month, years_ahead=10):
    """
    Print the day of the week for the birthday in the next N years.
    """
    current_year = datetime.now().year
    
    print("📅 YOUR BIRTHDAY DAY OF THE WEEK FOR THE NEXT 10 YEARS")
    print("=" * 65)
    
    for i in range(years_ahead + 1):   # Include current year
        future_year = current_year + i
        day_name = get_day_of_week(future_year, birth_month, birth_day)
        
        if day_name:
            if i == 0:
                label = "This year"
            elif i == 1:
                label = "Next year"
            else:
                label = f"In {i} years"
                
            print(f"{label:15} ({future_year}): {day_name}")
        else:
            print(f"Invalid date for year {future_year}")


def main():
    """Main function"""
    print("🎉 Birthday Day of Week Predictor\n")
    
    # Get user input
    day, month, birth_year = get_user_birthday()
    
    # Show future birthdays
    print_future_birthdays(day, month, years_ahead=10)
    
    print("\n" + "=" * 65)
    print("Note: Your birthday (month & day) repeats every year.")


# Run the program
if __name__ == "__main__":
    main()