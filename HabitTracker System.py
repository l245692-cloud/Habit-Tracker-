class User:
    def __init__(self, name, age):
        self.__name = name  
        self.__age = age

    def get_name(self):
        return self.__name
    
class FoodEntry:
    def __init__(self, food_name, calories):
        self._food_name = food_name  
        self._calories = calories

    def display(self):
        return self._food_name + " (" + str(self._calories) + " cal)"

class DailyLog:
    def __init__(self, date):
        self._date = date
        self._entries = []

    def add_entry(self, entry):
        self._entries.append(entry)

    def display(self):
        print("Log for " + self._date + ":")
        for entry in self._entries:
            print("  " + entry.display())
        print("Total calories: " + str(self.total_calories()))

    def total_calories(self):
        total = 0
        for entry in self._entries:
            total += entry._calories
        return total

class HabitTracker:
    def __init__(self, user):
        self._user = user
        self._logs = {}  
        self._filename = "C:\\food_log.txt"
        self._load_data()

    def add_food(self, date, food, calories):
        if date not in self._logs:
            self._logs[date] = DailyLog(date)
        entry = FoodEntry(food, calories)
        self._logs[date].add_entry(entry)
        print("Entry added.")

    def view_today(self, today):
        if today in self._logs:
            self._logs[today].display()
        else:
            print("No entries today.")

    def view_past(self, today):
        dates = sorted(self._logs.keys())
        for date in dates:
            if date != today:
                if date in self._logs:
                    self._logs[date].display()

    def daily_summary(self, today):
        if today in self._logs:
            total = self._logs[today].total_calories()
            print("Today's total: " + str(total) + " cal")
            streak = self._calculate_streak(today)
            if streak >= 3:
                print("Streak: " + str(streak) + " days")
            else:
                print("Keep going!")
        else:
            print("No data today.")

    def _date_to_num(self, date_str):
        try:
            y, m, d = map(int, date_str.split('-'))
            return y * 365 + m * 30 + d
        except:
            return 0  

    def _calculate_streak(self, today):
        if not self._logs:
            return 0
        dates = sorted(self._logs.keys(), reverse=True)
        current = self._date_to_num(today)
        streak = 0
        expected = current
        i = 0
        while i < len(dates):
            d_num = self._date_to_num(dates[i])
            if d_num == expected:
                streak += 1
                expected -= 1
            else:
                break
            i += 1
        return streak

    def _save_data(self):
        try:
            f = open(self._filename, "w")
            for date in self._logs:
                for entry in self._logs[date]._entries:
                    f.write(date + "," + entry._food_name + "," + str(entry._calories) + "\n")
            f.close()
        except:
            print("Error saving data.")

    def _load_data(self):
        try:
            f = open(self._filename, "r")
            lines = f.readlines()
            f.close()
            for line in lines:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    date = parts[0]
                    food = parts[1]
                    cal = int(parts[2])
                    if date not in self._logs:
                        self._logs[date] = DailyLog(date)
                    entry = FoodEntry(food, cal)
                    self._logs[date].add_entry(entry)
        except:
            pass  

    def save_and_exit(self):
        self._save_data()
        print("Data saved. Goodbye!")

if __name__ == "__main__":

    try:
        name = input("Name: ")
        age = int(input("Age: "))
        today = input("Today's date (YYYY-MM-DD): ")
        user = User(name, age)
        tracker = HabitTracker(user)
        while True:
            print("\n1. Add food entry")
            print("2. View today's log")
            print("3. View past logs")
            print("4. View daily report/summary")
            print("5. Save and exit")

            choice = input("Choose: ")

            if choice == "1":
                date = input("Date (YYYY-MM-DD, blank for today): ")
                if not date:
                    date = today
                food = input("Food: ")
                cal = int(input("Calories: "))
                tracker.add_food(date, food, cal)

            elif choice == "2":
                tracker.view_today(today)

            elif choice == "3":
                tracker.view_past(today)

            elif choice == "4":
                tracker.daily_summary(today)

            elif choice == "5":
                tracker.save_and_exit()
                break

    except ValueError:
        print("Invalid input. Please enter numbers where required.")

    except:
        print("An error occurred.")


