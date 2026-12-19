from models.train import Train,search_train,check_seat_availability
from services.bookingsystem import book_ticket,view_ticket,cancel_ticket,view_all_bookings
from rich.console import Console
from rich.table import Table
from utils.validation import get_int


console = Console()
bookings=[]
trains = [
    Train(101, "Rajdhani Express", "Delhi", "Mumbai",
          "16:55", "08:35", 1500, 45, "3A"),

    Train(102, "Shatabdi Express", "Bhopal", "Delhi",
          "06:00", "14:00", 1200, 30, "CC"),

    Train(103, "Duronto Express", "Mumbai", "Kolkata",
          "17:15", "20:10", 1800, 25, "2A")
]


while True:
    Train.show_menu()
    choice = get_int("Enter your choice: ")
    match choice:
        case 1:
            table = Table(title="TRAIN TICKET BOOKING SYSTEM",
                          title_style="bold cyan",
                          border_style="bright_blue")

            table.add_column("Train No.", style="yellow")
            table.add_column("Train Name", style="bold white")
            table.add_column("Route", style="green")
            table.add_column("Departure", style="cyan")
            table.add_column("Arrival", style="cyan")
            table.add_column("Fare (Rs.)", style="magenta")
            table.add_column("Seats", style="bright_green")
            table.add_column("Coach", style="bright_yellow")

            for train in trains:
                table.add_row(
                    str(train.train_no),
                    train.train_name,
                    f"{train.source} - {train.destination}",
                    train.departure,
                    train.arrival,
                    str(train.fare),
                    str(train.seats),
                    train.coach
                )

            console.print(table)
        case 2:
            search_train(trains)
        case 3:
            check_seat_availability(trains)
        case 4:
            book_ticket(trains, bookings) 
        case 5:
            view_ticket(bookings)
        case 6:
            cancel_ticket(bookings)
        case 7:
            view_all_bookings(bookings)
        case 8:
            print("Goodbye!")
            raise SystemExit
        case _:
            console.print("[bold red]Invalid choice! Please enter a number between 1 and 8.[/]")
