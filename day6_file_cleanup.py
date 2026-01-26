import os

# Directory to clean 
TARGET_DIR = "automation_files"

def cleanup_files():
	files = os.listdir(TARGET_DIR)

	for file in files:
		if file.endswith(".log"):
			full_path = os.path.join(TARGET_DIR, file)
			os.remove(full_path)
			print(f"Deleted: {file}")

def main():
	print("Starting cleanup...")
	cleanup_files()
	print("Cleanup complete.")

main()

