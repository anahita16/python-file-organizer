import os
import shutil
import logging
from datetime import datetime

# Source folder to organize
SOURCE_FOLDER = "Downloads"

# File categories
CATEGORIES = {
    "Documents": [".doc", ".docx", ".txt", ".ppt", ".pptx"],
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Media": [".mp4", ".mkv", ".mp3", ".wav"]
}

# Logging setup
logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# Statistics dictionary
stats = {
    "Documents": 0,
    "PDFs": 0,
    "Images": 0,
    "Media": 0,
    "Others": 0
}


# Function to determine category
def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"


files_moved = 0

# Create base folders
for category in CATEGORIES:
    os.makedirs(os.path.join(SOURCE_FOLDER, category), exist_ok=True)

os.makedirs(os.path.join(SOURCE_FOLDER, "Others"), exist_ok=True)

# Traverse files
for file in os.listdir(SOURCE_FOLDER):

    source_path = os.path.join(SOURCE_FOLDER, file)

    # Skip folders
    if os.path.isdir(source_path):
        continue

    filename, extension = os.path.splitext(file)

    category = get_category(extension)

    # Create Year and Month folders
    year = str(datetime.now().year)
    month = datetime.now().strftime("%B")

    destination_folder = os.path.join(
        SOURCE_FOLDER,
        category,
        year,
        month
    )

    os.makedirs(destination_folder, exist_ok=True)

    destination_path = os.path.join(destination_folder, file)

    # Duplicate handling
    counter = 1

    while os.path.exists(destination_path):
        new_name = f"{filename}_{counter}{extension}"
        destination_path = os.path.join(destination_folder, new_name)
        counter += 1

    try:
        shutil.move(source_path, destination_path)

        files_moved += 1
        stats[category] += 1

        logging.info(f"Moved {file} to {category}")

    except Exception as e:
        logging.error(f"Error moving {file}: {e}")

# Final output
print("\n--------------------------------")
print(f"{files_moved} files organized successfully!")
print("--------------------------------\n")

print("File Statistics:")

for category, count in stats.items():
    print(f"{category}: {count}")

print("\nOrganization completed successfully.")