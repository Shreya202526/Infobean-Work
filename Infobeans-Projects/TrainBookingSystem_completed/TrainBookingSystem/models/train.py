from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from utils.validation import get_int


console = Console()


class Train:

    def __init__(self, train_no, train_name, source, destination,
                 departure, arrival, fare, seats, coach):

        self.train_no = train_no
        self.train_name = train_name
        self.source = source
        self.destination = destination
        self.departure = departure
        self.arrival = arrival
        self.fare = fare
        self.seats = seats
        self.coach = coach

    def display_train(self):
        details = f"""
[bold cyan]Train Number:[/] {self.train_no}
[bold cyan]Train Name:[/] {self.train_name}
[bold cyan]Route:[/] {self.source} → {self.destination}
[bold cyan]Departure:[/] {self.departure}
[bold cyan]Arrival:[/] {self.arrival}
[bold cyan]Fare:[/] ₹{self.fare}
[bold cyan]Coach:[/] {self.coach}
[bold cyan]Available Seats:[/] {self.seats}
"""
        console.print(
            Panel(
                details,
                title="[bold green]TRAIN DETAILS[/]",
                border_style="green",
                padding=(1, 2)
            )
        )

    
    @staticmethod
    def show_menu():
        menu = """
      [bold cyan]1.[/] View All Trains
      [bold cyan]2.[/] Search Train
      [bold cyan]3.[/] Check Seat Availability
      [bold cyan]4.[/] Book Ticket
      [bold cyan]5.[/] View Ticket (PNR)
      [bold cyan]6.[/] Cancel Ticket
      [bold cyan]7.[/] View All Bookings
      [bold red]8.[/] Exit System
      """


        console.print(
            Panel(
                menu,
                title="[bold yellow]🚆 RAILWAY RESERVATION SYSTEM[/]",
                subtitle="[green]Safe Journey, Happy Journey![/]",
                border_style="bright_blue",
                padding=(2, 2)
            )
        )

def search_train(trains):
    search=input("Enter the train number/name/source/destination: ").strip().lower()

    found=False
    table=Table(title="Search Train")

    table.add_column("Train no.")
    table.add_column("Train Name")
    table.add_column("Source")
    table.add_column("Destination")
    table.add_column("Seats")
    table.add_column("Fare")

    for train in trains:
        if( search==str(train.train_no).lower() 
           or search==train.train_name.lower()
           or search==train.source.lower()
           or search==train.destination.lower()
        ):
            table.add_row(str(train.train_no),
                train.train_name,
                train.source,
                train.destination,
                str(train.seats),
                f"₹{train.fare}"
                 )
            found=True
    if found==True:
        console.print(table)
    else:
        console.print("[bold red] NO Train Found[/bold red]")


def check_seat_availability(trains):
        train_no=get_int("Enter the train no: ")

        for train in trains:
            if train.train_no==train_no:
                details=f"""
               [bold cyan]Train Number:[/]{train.train_no}
               [bold cyan]Train Name:[/]{train.train_name}
               [bold cyan]Route:[/]{train.source} → {train.destination}
               [bold cyan]Coach:[/] {train.coach}
               [bold cyan]Available Seats:[/] {train.seats}
                """
                console.print(
                    Panel(
                        details,
                        title="[bold green]SEAT AVAILABILITY[/]",
                        border_style="green",
                        padding=(1, 2)
                    )
                )

                return

        console.print(
            "[bold red]Train not found![/]"
        )