from rich.console import Console

console = Console()


def get_int(prompt, min_value=None, max_value=None):
    """Keep asking until the user enters a valid whole number (within range)."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            console.print("[bold red]Please enter a valid number.[/]")
            continue

        if min_value is not None and value < min_value:
            console.print(f"[bold red]Value must be at least {min_value}.[/]")
            continue
        if max_value is not None and value > max_value:
            console.print(f"[bold red]Value must be at most {max_value}.[/]")
            continue
        return value


def get_name(prompt):
    """Name must contain only letters and spaces."""
    while True:
        name = input(prompt).strip()
        if name and name.replace(" ", "").isalpha():
            return name
        console.print("[bold red]Name must contain only letters and spaces.[/]")


def get_age(prompt):
    return get_int(prompt, 1, 120)


def get_gender(prompt):
    """Accepts M/F/O or Male/Female/Other (any case)."""
    options = {"m": "Male", "male": "Male",
               "f": "Female", "female": "Female",
               "o": "Other", "other": "Other"}
    while True:
        gender = input(prompt).strip().lower()
        if gender in options:
            return options[gender]
        console.print("[bold red]Enter Male / Female / Other (M/F/O).[/]")


def get_mobile(prompt):
    """Indian mobile number: 10 digits, starting with 6-9."""
    while True:
        mobile = input(prompt).strip()
        if mobile.isdigit() and len(mobile) == 10 and mobile[0] in "6789":
            return mobile
        console.print("[bold red]Enter a valid 10-digit mobile number.[/]")
