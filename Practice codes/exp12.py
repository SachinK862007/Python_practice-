import os
def display_directory(path, level=0):
    try:
        items = os.listdir(path)
    except PermissionError:
        print(" " * level + "[Permission Denied]")
        return

    for item in items:
        full_path = os.path.join(path, item)
        if os.path.isdir(full_path):
            print(" " * level + f"[Folder] {item}")
            display_directory(full_path, level + 4)
        else:
            print(" " * level + f"[File] {item}")

def main():
    path = input("Enter directory path: ")

    if not os.path.exists(path):
        print("Invalid path!")
        return
    print("\nDirectory Structure: \n")
    display_directory(path)

if __name__ == "__main__":
    main()
