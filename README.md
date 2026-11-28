# Python Lab - Samples

## Q1: NumPy Array Analyzer - array_analyzer.py

### Sample 1 - Normal Case
Input:
5
10 20 30 40 50
Output:
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at odd indices: [20 40]
Array after adding 5: [15 25 35 45 55]

### Sample 2 - Negative Numbers / Zero Case
Input:
4
-5 0 5 -10
Output:
Maximum: 5
Minimum: -10
Mean: -2.50
Elements at odd indices: [0 -10]
Array after adding 5: [0 5 10 -5]

### Sample 3 - Mixed Case
Input:
6
3 7 2 9 1 8
Output:
Maximum: 9
Minimum: 1
Mean: 5.00
Elements at odd indices: [7 9 8]
Array after adding 5: [8 12 7 14 6 13]

## Q2: Pandas Filtering and Sorting - student_eligible.py

### Sample 1 - Eligible Students
Input:
4
Aryan 85 90
Priya 70 80
Rahul 55 90
Sneha 65 70
Output:
Aryan 85 90
Priya 70 80
Total Eligible Students: 2

### Sample 2 - No Eligible Students
Input:
2
Aman 50 60
Riya 40 80
Output:
No Eligible Students

### Sample 3 - Tied Marks
Input:
3
Zara 80 90
Aman 80 85
Kabir 80 95
Output:
Aman 80 85
Kabir 80 95
Zara 80 90
Total Eligible Students: 3
