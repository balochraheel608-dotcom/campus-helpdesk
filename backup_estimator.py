import math


def ask_positive(message, whole=False):
    """Keep asking until the user types a number greater than zero."""
    while True:
        text = input(message)
        try:
            value = int(text) if whole else float(text)
        except ValueError:
            print("Please enter a whole number." if whole else "Please enter a number.")
            continue
        if value > 0 and math.isfinite(value):
            return value
        print("The value must be greater than zero.")


count = ask_positive("Number of files: ", whole=True)

total_mb = 0
for i in range(1, count + 1):
    total_mb += ask_positive(f"Size of file {i} in MB: ")

storage_gb = ask_positive("Available storage in GB: ")
speed = ask_positive("Speed in Mbps: ")
copies = ask_positive("Number of backup copies: ", whole=True)
total_mb = total_mb * copies

storage_mb = storage_gb * 1024
seconds = total_mb * 8 / speed

print(f"Total size: {total_mb:.2f} MB")
print(f"Estimated time: {seconds:.2f} seconds")

if total_mb <= storage_mb:
    print("The backup fits.")
    free_mb = storage_mb - total_mb
    if free_mb < storage_mb * 0.10:
        print(f"Warning: low space. Only {free_mb:.2f} MB will be left.")
else:
    print(f"The backup does NOT fit. You need {total_mb - storage_mb:.2f} MB more.")
