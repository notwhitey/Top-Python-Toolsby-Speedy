import customtkinter as ctk
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class NexusAIInterface(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("NEXUS AI INTERFACE v2.0")
        self.geometry("400x350")
        self.attributes("-topmost", True)
        self.configure(fg_color="#050505")
        
        # Main Frame with glow effect border
        self.main_frame = ctk.CTkFrame(self, fg_color="#0A0A0A", border_width=1, border_color="#333", corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title with Glow Effect Concept
        self.title_label = ctk.CTkLabel(self.main_frame, text="NEURAL INTERFACE v2.0", font=("Consolas", 16, "bold"), text_color="#00FF00")
        self.title_label.pack(pady=(20, 5))
        
        self.subtitle_label = ctk.CTkLabel(self.main_frame, text="DIRECT TERMINAL ACCESS", font=("Consolas", 10), text_color="#444")
        self.subtitle_label.pack(pady=(0, 20))
        
        # Buttons
        self.create_tactical_btn("⚡ LAUNCH DOLPHIN-LLAMA3", "#00FFFF", "#009999", "dolphin-llama3:latest")
        self.create_tactical_btn("🔥 LAUNCH LLAMA3 STANDARD", "#FFA500", "#CC8400", "llama3:latest")
        
        # Footer
        self.footer = ctk.CTkLabel(self.main_frame, text="[ RIGHT-CLICK TO EXIT ]", font=("Consolas", 9), text_color="#333")
        self.footer.pack(side="bottom", pady=15)
        
        self.bind("<Button-3>", lambda e: self.destroy())

    def create_tactical_btn(self, text, color, hover_color, model):
        btn = ctk.CTkButton(self.main_frame, text=text, 
                            font=("Consolas", 12, "bold"), text_color=color,
                            fg_color="#111", hover_color=hover_color,
                            border_width=1, border_color="#333", corner_radius=8,
                            width=300, height=45,
                            command=lambda: self.launch_in_powershell(model))
        btn.pack(pady=10)
        
    def launch_in_powershell(self, model):
        import subprocess
        # Using subprocess.Popen to open a separate interactive window without blocking
        subprocess.Popen(['powershell', '-NoExit', '-Command', f'ollama run {model}'], creationflags=subprocess.CREATE_NEW_CONSOLE)

if __name__ == "__main__":
    app = NexusAIInterface()
    app.mainloop()