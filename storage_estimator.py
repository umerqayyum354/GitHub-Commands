student_name = input("Enter your name: ")

file_count = int(input("Enter number of files: "))

average_size_mb = float(input("Enter average file size in MB: "))


while average_size_mb < 0 :
    print("File size cannot be negative.")
    average_size_mb = float(input("Enter average file size in MB: "))


upload_speed_mbps = float(input("Enter upload speed in Mbps: "))        # Upload speed is in mega bytes per second.

number_of_backup_copies = int(input("Enter the required number of backup copies :"))


total_MB = file_count * average_size_mb                               # Formula to find the total mega bytes
total_GB = total_MB / 1024
total_KB = total_MB * 1024             
total_megabits = total_MB * 8                               # because 1 megabit = 1 mega byte * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
total_backup_in_KB = number_of_backup_copies * total_KB
total_backup_in_MB = number_of_backup_copies * total_MB
total_backup_in_GB = total_backup_in_MB / 1024

#Ouput Display :

print("Student:", student_name)
print("Approx. Total storage (KB):", total_KB)
print("Total storage (MB):", total_MB)
print("Approx. total storage (GB):", total_GB)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Total Backup size in KB :" , total_backup_in_KB)         # Output in form of KB : the issue of the reviewer
print("Total Backup size in MB :" , total_backup_in_MB)         # Optional Challenge Solved here
print("Total Backup size in GB :" , total_backup_in_GB)

# Lab 12: decision logic
available_gb = float(input("Enter available storage in GB: "))

if total_GB <= available_gb:
    print("Storage result: FITS")
    print("Remaining GB:", round(available_gb - total_GB, 2))
else:
    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_GB - available_gb, 2))

if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")


