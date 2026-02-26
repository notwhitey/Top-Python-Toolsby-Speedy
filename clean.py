import os
import shutil
import psutil
import customtkinter as ctk
from tkinter import messagebox
import threading

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

# --- 1. SYSTEM VITAL LIST (O(1) Set Lookup) ---
PROTECTED = {
    "explorer.exe", "python.exe", "pythonw.exe", "taskmgr.exe", 
    "dwm.exe", "svchost.exe", "lsass.exe", "wininit.exe", 
    "services.exe", "csrss.exe", "winlogon.exe", "nvdisplay.container.exe",
    "searchhost.exe", "startmenuexperiencehost.exe", "shellexperiencehost.exe"
}

class UltraCleaner(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("ULTRA CLEANER")
        self.geometry("300x180")
        self.attributes("-topmost", True)
        self.configure(fg_color="#050505")
        
        # Center window logic
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        self.geometry(f"+{int(screen_w/2 - 150)}+{int(screen_h/2 - 90)}")
        
        self.main_frame = ctk.CTkFrame(self, fg_color="#0A0A0A", border_width=2, border_color="#FF0000", corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.title_label = ctk.CTkLabel(self.main_frame, text="SYSTEM PURGE", font=("Consolas", 18, "bold"), text_color="#FF0000")
        self.title_label.pack(pady=(20, 15))
        
        self.btn = ctk.CTkButton(self.main_frame, text="EXECUTE CLEAN", 
                                 font=("Consolas", 14, "bold"), text_color="#00FF00",
                                 fg_color="#111", hover_color="#FF0000",
                                 border_width=1, border_color="#333", corner_radius=8,
                                 width=200, height=45, command=self.start_nuke_thread)
        self.btn.pack(pady=5)
        
        self.bind("<Button-3>", lambda e: self.destroy())

        # Bind hover effects to change text color when background turns red
        self.btn.bind("<Enter>", lambda e: self.btn.configure(text_color="white"))
        self.btn.bind("<Leave>", lambda e: self.btn.configure(text_color="#00FF00"))

    def start_nuke_thread(self):
        # Run the heavy lifting in a separate thread so UI doesn't freeze
        self.btn.configure(text="PURGING...", state="disabled", fg_color="#333", text_color="yellow")
        threading.Thread(target=self.nuke_everything, daemon=True).start()

    def nuke_everything(self):
        log = []
        
        # --- PART A: THE KILLSWITCH ---
        current_pid = os.getpid()
        killed_count = 0
        try:
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    p_name = proc.info['name'].lower()
                    p_pid = proc.info['pid']
                    
                    if any(vital in p_name for vital in PROTECTED) or p_pid == current_pid:
                        continue
                    
                    proc.terminate() 
                    killed_count += 1
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess, TypeError):
                    continue
        except Exception:
            pass
                
        log.append(f"🚀 Killed {killed_count} background processes.")

        # --- PART B: THE TEMP-NUKE ---
        temp_folders = [os.environ.get('TEMP'), r'C:\Windows\Temp', r'C:\Windows\Prefetch']
        files_deleted = 0
        
        for folder in temp_folders:
            if not folder or not os.path.exists(folder): continue
            try:
                items = os.listdir(folder)
            except:
                continue
                
            for filename in items:
                file_path = os.path.join(folder, filename)
                try:
                    if os.path.isfile(file_path) or os.path.islink(file_path):
                        os.unlink(file_path)
                        files_deleted += 1
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path)
                        files_deleted += 1
                except:
                    continue

        log.append(f"🧹 Nuked {files_deleted} temporary files.")

        # Reset button and show result on main thread
        self.after(0, self.finish_nuke, log)

    def finish_nuke(self, log):
        self.btn.configure(text="EXECUTE CLEAN", state="normal", fg_color="#111", text_color="#00FF00")
        messagebox.showinfo("Mainzz Ultra Clean", "\n".join(log))

if __name__ == "__main__":
    app = UltraCleaner()
    app.mainloop()