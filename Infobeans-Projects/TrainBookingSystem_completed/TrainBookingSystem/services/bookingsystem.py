from models.passenger import Passenger
from models.ticket import Ticket
from services.notification import (send_booking_notification,
                                   send_cancellation_notification)
from utils.validation import (get_int, get_name, get_age, get_gender,
                              get_mobile)
from rich.console import Console
from rich.panel import Panel
import random

console = Console()


def book_ticket(trains, bookings):

    train_no = get_int("Enter train number: ")

    # Find train
    for train in trains:

        if train.train_no == int(train_no):

            # Check seats
            if train.seats == 0:
                console.print("[bold red]No seats available![/]")
                return

            try:
                number_of_seats = int(input("Enter number of seats to book: "))
            except ValueError:
                console.print("[bold red]Please enter a valid number of seats.[/]")
                return

            if number_of_seats <= 0:
                console.print("[bold red]You must book at least one seat.[/]")
                return

            # Check requested seats
            if number_of_seats > train.seats:
                console.print(
                    "[bold red]Not enough seats available![/]"
                )
                return

            passengers = []
            for seat_number in range(1, number_of_seats + 1):
                print(f"\nEnter Passenger {seat_number} Details")

                name = get_name("Enter name: ")
                age = get_age("Enter age: ")
                gender = get_gender("Enter gender (M/F/O): ")
                mobile = get_mobile("Enter mobile number: ")

                passengers.append(
                    Passenger(name, age, gender, mobile)
                )

            # Calculate fare
            total_fare = train.fare * number_of_seats

            # Decrease seats
            train.seats -= number_of_seats

            # Generate PNR
            pnr = random.randint(100000, 999999)
            while any(b["pnr"] == pnr for b in bookings):
                pnr = random.randint(100000, 999999)

            # Booking details
            booking = Ticket(pnr, passengers, train,
                             number_of_seats, total_fare)

            bookings.append(booking)

            # Confirmation
            passenger_details = "\n".join(
                f"[bold cyan]Passenger {index}:[/] {passenger.name}, "
                f"Age: {passenger.age}, Gender: {passenger.gender}, "
                f"Mobile: {passenger.mobile}"
                for index, passenger in enumerate(passengers, start=1)
            )

            details = f"""
[bold cyan]PNR:[/] {pnr}
{passenger_details}

[bold cyan]Train:[/] {train.train_name}
[bold cyan]From:[/] {train.source}
[bold cyan]To:[/] {train.destination}
[bold cyan]Seats:[/] {number_of_seats}
[bold cyan]Total Fare:[/] ₹{total_fare}

[bold green]Status: CONFIRMED[/]
"""

            console.print(
                Panel(
                    details,
                    title="[bold green]🎫 TICKET BOOKED[/]",
                    border_style="green",
                    padding=(1, 2)
                )
            )
            send_booking_notification(booking)

            return

    console.print("[bold red]Train not found![/]")

def view_ticket(bookings):

    pnr = get_int("Enter PNR: ")

    for booking in bookings:

        if pnr == booking["pnr"]:

            passengers = booking["passengers"]
            train = booking["train"]
            number_of_seats = booking["seats"]
            total_fare = booking["total_fare"]

            # Passenger details
            passenger_details = "\n".join(
                f"[bold cyan]Passenger {index}:[/] "
                f"{passenger.name}, "
                f"Age: {passenger.age}, "
                f"Gender: {passenger.gender}, "
                f"Mobile: {passenger.mobile}"
                for index, passenger in enumerate(passengers, start=1)
            )

            # Ticket details
            details = f"""
[bold cyan]PNR:[/] {pnr}

{passenger_details}

[bold cyan]Train No:[/] {train.train_no}
[bold cyan]Train Name:[/] {train.train_name}
[bold cyan]From:[/] {train.source}
[bold cyan]To:[/] {train.destination}
[bold cyan]Departure:[/] {train.departure}
[bold cyan]Arrival:[/] {train.arrival}

[bold cyan]Total Seats:[/] {number_of_seats}
[bold cyan]Total Fare:[/] ₹{total_fare}

[bold green]Status: CONFIRMED[/]
"""

            console.print(
                Panel(
                    details,
                    title="[bold green]🎫 TICKET DETAILS[/]",
                    border_style="green",
                    padding=(1, 2)
                )
            )

            return

    console.print("[bold red]❌ PNR not found![/]")
def cancel_ticket(bookings):

    pnr = get_int("Enter PNR to cancel: ")

    for booking in bookings:

        if pnr == booking["pnr"]:

            train = booking["train"]
            number_of_seats = booking["seats"]

            # Add seats back to train
            train.seats += number_of_seats

            # Remove booking
            bookings.remove(booking)

            details = f"""
[bold cyan]PNR:[/] {pnr}
[bold cyan]Train:[/] {train.train_name}
[bold cyan]From:[/] {train.source}
[bold cyan]To:[/] {train.destination}
[bold cyan]Cancelled Seats:[/] {number_of_seats}

[bold green]Status: TICKET CANCELLED[/]
"""

            console.print(
                Panel(
                    details,
                    title="[bold red]🎫 TICKET CANCELLED[/]",
                    border_style="red",
                    padding=(1, 2)
                )
            )
            send_cancellation_notification(booking)

            return

    console.print("[bold red]❌ PNR not found![/]")
def view_all_bookings(bookings):

    if not bookings:
        console.print(
            Panel(
                "[bold yellow]No bookings available![/]",
                title="[bold red]📋 ALL BOOKINGS[/]",
                border_style="yellow",
                padding=(1, 2)
            )
        )
        return

    for booking in bookings:

        passengers = booking["passengers"]
        train = booking["train"]
        pnr = booking["pnr"]
        number_of_seats = booking["seats"]
        total_fare = booking["total_fare"]

        passenger_details = "\n".join(
            f"[bold cyan]Passenger {index}:[/] "
            f"{passenger.name}, "
            f"Age: {passenger.age}, "
            f"Gender: {passenger.gender}"
            for index, passenger in enumerate(passengers, start=1)
        )

        details = f"""
[bold cyan]PNR:[/] {pnr}

{passenger_details}

[bold cyan]Train No:[/] {train.train_no}
[bold cyan]Train Name:[/] {train.train_name}
[bold cyan]From:[/] {train.source}
[bold cyan]To:[/] {train.destination}
[bold cyan]Seats:[/] {number_of_seats}
[bold cyan]Total Fare:[/] ₹{total_fare}

[bold green]Status: CONFIRMED[/]
"""

        console.print(
            Panel(
                details,
                title="[bold green]🎫 BOOKING DETAILS[/]",
                border_style="bright_blue",
                padding=(1, 2)
            )
        )