"""
File Organizer - Improved CLI Version
Supports CLI arguments, recursion, and dry-run mode.
"""

import sys
import argparse
from organizer import FileOrganizer
from utils import (
    is_valid_directory,
    count_files_by_category,
    get_files_in_directory
)


# ==============================
# 🔧 ARGUMENT PARSER
# ==============================
def parse_arguments():
    parser = argparse.ArgumentParser(description="File Organizer Tool")

    parser.add_argument(
        "-p", "--path",
        help="Directory path to organize"
    )

    parser.add_argument(
        "-r", "--recursive",
        action="store_true",
        help="Organize files recursively"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview without moving files"
    )

    return parser.parse_args()


# ==============================
# 📊 DISPLAY SUMMARY
# ==============================
def display_summary(summary: dict):
    print("\n" + "=" * 50)
    print("       ORGANIZATION COMPLETE")
    print("=" * 50)

    print(f"Files moved:   {summary['files_moved']}")
    print(f"Files skipped: {summary['files_skipped']}")
    print(f"Errors:        {summary['errors']}")

    if summary['errors'] > 0:
        print("\nError Details:")
        for err in summary['error_details']:
            print(f" - {err}")


# ==============================
# 🚀 MAIN FUNCTION
# ==============================
def main():
    args = parse_arguments()

    # If no CLI path → ask user
    if not args.path:
        args.path = input("Enter directory path: ").strip()

    # Validate path
    valid, error = is_valid_directory(args.path)

    if not valid:
        print(f"Error: {error}")
        sys.exit(1)

    print("\n🔍 Scanning files...")
    files = get_files_in_directory(args.path, recursive=args.recursive)

    if not files:
        print("No files found.")
        return

    # Show preview summary
    summary = count_files_by_category(files)

    print("\n📂 File Summary:")
    for k, v in summary.items():
        print(f"{k}: {v}")
    print(f"Total: {len(files)}")

    # Confirmation
    confirm = input("\nProceed? (y/n): ").lower()
    if confirm != "y":
        print("Cancelled.")
        return

    # Run organizer
    organizer = FileOrganizer(args.path)
    organizer.organize(
        dry_run=args.dry_run,
        recursive=args.recursive
    )

    # Show results
    result = organizer.get_summary()
    display_summary(result)


# ==============================
# ▶️ ENTRY POINT
# ==============================
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n❌ Cancelled by user.")