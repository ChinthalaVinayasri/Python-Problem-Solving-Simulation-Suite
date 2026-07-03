INNER_WIDTH = 46
BORDER_WIDTH = 50


def shorten_text(text, limit):
    # If a line gets too long, I trim it and add ...
    text = str(text)

    if len(text) <= limit:
        return text

    if limit <= 3:
        return "." * limit

    return text[: limit - 3] + "..."


def build_line(text):
    line_text = shorten_text(text, INNER_WIDTH)
    return "*" + line_text.center(INNER_WIDTH) + "*"


def generate_invites(guest_list, event_details):
    invites = {}
    border = "*" * BORDER_WIDTH

    for guest in guest_list:
        # The name shares the line with "Dear", so I leave space for that
        name_text = shorten_text(
            guest["Name"],
            INNER_WIDTH - len("Dear ") - len(","),
        )

        affiliation = shorten_text(guest["Affiliation"], INNER_WIDTH)
        email = guest["Email"]

        lines = [
            border,
            build_line("Saraswati Puja Invitation"),
            build_line("Utkal Parishad, IIT Kanpur"),
            build_line(""),
            build_line(f"Dear {name_text},"),
            build_line(affiliation),
            build_line(""),
            build_line(f"Date: {event_details['Date']}"),
            build_line(f"Venue: {event_details['Venue']}"),
            build_line(f"Schedule: {event_details['Schedule']}"),
            border,
        ]

        invites[email] = "\n".join(lines)

    return invites


def main():
    n = int(input("Enter number of guests: "))
    guest_list = []

    for i in range(n):
        print(f"\nEnter details for guest {i + 1}:")

        guest = {
            "Name": input("Name: "),
            "Affiliation": input("Affiliation: "),
            "Email": input("Email: "),
        }

        guest_list.append(guest)

    print("\nEnter event details:")

    event_details = {
        "Date": input("Date: "),
        "Venue": input("Venue: "),
        "Schedule": input("Schedule: "),
    }

    invites = generate_invites(guest_list, event_details)

    print("\nGenerated Invitations:\n")

    for email, card in invites.items():
        print(f"Invitation for {email}")
        print(card)
        print("-" * 60)


if __name__ == "__main__":
    main()
