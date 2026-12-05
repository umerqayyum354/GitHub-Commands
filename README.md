## Storage Estimator - Feature Version

## Purpose

A simple Python program that estimates how much storage a collection of files needs and how long it would take to upload them. It also calculates the total size of any backup copies.

The program was written for CS-117 Lab 10 (Computational Thinking & Python Fundamentals) and is used in Lab 11 to practice Git and GitHub.

## Features

- Takes the student name, number of files, average file size (MB), upload speed (Mbps) and number of backup copies as input.
- Rejects a negative file size and asks again until a valid value is entered.
- Calculates total storage in MB and GB.
- Calculates the ideal transfer time in seconds and minutes.
- Calculates the total backup size in MB and GB.

## How It Works

| Quantity                | Formula                        |
| ----------------------- | ------------------------------ |
| Total storage (MB)      | files x average size           |
| Total storage (GB)      | MB / 1024                      |
| Total size in megabits  | MB x 8 (1 byte = 8 bits)       |
| Transfer time (seconds) | megabits / upload speed (Mbps) |
| Transfer time (minutes) | seconds / 60                   |
| Total backup size       | backup copies x total storage  |

The transfer time is an ideal estimate. It assumes the full upload speed is available and ignores network delays.

## How to Run

1. Install Python 3 from [python.org](https://www.python.org/downloads/).
2. Open a terminal in this folder.
3. Run:

   ```
   python storage_estimator.py
   ```

4. Enter the values when prompted.

## Example Input/Output

**Input**

```
Enter your name: Umer
Enter number of files: 100
Enter average file size in MB: 5
Enter upload speed in Mbps: 50
Enter the required number of backup copies :2
```

**Output**

```
Student: Umer
Total storage (MB): 500.0
Approx. total storage (GB): 0.48828125
Ideal transfer time (seconds): 80.0
Ideal transfer time (minutes): 1.3333333333333333
Total Backup size in MB : 1000.0
Total Backup size in GB : 0.9765625
```

## Author

Muhammad Umer Qayyum
CMS ID: 594228
BESE-17A, NUST School of Electrical Engineering and Computer Science (SEECS)
