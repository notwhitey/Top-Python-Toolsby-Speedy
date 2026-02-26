import customtkinter as ctk
from tkinter import messagebox, filedialog

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class CipherVault(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Cipher Vault v2.0")
        self.geometry("500x550")
        self.configure(fg_color="#0a0a0a")
        
        self.main_frame = ctk.CTkFrame(self, fg_color="#111", border_width=1, border_color="#333", corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # 1. Title & Key Input
        self.top_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.top_frame.pack(pady=(15, 10), fill="x", padx=20)
        
        self.title_label = ctk.CTkLabel(self.top_frame, text="CIPHER VAULT", font=("Consolas", 16, "bold"), text_color="#00FF00")
        self.title_label.pack(side="left")
        
        self.key_entry = ctk.CTkEntry(self.top_frame, width=60, font=("Consolas", 14), 
                                      fg_color="#222", border_color="#00FF00", text_color="#00FF00", justify="center")
        self.key_entry.pack(side="right")
        self.key_entry.insert(0, "3")
        
        self.key_label = ctk.CTkLabel(self.top_frame, text="SHIFT KEY: ", font=("Consolas", 12), text_color="#888")
        self.key_label.pack(side="right")
        
        # 2. Input Box
        self.in_label = ctk.CTkLabel(self.main_frame, text="INPUT MESSAGE:", font=("Consolas", 10), text_color="#888")
        self.in_label.pack(anchor="w", padx=20)
        
        self.input_box = ctk.CTkTextbox(self.main_frame, height=100, font=("Consolas", 12),
                                        fg_color="#1a1a1a", text_color="white", border_width=1, border_color="#333", corner_radius=8)
        self.input_box.pack(padx=20, pady=5, fill="x")
        
        # 3. Action Buttons
        self.btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.btn_frame.pack(pady=15)
        
        self.enc_btn = ctk.CTkButton(self.btn_frame, text="ENCRYPT", 
                                     font=("Consolas", 12, "bold"), text_color="black",
                                     fg_color="#00FF00", hover_color="#00CC00",
                                     width=140, height=35, command=lambda: self.run_process("encrypt"))
        self.enc_btn.pack(side="left", padx=10)
        
        self.dec_btn = ctk.CTkButton(self.btn_frame, text="DECRYPT", 
                                     font=("Consolas", 12, "bold"), text_color="white",
                                     fg_color="#FF4444", hover_color="#CC0000",
                                     width=140, height=35, command=lambda: self.run_process("decrypt"))
        self.dec_btn.pack(side="left", padx=10)
        
        # 4. Output Box
        self.out_label = ctk.CTkLabel(self.main_frame, text="OUTPUT RESULT:", font=("Consolas", 10), text_color="#888")
        self.out_label.pack(anchor="w", padx=20)
        
        self.output_box = ctk.CTkTextbox(self.main_frame, height=100, font=("Consolas", 12),
                                         fg_color="#1a1a1a", text_color="#00FF00", border_width=1, border_color="#333", corner_radius=8)
        self.output_box.pack(padx=20, pady=5, fill="x")
        
        # 5. Save Button
        self.save_btn = ctk.CTkButton(self.main_frame, text="💾 EXPORT SECURE FILE", 
                                      font=("Consolas", 12, "bold"), text_color="white",
                                      fg_color="#111", hover_color="#222", border_width=1, border_color="#00FF00",
                                      height=40, command=self.save_to_file)
        self.save_btn.pack(pady=15, padx=20, fill="x")

    def caesar_logic(self, text, key, mode):
        import string
        shift = key if mode == "encrypt" else -key
        shift %= 26
        
        # Create two shifted alphabets (lowercase and uppercase)
        lower_shifted = string.ascii_lowercase[shift:] + string.ascii_lowercase[:shift]
        upper_shifted = string.ascii_uppercase[shift:] + string.ascii_uppercase[:shift]
        
        # Build translation table
        trans_table = str.maketrans(
            string.ascii_lowercase + string.ascii_uppercase,
            lower_shifted + upper_shifted
        )
        
        # C-level application across the entire string instantly
        return text.translate(trans_table)

    def run_process(self, mode):
        try:
            # Important: Get for CTkTextbox uses "0.0" instead of "1.0"
            raw_text = self.input_box.get("0.0", "end").strip()
            if not raw_text:
                messagebox.showwarning("Warning", "Input box is empty!")
                return
            key = int(self.key_entry.get())
            output = self.caesar_logic(raw_text, key, mode)
            self.output_box.delete("0.0", "end")
            self.output_box.insert("end", output)
        except ValueError:
            messagebox.showerror("Error", "Key must be a whole number!")

    def save_to_file(self):
        content = self.output_box.get("0.0", "end").strip()
        if not content:
            messagebox.showwarning("Warning", "Nothing to save! Encrypt/Decrypt something first.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save your Encrypted Message"
        )
        
        if file_path:
            with open(file_path, "w") as f:
                f.write(content)
            messagebox.showinfo("Success", f"File saved to:\n{file_path}")

if __name__ == "__main__":
    app = CipherVault()
    app.mainloop()