import csv
from datetime import datetime

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("tickets_raw.csv", "r", encoding="utf-8") as file:
    ticketsdict = csv.DictReader(file)
    tickets = list(ticketsdict)

blank_count = 0

for ticket in tickets:
    for value in ticket.values():
        if value == "":
            blank_count += 1

seen_ids = set()
duplicate_ids = set()

for ticket in tickets:
    if ticket["ticket_id"] in seen_ids:
        duplicate_ids.add(ticket["ticket_id"])
    seen_ids.add(ticket["ticket_id"])

for ticket in tickets:
    ticket["source_file"] = "tickets_raw.csv"
    ticket["ingested_at"] = current_time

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

with open("tickets_processed.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(tickets)