from dateutil import parser

class Workout(object):
    cal_pr_hr = 200
    def __init__(self, start, end, calories=None):
        self.start = parser.parse(start)
        self.end = parser.parse(end)
        self.calories = calories
        self.icon = '😓'
        self.kind = 'Workout'
    def get_start(self):
        return self.start
    def get_end(self):
        return self.end
    def get_calories(self):
        if self.calories == None:
            return Workout.cal_pr_hr * (self.end - self.start).total_seconds() / 3600
        else:
            return self.calories
    def set_start(self, start):
        self.start = start
    def set_end(self, end):
        self.end = end
    def set_calories(self, calories):
        self.calories = calories

myWorkout = Workout('9/30/2021 1:35 PM', '9/30/2021 1:57 PM', 200)

# w_one = Workout('1/1/2021 3:30 PM', '1/1/2021 4:00 PM')
# w_two = Workout('1/1/2021 3:35 PM', '1/1/2021 4:00 PM', 300)
# print(w_one.get_calories())
# print(w_two.get_calories())

class RunWorkout(Workout):
    cals_per_km = 100
    def __init__(self, start, end, elev = 0, calories = None):
        super().__init__(start, end, calories)
        self.icon = '🏃‍♀️'
        self.kind = 'Running'
        self.elev = elev
    def get_elev(self):
        return self.elev
    def set_elve(self, e):
        self.elev = e
    # def get_calories(self):
        
    

def total_calories(workouts):
    cals = 0
    for w in workouts:
        cals += w.get_calories()
    return cals
def total_elevation(run_workouts):
    elev = 0
    for w in run_workouts:
        elev += w.get_elev()
    return elev

w1 = Workout('9/30/2021 1:35 PM','9/30/2021 2:05 PM')
w2 = Workout('9/30/2021 4:35 PM','9/30/2021 5:05 PM')
rw1 = RunWorkout('9/30/2021 1:35 PM','9/30/2021 3:35 PM', 100)
rw2 = RunWorkout('9/30/2021 1:35 PM','9/30/2021 3:35 PM', 200)
print(total_calories([w1,w2,rw1,rw2]))
print(total_elevation([rw1,rw2]))