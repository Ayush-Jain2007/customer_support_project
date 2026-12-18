
import csv

# Sample customer information
customers = [
    ("aarav@gmail.com", "Login issue"),
    ("riya@gmail.com", "Payment failed"),
    ("kabir@gmail.com", "Refund request"),
    ("ananya@gmail.com", "Unable to reset password"),
    ("ishaan@gmail.com", "Order not delivered"),
    ("meera@gmail.com", "Account locked"),
    ("arjun@gmail.com", "Wrong item received"),
    ("sara@gmail.com", "Subscription cancellation"),
    ("dev@gmail.com", "App keeps crashing"),
    ("priya@gmail.com", "Invoice not received"),
    ("rahul@gmail.com", "Delivery delayed"),
    ("neha@gmail.com", "Payment charged twice"),
    ("rohan@gmail.com", "Unable to update profile"),
    ("simran@gmail.com", "Website loading slowly"),
    ("aditya@gmail.com", "Refund not received"),
    ("kavya@gmail.com", "Incorrect billing amount"),
    ("varun@gmail.com", "OTP not received"),
    ("isha@gmail.com", "Account verification issue"),
    ("manav@gmail.com", "Product damaged"),
    ("tanya@gmail.com", "Unable to track order")
]

statuses = ["open", "closed", "pending", "resolved"]
priorities = ["low", "medium", "high", "urgent"]

headers = [
    "ticket_id",
    "customer_email",
    "status",
    "priority",
    "created_at",
    "subject"
]

rows = []

# Generate 60 ticket records
for i in range(60):
    email, subject = customers[i % len(customers)]

    ticket_id = f"TKT{1001 + i}"

    status = statuses[i % len(statuses)]
    priority = priorities[i % len(priorities)]

    # Different date formats
    if i % 3 == 0:
        created_at = f"2026-12-{(i % 28) + 1:02d}"
    elif i % 3 == 1:
        created_at = f"{(i % 28) + 1:02d}/12/2026"
    else:
        created_at = f"Dec {(i % 28) + 1}, 2026"

    rows.append([
        ticket_id,
        email,
        status,
        priority,
        created_at,
        subject
    ])

# Introduce intentional data problems

# 1. Missing values
rows[3][1] = ""
rows[8][3] = ""
rows[12][4] = ""
rows[25][5] = ""

# 2. Extra spaces
rows[5][1] = "  riya@gmail.com  "
rows[10][2] = " pending "
rows[18][5] = "  Product damaged  "

# 3. Inconsistent capitalization
rows[2][2] = "OPEN"
rows[7][2] = "CLOSED"
rows[14][3] = "HIGH"
rows[20][2] = "Pending"

# 4. Strange date formats
rows[30][4] = "not-a-date"
rows[35][4] = "32/15/2026"

# 5. Duplicate ticket IDs
rows[40][0] = rows[5][0]
rows[50][0] = rows[15][0]

# Save everything to CSV
with open("tickets_raw.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(rows)

print("tickets_raw.csv created successfully!")
print("Total ticket records:", len(rows))