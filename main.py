from constraint import Problem


people = ["Menaged", "Shon", "Ron", "Ori", "Alma", "Shachar", "Lia"]
chores = ["Lunch", "Dinner", "Dishes", "Cleaning", "Super", "Toilet"]
days = ["Tue", "Wed", "Thu", "Fri", "Sat", "Sun", "Mon"]

problem = Problem()

for c in chores:
    for d in days:
        name = f"{c}_{d}"

        # continue