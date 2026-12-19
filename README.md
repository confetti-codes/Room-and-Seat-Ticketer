# Room and Seat Ticketer

Room and Seat Ticketer is a small command-line program for managing venue accounts, room layouts, and seat assignments. This is an introductory project to Python, built to practice core programming concepts in a practical application.

## What You Can Do

- Create and switch between accounts, each with its own room, row, and seat limits.
- Assign a ticket to a chosen seat or automatically find the first available seat.
- List tickets and available seats, and remove or clear tickets.
- Update account settings and password-protect account changes.

## Concepts Practiced

- Python modules, imports, classes, methods, and inheritance.
- Variables, strings, numbers, lists, and dictionaries.
- Functions, conditionals, loops, and exception handling.
- Command-line input/output and parsing commands and arguments.
- Reading and writing JSON files for account settings.
- Password hashing with salts, and working with timestamps.

## Getting Started

You need Python 3 installed. The project uses only Python's standard library; no extra packages are required.

1. Open a terminal in the project folder.
2. Start the program:

   ```sh
   python Main.py
   ```

3. On the first run, follow the prompts to create an account. On later runs, create or switch to an account as needed.
4. Enter `help` in the program to see all available commands and their arguments. For example:

   ```text
   ticket-auto Alex
   tickets-list
   seats-available
   ```

Command names are case-insensitive. Command arguments are separated by spaces, so account names and customer names cannot contain spaces.

## Limitations and Things to Learn Next

- Tickets are kept in memory and are cleared when the program exits. Account settings are saved as JSON files in the `Accounts` folder.
- This is a local, single-process command-line application; it does not provide a database, web interface, or shared access for multiple users.
- Input validation, automated tests, and more robust data persistence are areas that could be expanded as the project develops.

Feedback is welcome. Please [open an issue](https://github.com/confetti-codes/Room-and-Seat-Ticketer/issues) for feedback or bug reports.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for the full license text.