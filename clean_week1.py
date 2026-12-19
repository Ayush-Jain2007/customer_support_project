import csv
from datetime import datetime

with open("tickets_processed.csv", "r", encoding="utf-8") as file:
    tickets = list(csv.DictReader(file))

blank_count = 0

for ticket in tickets:
    for value in ticket.values():
        if value.strip() == "":
            blank_count += 1

for ticket in tickets:
    if ticket["customer_email"].strip() == "":
        ticket["customer_email"] = "unknown"

    if ticket["priority"].strip() == "":
        ticket["priority"] = "unknown"
    
    if ticket["subject"].strip() == "":
        ticket["subject"] = "No subject"

for ticket in tickets:
    for key in ticket.keys():
        ticket[key] = ticket[key].strip()
    
    ticket["priority"] = ticket["priority"].lower()
    ticket["status"] = ticket["status"].lower()

date_formats = [
    "%d/%m/%Y",
    "%b %d, %Y",
    "%Y-%m-%d"
]

def clean_date(date_string):
    for date_format in date_formats:
        try:
            return datetime.strptime(date_string, date_format).strftime("%Y-%m-%d")
        except ValueError:
            continue

    return "invalid"

# for ticket in tickets:
#     print(ticket["created_at"])

# YYYY-MM-DD
# DD/MM/YYYY
# Month Day, YYYY

for ticket in tickets:
    ticket["created_at"] = clean_date(ticket["created_at"])

# for ticket in tickets:
#     print(ticket["created_at"])

# valid_dates = 0
# invalid_dates = 0

# for ticket in tickets:
#     if ticket["created_at"] == "invalid":
#         invalid_dates += 1
#     else:
#         valid_dates += 1

# print("Valid dates:", valid_dates)
# print("Invalid dates:", invalid_dates)

# for ticket in tickets:
#     if ticket["created_at"] == "invalid":
#         print(ticket)

seen_ids = set()
duplicate_ids = set()

for ticket in tickets:
    if ticket["ticket_id"] in seen_ids:
        duplicate_ids.add(ticket["ticket_id"])
    seen_ids.add(ticket["ticket_id"])

unique_tickets = []
seen_ids = set()

for ticket in tickets:
    if ticket["ticket_id"] in seen_ids:
        continue

    unique_tickets.append(ticket)
    seen_ids.add(ticket["ticket_id"])

# print("Original records:", len(tickets))
# print("Unique records:", len(unique_tickets))
# print("Removed records:", len(tickets) - len(unique_tickets))

# for ticket in unique_tickets:
#     print(ticket["ticket_id"])
# for ticket in tickets:
#     if ticket["customer_email"].strip() == "":
#         print(ticket)
#     if ticket["priority"].strip() == "":
#         print(ticket)
#     if ticket["subject"].strip() == "":
#         print(ticket)
fieldnames = [
    "ticket_id",
    "customer_email",
    "status",
    "priority",
    "created_at",
    "subject",
    "source_file",
    "ingested_at"
]

with open("tickets_cleaned.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(unique_tickets)