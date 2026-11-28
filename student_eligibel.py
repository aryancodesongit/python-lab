import pandas as pd

n = int(input())
data = []
for _ in range(n):
    parts = input().split()
    name = parts[0]
    marks = int(parts[1])
    attendance = int(parts[2])
    data.append([name, marks, attendance])

df = pd.DataFrame(data, columns=['Name', 'Marks', 'Attendance'])

eligible = df[(df['Marks'] >= 60) & (df['Attendance'] >= 75)]

if eligible.empty:
    print("No Eligible Students")
else:
    eligible = eligible.sort_values(by=['Marks', 'Name'], ascending=[False, True])
    print(eligible.to_string(index=False))
    print(f"Total Eligible Students: {len(eligible)}")
