tickets = [
    {"id": 101, "user": "Aarav", "issue": "Login OTP not arriving", "status": "OPEN"}
]
next_id = 102

class TicketService:
    @staticmethod
    def create_ticket(user: str, issue: str) -> dict:
        global next_id
        ticket = {"id": next_id, "user": user, "issue": issue, "status": "OPEN"}
        next_id += 1
        tickets.append(ticket)
        return ticket

    @staticmethod
    def list_tickets() -> list:
        return tickets

    @staticmethod
    def close_ticket(ticket_id: int) -> dict:
        for ticket in tickets:
            if ticket["id"] == int(ticket_id):
                ticket["status"] = "CLOSED"
                return ticket
        return {"error": f"Ticket {ticket_id} not found"}
