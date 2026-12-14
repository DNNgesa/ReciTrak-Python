from db_manager import load_db
from recitrak import run_recitrak


def main():
    data = load_db()
    run_recitrak(data)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSession interrupted. Exiting ReciTrak!")
