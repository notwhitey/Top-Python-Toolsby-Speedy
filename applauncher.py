import customtkinter as ctk
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class CommandHub(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Command Hub")
        self.geometry("250x420")
        self.attributes("-topmost", True)
        self.configure(fg_color="#050505")
        
        self.main_frame = ctk.CTkFrame(self, fg_color="#0A0A0A", border_width=1, border_color="#00FF00", corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.title_label = ctk.CTkLabel(self.main_frame, text="QUICK LAUNCH", font=("Consolas", 14, "bold"), text_color="#00FF00")
        self.title_label.pack(pady=(15, 10))
        
        self.apps = {
            "📟 CMD": "cmd.exe",
            "🌐 CHROME": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "💻 RAINMETER (ON)": r"C:\Users\ASUS\OneDrive\Desktop\widgetstart.bat",
            "💻 RAINMETER (OFF)": r"C:\Users\ASUS\OneDrive\Desktop\widgetstop.bat",
            "📂 MAINZZ ROOT": r"C:\Mainzz",
            "📂 PYTHON TOOLS": r"C:\Mainzz\Python tools"
        }
        
        for app_name, path in self.apps.items():
            btn = ctk.CTkButton(self.main_frame, text=app_name, 
                                font=("Consolas", 11, "bold"), text_color="white",
                                fg_color="#111", hover_color="#00FF00",
                                border_width=1, border_color="#222", corner_radius=8,
                                width=200, height=35,
                                command=lambda p=path: self.launch(p))
            btn.pack(pady=6)
            
            # Custom Hover text color change to black when background becomes green
            btn.bind("<Enter>", lambda e, b=btn: b.configure(text_color="black"))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(text_color="white"))

        self.footer = ctk.CTkLabel(self.main_frame, text="[ R-CLICK TO EXIT ]", font=("Consolas", 8), text_color="#444")
        self.footer.pack(side="bottom", pady=10)
        
        self.bind("<Button-3>", lambda e: self.destroy())

    def launch(self, path):
        import tkinter.messagebox as mb
        if path.lower() != "cmd.exe" and not os.path.exists(path):
            mb.showerror("Launch Error", f"Cannot find path:\n{path}\n\nPlease check if the file or folder exists.")
            return
            
        try:
            os.startfile(path) 
        except Exception as e:
            mb.showerror("Execution Error", f"Error launching {path}:\n{e}")

if __name__ == "__main__":
    app = CommandHub()
    app.mainloop()