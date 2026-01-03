import tkinter as tk
from src.ui import PhotoBoothUI


def main():
    root = tk.Tk()
    PhotoBoothUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
