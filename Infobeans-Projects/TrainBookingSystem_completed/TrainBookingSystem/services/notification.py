from rich.console import Console

console = Console()


def _masked(mobile):
    return "XXXXXX" + str(mobile)[-4:]


def send_booking_notification(ticket):
    """Simulated SMS to the first passenger's mobile number."""
    contact = ticket.passengers[0]
    console.print(
        f"[dim]📱 SMS sent to {_masked(contact.mobile)}: "
        f"PNR {ticket.pnr} - {ticket.train.train_name} "
        f"({ticket.train.source} → {ticket.train.destination}) CONFIRMED. "
        f"Seats: {ticket.seats}, Fare: ₹{ticket.total_fare}[/]"
    )


def send_cancellation_notification(ticket):
    contact = ticket.passengers[0]
    console.print(
        f"[dim]📱 SMS sent to {_masked(contact.mobile)}: "
        f"PNR {ticket.pnr} - {ticket.train.train_name} CANCELLED. "
        f"{ticket.seats} seat(s) released.[/]"
    )
