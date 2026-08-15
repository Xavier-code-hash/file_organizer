from pathlib import Path

system_folders = [
  "Desktop",
  "Documents",
  "Downloads",
  "Music",
  "Pictures",
  "Videos"
]

file_extension = {
  ".txt": "Text",
  ".py": "Python", 
  ".lua": "Lua",
  ".r": "R program",
  ".kt": "Kotlin",
  ".html": "Web",
  ".css": "Web",
  ".dart": "Dart",
  ".go": "Go",
  ".rb": "Ruby",
  ".c": "C Program",
  ".cpp": "C++ Program",
  ".dos": "DOS",
  ".sys": "System Files",
  ".bat": "Batch",
  ".exe": "Executable Files",
  ".pdf": "PDF Documents",
  ".java": "Java",
}

create_custom_location = []

main_directory = Path.home()

for folder in system_folders:
  create_path = main_directory / folder

  if not create_path.exists():
    continue

  for current_file in create_path.iterdir():
    print(f"Current items:\n -{current_file}")

    if current_file.is_dir():
      print(f"Directory: {current_file}")
      continue

    if current_file.is_file():
      extension = current_file.suffix.lower()
      destination_name = file_extension.get(extension)

      if destination_name is None:
        print(f"No category found for: {current_file.name}")
        continue

      destination = create_path / destination_name
      destination.mkdir(exist_ok=True)
      current_file.rename(destination / current_file.name)
      print(f"Moved: {current_file.name}")
    else:
      # For now, this is just an update message if the file is not within my dictionary range.
      # This allows users to specify the file location, folder name and the file to be moved into that folder.
      print("Enter you preferred file location")