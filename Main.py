import os
import shutil

class FileOrganizer:
    FILE_TYPES = {
        'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
        'documents': ['.pdf', '.doc', '.docx', '.txt'],
        'videos': ['.mp4', '.mov', '.avi', '.mkv'],
        'audio': ['.mp3', '.wav', '.flac'],
        'archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        'others': []  # Any file extension not matched above
    }

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def organize_files(self):
        for filename in os.listdir(self.directory_path):
            file_path = os.path.join(self.directory_path, filename)
            if os.path.isdir(file_path):
                continue  # Skip folders
            ext = os.path.splitext(filename)[1].lower()
            category = self.get_category(ext)
            self.move_file(filename, category)

    def get_category(self, extension):
        for category, ext_list in self.FILE_TYPES.items():
            if extension in ext_list:
                return category
        return 'others'

    def move_file(self, filename, category):
        category_path = os.path.join(self.directory_path, category)
        os.makedirs(category_path, exist_ok=True)
        src = os.path.join(self.directory_path, filename)
        dst = os.path.join(category_path, filename)
        shutil.move(src, dst)
        print(f"Moved '{filename}' to '{category}/'")

if __name__ == '__main__':
    directory_path = input("Enter the directory path to organize: ")
    if not os.path.isdir(directory_path):
        print(f"Path '{directory_path}' does not exist or is not a directory.")
    else:
        organizer = FileOrganizer(directory_path)
        organizer.organize_files()
