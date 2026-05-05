import os

filename = "CS4.txt"

print("--- Task 1: Basic File Reading ---")
with open(filename, 'r') as f:
    content_read = f.read() 
    
with open(filename, 'r') as f:
    first_line_check = f.readline() 
    
with open(filename, 'r') as f:
    all_lines = f.readlines() 

print(f"Total number of lines: {len(all_lines)}")
print(f"First 2 lines:\n{''.join(all_lines[:2])}")
print(f"Last 2 lines:\n{''.join(all_lines[-2:])}")

print("\n--- Task 2: Log Classification ---")
log_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}

for line in all_lines:
    for keyword in log_counts.keys():
        if keyword in line:
            log_counts[keyword] += 1

print("Log Results Dictionary:", log_counts)

print("\n--- Task 3: Write Filtered Files ---")
info_lines = [line for line in all_lines if "INFO" in line]
warning_lines = [line for line in all_lines if "WARNING" in line]
error_lines = [line for line in all_lines if "ERROR" in line]

with open("info_logs.txt", "w") as f:
    f.writelines(info_lines)

with open("warning_logs.txt", "w") as f:
    f.write("".join(warning_lines))

with open("error_logs.txt", "w") as f:
    f.write("".join(error_lines))

print("Filtered files (info_logs.txt, warning_logs.txt, error_logs.txt) created.")

print("\n--- Task 4: Search Feature ---")
user_keyword = input("Enter keyword to search (e.g., ERROR): ")
search_matches = [line for line in all_lines if user_keyword.upper() in line]

with open("search_result.txt", "w") as f:
    f.writelines(search_matches)

print(f"Matching lines for '{user_keyword}':")
for match in search_matches:
    print(match.strip())

print("\n--- File Pointer (seek) Operations ---")
with open(filename, 'rb') as f:
    print("First 50 chars:", f.read(50).decode())
    
    f.seek(0)
    print("Back to Beginning, first 10 chars:", f.read(10).decode())
    
    file_size = os.path.getsize(filename)
    f.seek(file_size // 2)
    print("Middle content:", f.read(30).decode(), "...")
    
    f.seek(-100, 2)
    print("Last 100 characters:", f.read().decode())