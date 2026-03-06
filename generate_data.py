import pandas as pd
import random

data = []

for i in range(100):
    hours = random.uniform(1,10)
    sleep = random.uniform(5,9)
    attendance = random.uniform(60,100)

    marks = hours*8 + sleep*2 + attendance*0.3 + random.uniform(-5,5)

    data.append([hours, sleep, attendance, marks])

df = pd.DataFrame(data, columns=["Hours","Sleep","Attendance","Marks"])

df.to_csv("student_data.csv", index=False)

print("Dataset created successfully")