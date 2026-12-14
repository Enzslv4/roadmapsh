from expense_tracker import ExpenseTracker
import sys

USAGE = """\
Usage:
  e-tracker add --description "<description>" --amount "<amount>"
  e-tracker list
  e-tracker summary --month "<month>"
  e-tracker delete --id "<id>"
  e-tracker update --id "<id>" --name "<name>" --amount "<amount>" """

def treate_error(error, username):
    if error.code == 404:
        print(f"Error: user {username} not found.", file=sys.stderr)
    elif error.code == 403:
        print("Error: reached requests limit: 60.", file=sys.stderr)
    else:
        print(f"Error: {error.code}", file=sys.stderr)
    return 1

def main():
    args = sys.argv[1:]
    if not args:
        print(USAGE)
        return 1

    command = args[0]

    if command == "add":
        description = args[1]
        amount = args[2]
    elif command == "summary":
        month = args[1]
    elif command == "delete":
        id = args[1]
    elif command == "update":
        id = args[1]
        name = args[2]
        amount = args[3]

    try:
        pass
    except OSError as e:
        print(f"Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())