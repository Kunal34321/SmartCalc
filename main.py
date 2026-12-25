
import tkinter as tk

from modules.ui import SmartCalcUI


def main():

    root = tk.Tk()

    app = SmartCalcUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()
