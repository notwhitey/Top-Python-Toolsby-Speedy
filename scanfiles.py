import customtkinter as ctk
from tkinter import filedialog
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class DiskScout(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Disk Scout - Directory Analyzer")
        self.geometry("450x550")
        self.configure(fg_color="#0a0a0a")
        
        self.main_frame = ctk.CTkFrame(self, fg_color="#111", border_width=1, border_color="#333", corner_radius=10)
        self.main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        self.title_label = ctk.CTkLabel(self.main_frame, text="DIRECTORY ANALYZER", font=("Consolas", 16, "bold"), text_color="#00FF00")
        self.title_label.pack(pady=(20, 10))
        
        self.scan_btn = ctk.CTkButton(self.main_frame, text="SELECT FOLDER TO SCAN", 
                                      font=("Consolas", 12, "bold"), text_color="black",
                                      fg_color="#00FF00", hover_color="#00CC00",
                                      border_width=0, corner_radius=5, height=40,
                                      command=self.scan_folder)
        self.scan_btn.pack(pady=(10, 20), padx=30, fill="x")
        
        self.output_text = ctk.CTkTextbox(self.main_frame, font=("Consolas", 11), 
                                          fg_color="#050505", text_color="#00FF00",
                                          border_width=1, border_color="#222", corner_radius=5)
        self.output_text.pack(pady=(0, 20), padx=20, fill="both", expand=True)

    def scan_folder(self):
        folder_path = filedialog.askdirectory()
        if not folder_path:
            return
            
        stats = {}
        total_size = 0
        
        # The "Magic" Loop: It visits every file in the folder
        for root_dir, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root_dir, file)
                try:
                    # Get file extension and size
                    ext = os.path.splitext(file)[1].lower() or "No Ext"
                    size = os.path.getsize(file_path)
                    
                    # Add to our stats dictionary
                    stats[ext] = stats.get(ext, 0) + size
                    total_size += size
                except:
                    continue # Skip files we can't access

        # Display Results
        self.output_text.delete("0.0", "end")
        self.output_text.insert("end", f"FOLDER: {folder_path}\n")
        
        def format_size(size_in_bytes):
            for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
                if size_in_bytes < 1024.0:
                    return f"{size_in_bytes:.2f} {unit}"
                size_in_bytes /= 1024.0
                
        self.output_text.insert("end", f"TOTAL SIZE: {format_size(total_size)}\n")
        self.output_text.insert("end", "-"*45 + "\n")
        
        # Sort by size (largest first)
        sorted_stats = sorted(stats.items(), key=lambda x: x[1], reverse=True)
        
        for ext, size in sorted_stats:
            self.output_text.insert("end", f"{ext.upper():<10} | {format_size(size):>12}\n")

if __name__ == "__main__":
    app = DiskScout()
    app.mainloop()