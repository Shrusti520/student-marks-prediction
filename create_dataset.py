import pandas as pd
import random

hours = []
marks = []

for i in range(120):   # 120 students
    h = round(random.uniform(1,10),2)
    m = 10*h + random.randint(-5,5)

    hours.append(h)
    marks.append(m)

data = pd.DataFrame({
    "Hours": hours,
    "Marks": marks
})

data.to_csv("student_data.csv", index=False)

print("Dataset created successfully")