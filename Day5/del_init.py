class FileNote:
    def __init__(self, filename):
        self.filename = filename
        print(f"Initialized {self.filename}")

    def __del__(self):
        print(f"Finalizing {self.filename}")

note = FileNote("todo.txt")
del note
