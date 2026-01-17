# ~/Documents/ViktorAntivirus/ui/app_window.py
import tkinter as tk

class AntivirusUI:
    def __init__(self, toggle_callback):
        self.root = tk.Tk()
        self.root.title("Viktor Personal Antivirus")
        self.root.geometry("400x300")
        
        self.status_label = tk.Label(self.root, text="СТАТУС: ВИМКНЕНО", fg="red", font=("Arial", 14))
        self.status_label.pack(pady=20)
        
        self.log_box = tk.Text(self.root, height=10, width=40)
        self.log_box.pack(pady=10)
        
        self.toggle_btn = tk.Button(self.root, text="Увімкнути (F9)", command=toggle_callback)
        self.toggle_btn.pack(pady=10)

    def update_status(self, active):
        if active:
            self.status_label.config(text="СТАТУС: АКТИВНИЙ", fg="green")
        else:
            self.status_label.config(text="СТАТУС: ВИМКНЕНО", fg="red")

    def add_log(self, message):
        self.log_box.insert(tk.END, message + "\n")
        self.log_box.see(tk.END)

    def run(self):
        self.root.mainloop()