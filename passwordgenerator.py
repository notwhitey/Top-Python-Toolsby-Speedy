import customtkinter as ctk
import secrets
import string
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class PasswordGenerator(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Titan Pass Gen")
        self.geometry("450x450")
        self.configure(fg_color="#0a0a0a")
        
        self.main_frame = ctk.CTkFrame(self, fg_color="#111", border_width=1, border_color="#333", corner_radius=10)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.title_label = ctk.CTkLabel(self.main_frame, text="SECURITY LABS", font=("Consolas", 18, "bold"), text_color="#00FF00")
        self.title_label.pack(pady=(20, 20))
        
        # Length Slider Header
        self.length_label = ctk.CTkLabel(self.main_frame, text="LENGTH: 30", font=("Consolas", 12), text_color="white")
        self.length_label.pack(pady=(5, 0))
        
        # Length Slider
        self.length_slider = ctk.CTkSlider(self.main_frame, from_=4, to=50, number_of_steps=46, command=self.update_length_label)
        self.length_slider.set(30)
        self.length_slider.pack(pady=(5, 20), fill="x", padx=40)
        
        # Password Display (Entry)
        self.pass_entry = ctk.CTkEntry(self.main_frame, font=("Consolas", 14), height=45, 
                                       fg_color="#050505", border_color="#00FF00", text_color="white", justify="center")
        self.pass_entry.pack(pady=10, padx=20, fill="x")
        
        # Strength Meter UI
        self.strength_label = ctk.CTkLabel(self.main_frame, text="STRENGTH: ---", font=("Consolas", 11, "bold"), text_color="#888")
        self.strength_label.pack(pady=(15, 5))
        
        self.strength_bar = ctk.CTkProgressBar(self.main_frame, height=12, corner_radius=5, fg_color="#222")
        self.strength_bar.set(0)
        self.strength_bar.pack(pady=(0, 20), padx=40, fill="x")
        
        # Buttons Frame
        self.btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.btn_frame.pack(pady=(10, 20))
        
        self.gen_btn = ctk.CTkButton(self.btn_frame, text="GENERATE", 
                                     font=("Consolas", 12, "bold"), text_color="black",
                                     fg_color="#00FF00", hover_color="#00CC00",
                                     width=120, height=40, command=self.generate_password)
        self.gen_btn.pack(side="left", padx=10)
        
        self.copy_btn = ctk.CTkButton(self.btn_frame, text="COPY", 
                                      font=("Consolas", 12, "bold"), text_color="white",
                                      fg_color="#333", hover_color="#444", border_width=1, border_color="#555",
                                      width=120, height=40, command=self.copy_to_clipboard)
        self.copy_btn.pack(side="left", padx=10)
        
    def update_length_label(self, value):
        self.length_label.configure(text=f"LENGTH: {int(value)}")

    def check_strength(self, password):
        length = len(password)
        if length < 8: return "Weak", "#FF4444", 0.2
        if length < 16: return "Good", "#FFFF00", 0.5
        if length < 24: return "Strong", "#00AAFF", 0.8
        return "GOD TIER", "#00FF00", 1.0

    def generate_password(self):
        length = int(self.length_slider.get())
        
        # Enforce at least one of each character type for true strength
        password_chars = [
            secrets.choice(string.ascii_lowercase),
            secrets.choice(string.ascii_uppercase),
            secrets.choice(string.digits),
            secrets.choice(string.punctuation)
        ]
        
        # Fill the rest randomly
        all_chars = string.ascii_letters + string.digits + string.punctuation
        password_chars.extend(secrets.choice(all_chars) for _ in range(length - 4))
        
        # Shuffle the guaranteed characters within the random ones
        # Using a cryptographic shuffle approach given secrets module
        import random
        sys_random = random.SystemRandom()
        sys_random.shuffle(password_chars)
        
        password = "".join(password_chars)
        
        self.pass_entry.delete(0, "end")
        self.pass_entry.insert(0, password)
        
        # Update Strength Meter
        label, color, scale = self.check_strength(password)
        self.strength_label.configure(text=f"STRENGTH: {label}", text_color=color)
        
        self.strength_bar.set(scale)
        self.strength_bar.configure(progress_color=color)

    def copy_to_clipboard(self):
        password = self.pass_entry.get()
        if password:
            self.clipboard_clear()
            self.clipboard_append(password)
            messagebox.showinfo("Titan", "Copied to clipboard!")

if __name__ == "__main__":
    app = PasswordGenerator()
    app.mainloop()