import os

def get_entry_line():
    """Returns the moon's entry line."""
    return "You talk to me a lot. I talk back maybe once a century. You're not good at listening."

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w") as f:
        f.write(get_entry_line() + "\n")

if __name__ == "__main__":
    main()
