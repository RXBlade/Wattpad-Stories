import sys

def main():
    if len(sys.argv) != 3:
        print("Usage: python -m apps.cli.main <command> <path>")
        sys.exit(1)

    command = sys.argv[1]
    path = sys.argv[2]

    if command == "ingest":
        from packages.ingest import cli as ingest_cli
        ingest_cli.run(path)
    elif command == "validate":
        # Add validation logic here
        print(f"Validating {path}")
    else:
        print("Unknown command")
        sys.exit(1)

if __name__ == "__main__":
    main()