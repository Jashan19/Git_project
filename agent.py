from git_utils import get_changed_files, stage_files, unstage_files, commit_changes
from ai_commit import generate_commit_message
print("hello")
def run_agent():
    files = get_changed_files()
    if not files:
        print("No changes detected.")
        return

    print("Changed files:")
    # for i, f in enumerate(files):
    #     print(f"{i+1}. {f}")

    # selected = input("Enter file numbers to commit (comma-separated): ")
    # selected_files = [files[int(x)-1] for x in selected.split(",")]
    for f in files:
        print(" -", f)

    print("\nChoose an option:")
    print("1. Commit ALL files")
    print("2. Commit specific files by NAME")
    print("3. Cancel")

    choice = input("Enter 1/2/3: ").strip()

    # OPTION 1: ALL FILES
    if choice == "1":
        selected_files = files

    # OPTION 2: Select by file names
    elif choice == "2":
        print("\nEnter filenames to commit (comma-separated).")
        print("Example: app.py, utils/helper.js")
        names = input("Files: ")

        # Clean up spaces and match names
        selected_files = []
        for name in names.split(","):
            name = name.strip()
            if name in files:
                selected_files.append(name)
            else:
                print(f"⚠ File not found or unchanged: {name}")

        if not selected_files:
            print("No valid files selected.")
            return

    # OPTION 3: Cancel
    else:
        print("Cancelled.")
        return
    stage_files(selected_files)

    use_ai = input("Generate AI commit message? (y/n): ")
    if use_ai.lower() == "y":
        message = generate_commit_message(selected_files)
    else:
        message = input("Enter your commit message: ")

    commit_changes(message)
    print("Committed successfully!")
if __name__ == "__main__":
    run_agent()
