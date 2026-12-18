import csv

with open("tickets_raw.csv", "r", encoding="utf-8") as file:
    ticketsdict = csv.DictReader(file)
    tickets = list(ticketsdict)

blank_count = 0

for ticket in tickets:
    for value in ticket.values():
        if value == "":
            blank_count += 1

print(f"Total blank fields: {blank_count}")

seen_ids = set()
duplicate_ids = set()

for ticket in tickets:
    if ticket["ticket_id"] in seen_ids:
        duplicate_ids.add(ticket["ticket_id"])
    seen_ids.add(ticket["ticket_id"])

print(duplicate_ids)