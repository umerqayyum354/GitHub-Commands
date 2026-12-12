# Lab 12 - Digital Storage Batch Analyzer
student_name = input("Enter your name: ")

file_count = int(input("Enter number of files: "))
while file_count <= 0:
    print("Number of files must be greater than zero.")
    file_count = int(input("Enter number of files: "))

available_gb = float(input("Enter available storage in GB: "))
while available_gb <= 0:
    print("Available storage must be positive.")
    available_gb = float(input("Enter available storage in GB: "))

upload_speed_mbps = float(input("Enter upload speed in Mbps: "))    # Mbps = megabits per second
while upload_speed_mbps <= 0:
    print("Transfer speed must be positive.")
    upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

number_of_backup_copies = int(input("Enter the required number of backup copies: "))
while number_of_backup_copies < 0:
    print("Backup copies cannot be negative.")
    number_of_backup_copies = int(input("Enter the required number of backup copies: "))

# for loop with an accumulator to add up the file sizes
total_MB = 0
for file_number in range(1, file_count + 1):
    file_mb = float(input("Enter size for file " + str(file_number) + " (MB): "))
    while file_mb <= 0:
        print("File size must be positive.")
        file_mb = float(input("Re-enter size for file " + str(file_number) + " (MB): "))
    total_MB = total_MB + file_mb

total_KB = total_MB * 1024
total_GB = total_MB / 1024
total_megabits = total_MB * 8                  # 1 megabyte = 8 megabits
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
total_backup_in_KB = number_of_backup_copies * total_KB
total_backup_in_MB = number_of_backup_copies * total_MB
total_backup_in_GB = total_backup_in_MB / 1024

# Output display
print("Student:", student_name)
print("Total storage (KB):", total_KB)
print("Total storage (MB):", total_MB)
print("Total storage (GB):", round(total_GB, 2))
print("Ideal transfer time (seconds):", round(transfer_seconds, 2))
print("Ideal transfer time (minutes):", round(transfer_minutes, 2))
print("Total backup size in KB:", total_backup_in_KB)
print("Total backup size in MB:", total_backup_in_MB)
print("Total backup size in GB:", round(total_backup_in_GB, 2))

# Do the files fit?
if total_GB <= available_gb:
    print("Storage result: FITS")
    print("Remaining GB:", round(available_gb - total_GB, 2))
else:
    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_GB - available_gb, 2))

# Transfer time category
if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")
