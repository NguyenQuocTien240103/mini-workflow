import csv
import json

# Đọc dữ liệu từ emails.csv
leave_requests = []
with open('emails.csv', mode='r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        # Lọc nếu "leave" xuất hiện trong subject hoặc body (case-insensitive)
        if 'leave' in row['subject'].lower() or 'leave' in row['body'].lower():
            leave_requests.append({
                "id": int(row['id']),
                "sender": row['sender'],
                "type": "leave_request"
            })

# Xuất ra file leave_request.json
with open('leave_request.json', 'w', encoding='utf-8') as jsonfile:
    json.dump(leave_requests, jsonfile, indent=4)

# In kết quả để kiểm tra
print(json.dumps(leave_requests, indent=4))

