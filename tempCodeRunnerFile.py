lid_dates = 0
invalid_dates = 0

for ticket in tickets:
    if ticket["created_at"] == "invalid":
        invalid_dates += 1
    else:
        valid_dates += 1

print("Valid dates:", valid_dates)
print("Invalid dates:", invalid_dates)

for ticket in tickets:
    if ticket["created_at"] == "invalid":
        print(ticket)