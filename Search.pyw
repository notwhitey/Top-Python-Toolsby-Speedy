import customtkinter as ctk
import webbrowser
import urllib.parse

# Configure CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class SpeedySearch(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Borderless window logic
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        
        # Sizing and centering
        w, h = 600, 200
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")
        
        # Dark Cyberpunk Background Frame
        self.main_frame = ctk.CTkFrame(self, fg_color="#0A0A0A", border_width=2, border_color="#00FF00", corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Title
        self.title_label = ctk.CTkLabel(self.main_frame, text="S P E E D Y   S E A R C H", font=("Consolas", 14, "bold"), text_color="#00FF00")
        self.title_label.pack(pady=(15, 10))
        
        # Search Entry
        self.entry = ctk.CTkEntry(self.main_frame, font=("Segoe UI", 18), width=500, height=45, 
                                fg_color="#1A1A1A", border_color="#333", text_color="white", corner_radius=8,
                                placeholder_text="Enter search query...")
        self.entry.pack(pady=10)
        self.entry.focus_set()
        
        self.entry.bind('<Return>', lambda e: self.execute_search("google"))
        self.bind('<Escape>', lambda e: self.destroy())
        
        # Buttons Frame
        self.btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.btn_frame.pack(pady=(10, 15))
        
        self.buttons = []
        
        def make_btn(text, engine, color, hover_color):
            btn = ctk.CTkButton(self.btn_frame, text=text, width=140, height=35, 
                                font=("Consolas", 12, "bold"), text_color="white",
                                fg_color="#111", hover_color=hover_color, border_width=1, border_color="#333",
                                corner_radius=8, command=lambda: self.execute_search(engine))
            btn.pack(side="left", padx=10)
            self.buttons.append(btn)
        
        # Neon brand colors for hover effects
        make_btn("🌐 GOOGLE", "google", "#4285F4", "#2B60C4")
        make_btn("📺 YOUTUBE", "youtube", "#FF0000", "#B30000")
        make_btn("🛒 AMAZON", "amazon", "#FF9900", "#CC7A00")
        
    def execute_search(self, engine):
        query = self.entry.get().strip()
        if not query:
            return
            
        safe_query = urllib.parse.quote_plus(query)
            
        if engine == "google":
            url = f"https://www.google.com/search?q={safe_query}"
        elif engine == "youtube":
            url = f"https://www.youtube.com/results?search_query={safe_query}"
        elif engine == "amazon":
            url = f"https://www.amazon.in/s?k={safe_query}"
            
        webbrowser.open(url)
        self.after(150, self.destroy)

if __name__ == "__main__":
    app = SpeedySearch()
    app.mainloop()