def process_logs(logs, min_level):
    cleaned_data = []
    new_list = []
    for data in logs:
        if not data:
            continue
        raw_data = data.replace('-', '').replace('[', '').replace(']','').split('  ')
        message = raw_data[1]
        parts_of_data = raw_data[0].split()
        time = parts_of_data[1][:5]
        sever_level = parts_of_data[2]
        cleaned_data.append([sever_level, time, message])
    
    for data in cleaned_data:
        if min_level == 'INFO':
            new_list.append(f'{data[0]} ({data[1]}): {data[2]}')
        elif min_level == 'WARNING':
            if data[0] != 'INFO':
                new_list.append(f'{data[0]} ({data[1]}): {data[2]}')
        elif min_level == 'ERROR' == data[0]:
                new_list.append(f'{data[0]} ({data[1]}): {data[2]}')
    return new_list

log_data = [
    "2023-10-01 08:30:00 [INFO] - User 'admin' logged in.",
    "2023-10-01 08:31:15 [INFO] - Service started successfully.",
    "2023-10-01 09:05:22 [WARNING] - Disk space is running low.",
    "",
    "2023-10-01 09:15:00 [ERROR] - Database connection failed.",
    "2023-10-01 09:15:05 [ERROR] - Failed to process user request.",
    "2023-10-01 10:00:45 [INFO] - User 'guest' logged out."
]
warnings_and_errors = process_logs(log_data, "WARNING")
print(warnings_and_errors)

errors_only = process_logs(log_data, "ERROR")
print(errors_only)

all_logs = process_logs(log_data, "INFO")
print(all_logs)