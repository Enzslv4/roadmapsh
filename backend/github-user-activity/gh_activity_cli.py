from gh_activity import GHActivity
import urllib.error
import sys

USAGE = """\
Usage:
  github-activity "<username>"
"""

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

    username = args[0]

    user_activity = GHActivity(username)

    try:
        user_activity.query_user()
        treated_data = user_activity.treat_data()
        if not treated_data:
            print("No recent activity.")
        for activity in treated_data:
            print(activity)
    except urllib.error.HTTPError as e:
        return treate_error(e, username)
    except urllib.error.URLError as e:
        print("Failed to connect to the internet.")
        return 1
    except OSError as e:
        print(f"Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())