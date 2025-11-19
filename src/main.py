from tkinter import *
from src.profile_screen import ProfileScreen
from src.log_screen import LogScreen
from src.bmi_screen import BMIScreen
from src.progress_screen import ProgressScreen

SPRINGBOK_GREEN = "#006341"
SPRINGBOK_GOLD = "#FFB81C"

def main_menu():
    root = Tk()
    root.title("🏋️‍♂️ Fitness Tracker App")
    root.geometry("420x460")
    root.configure(bg=SPRINGBOK_GREEN)

    # Make sure it comes to front on mac
    root.lift()
    root.attributes('-topmost', True)
    root.after_idle(root.attributes, '-topmost', False)

    # Apply colors globally (helps on macOS)
    root.option_add("*Background", SPRINGBOK_GREEN)
    root.option_add("*Foreground", SPRINGBOK_GOLD)
    root.option_add("*Font", "Arial 12")

    # Wrap everything in a Frame that has the bg set
    container = Frame(root, bg=SPRINGBOK_GREEN, highlightthickness=0, bd=0)
    container.pack(fill=BOTH, expand=True)

    Label(
        container,
        text="Fitness Tracker",
        font=("Arial", 22, "bold"),
        bg=SPRINGBOK_GREEN,
        fg=SPRINGBOK_GOLD
    ).pack(pady=20)

    btn_kwargs = dict(bg=SPRINGBOK_GOLD, fg=SPRINGBOK_GREEN,
                      activebackground=SPRINGBOK_GOLD, activeforeground=SPRINGBOK_GREEN,
                      font=("Arial", 14, "bold"), width=22)

    Button(container, text="Open Profile", command=lambda: ProfileScreen(root), **btn_kwargs).pack(pady=10)
    Button(container, text="Log Workout", command=lambda: LogScreen(root), **btn_kwargs).pack(pady=10)
    Button(container, text="BMI Calculator", command=lambda: BMIScreen(root), **btn_kwargs).pack(pady=10)
    Button(container, text="View Progress", command=lambda: ProgressScreen(root), **btn_kwargs).pack(pady=10)
    Button(container, text="Exit", command=root.destroy, **btn_kwargs).pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    main_menu()