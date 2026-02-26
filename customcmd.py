import customtkinter as ctk
from tkinter import messagebox
import psutil, os, subprocess, datetime
try:
    import GPUtil
except ImportError:
    GPUtil = None

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class NexusMatrix(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("NEXUS TACTICAL MATRIX v4.0")
        self.geometry("1000x700")
        self.configure(fg_color="#050505")

        # --- 1. SIDEBAR: HARDWARE VITALS ---
        self.sidebar = ctk.CTkFrame(self, width=250, fg_color="#0A0A0A", border_width=1, border_color="#333", corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        
        self.logo_label = ctk.CTkLabel(self.sidebar, text="SYSTEM VITALS", font=("Consolas", 16, "bold"), text_color="#00FF00")
        self.logo_label.pack(pady=20)
        
        self.cpu_label = ctk.CTkLabel(self.sidebar, text="CPU: --", font=("Consolas", 12), text_color="white")
        self.cpu_label.pack(pady=(10, 5))
        
        self.cpu_bar = ctk.CTkProgressBar(self.sidebar, width=200, height=8, fg_color="#222", progress_color="#00FF00")
        self.cpu_bar.set(0)
        self.cpu_bar.pack(pady=(0, 20))

        self.gpu_label = ctk.CTkLabel(self.sidebar, text="GPU: --", font=("Consolas", 12), text_color="white")
        self.gpu_label.pack(pady=5)
        
        self.gpu_bar = ctk.CTkProgressBar(self.sidebar, width=200, height=8, fg_color="#222", progress_color="#FF4444")
        self.gpu_bar.set(0)
        self.gpu_bar.pack(pady=(0, 20))
        
        # --- 2. MAIN AREA: COMMAND MATRIX ---
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(side="right", expand=True, fill="both", padx=10, pady=10)

        # Tabs
        self.tabs = ctk.CTkTabview(self.main_frame, fg_color="#0A0A0A", border_width=1, border_color="#333", 
                                   segmented_button_selected_color="#00FF00", 
                                   segmented_button_selected_hover_color="#00CC00",
                                   segmented_button_fg_color="#111",
                                   text_color="black")
        self.tabs.pack(expand=True, fill="both")

        self.tab_sys = self.tabs.add("SYSTEM")
        self.tab_net = self.tabs.add("NETWORK")
        self.tab_mainzz = self.tabs.add("MAINZZ VAULT")
        self.tab_dev = self.tabs.add("DEV / CMD")
        self.tab_opt = self.tabs.add("OPTIMIZE")

        self.setup_commands()

        # --- 3. BOTTOM: TACTICAL LOG ---
        self.log = ctk.CTkTextbox(self.main_frame, height=120, font=("Consolas", 11), 
                                  fg_color="#050505", text_color="#00FF00", border_width=1, border_color="#333", corner_radius=5)
        self.log.pack(fill="x", side="bottom", pady=(10, 0))
        self.write_log(">>> MATRIX ONLINE. AWAITING COMMANDS...")

        # Start background update process
        self.update_vitals()

    def add_btn(self, tab, text, cmd, row, col):
        btn = ctk.CTkButton(tab, text=text, width=160, height=45, 
                            font=("Consolas", 11, "bold"), text_color="#00FF00",
                            fg_color="#111", hover_color="#222", border_width=1, border_color="#333", corner_radius=8,
                            command=lambda: self.exec_cmd(text, cmd))
        # Add hover effects
        btn.bind("<Enter>", lambda e, b=btn: b.configure(text_color="white", border_color="#00FF00"))
        btn.bind("<Leave>", lambda e, b=btn: b.configure(text_color="#00FF00", border_color="#333"))
        btn.grid(row=row, column=col, padx=10, pady=10)

    def write_log(self, msg):
        time_now = datetime.datetime.now().strftime("%H:%M:%S")
        self.log.insert("end", f"[{time_now}] {msg}\n")
        self.log.see("end")

    def exec_cmd(self, name, cmd):
        self.write_log(f"EXECUTING: {name}")
        try:
            if callable(cmd):
                cmd()
            else:
                subprocess.Popen(cmd, shell=True)
        except Exception as e:
            self.write_log(f"ERROR: {e}")

    def update_vitals(self):
        try:
            cpu = psutil.cpu_percent()
            self.cpu_label.configure(text=f"CPU LOAD: {cpu}%")
            self.cpu_bar.set(cpu / 100)
        except Exception:
            self.cpu_label.configure(text="CPU LOAD: ERR")
            
        try:
            if GPUtil:
                gpus = GPUtil.getGPUs()
                if gpus: 
                    temp = gpus[0].temperature
                    self.gpu_label.configure(text=f"RTX: {temp}°C")
                    self.gpu_bar.set(min(temp / 100, 1.0))
        except Exception:
            pass
            
        self.after(1000, self.update_vitals)

    def setup_commands(self):
        # --- TAB 1: SYSTEM ---
        sys_cmds = [
            ("GOD MODE", "explorer.exe shell:::{ED7BA470-8E54-465E-825C-99712043E01C}"),
            ("TASK MGR", "taskmgr"), ("CONTROL PANEL", "control"), ("REGISTRY", "regedit"),
            ("SYS INFO", "msinfo32"), ("DEVICE MGR", "devmgmt.msc"), ("DISK MGR", "diskmgmt.msc"),
            ("SERVICES", "services.msc"), ("DIRECTX DIAG", "dxdiag"), ("RESTART EXPLR", "taskkill /f /im explorer.exe && start explorer.exe")
        ]
        for i, (txt, cmd) in enumerate(sys_cmds): self.add_btn(self.tab_sys, txt, cmd, i//3, i%3)

        # --- TAB 2: NETWORK ---
        net_cmds = [
            ("FLUSH DNS", "ipconfig /flushdns"), ("PING GOOGLE", "ping 8.8.8.8 -t"), ("SHOW IP", "ipconfig"),
            ("NET STATS", "netstat -an"), ("WIFI HISTORY", "netsh wlan show profiles"), ("PING ROUTER", "ping 192.168.1.1"),
            ("RENEW IP", "ipconfig /renew"), ("MAC ADDRESS", "getmac"), ("FIREWALL", "wf.msc"), ("NETWORK RESET", "netcfg -d")
        ]
        for i, (txt, cmd) in enumerate(net_cmds): self.add_btn(self.tab_net, txt, cmd, i//3, i%3)

        # --- TAB 3: MAINZZ VAULT ---
        vault_path = r"C:\Mainzz"
        mainzz_cmds = [
            ("OPEN VAULT", f"explorer {vault_path}"), ("PYTHON TOOLS", f"explorer {vault_path}\\Python tools"),
            ("KILL PYTHON", "taskkill /f /im python.exe /t"), ("GHOST NOTE", "python ghostnote.py"), 
            ("ULTRA CLEAN", "python clean.py"), ("DISK SCOUT", "python scanfiles.py"),
            ("PIP LIST", "pip list")
        ]
        for i, (txt, cmd) in enumerate(mainzz_cmds): self.add_btn(self.tab_mainzz, txt, cmd, i//3, i%3)

        # --- TAB 4: OPTIMIZE ---
        opt_cmds = [
            ("TEMP NUKE", "del /q/f/s %TEMP%\\*"), ("EMPTY BIN", "powershell.exe -command Clear-RecycleBin -Confirm:$false"),
            ("DISK CLEANUP", "cleanmgr"), ("SFC SCAN", "sfc /scannow"), ("HIGH POWER", "powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"),
            ("DEFRAG C:", "defrag C: /O"), ("CLIPBOARD CLR", "echo off | clip"), ("GAME MODE", "start ms-settings:gaming-gamemode"),
            ("KILL STEAM", "taskkill /f /im steam.exe"), ("KILL DISCORD", "taskkill /f /im discord.exe")
        ]
        for i, (txt, cmd) in enumerate(opt_cmds): self.add_btn(self.tab_opt, txt, cmd, i//3, i%3)

        # --- TAB 5: UTILS/CMD ---
        util_cmds = [
            ("CALCULATOR", "calc"), ("NOTEPAD", "notepad"), ("SNIPPING TOOL", "snippingtool"),
            ("CMD (ADMIN)", "powershell start-process cmd -verb runas"), ("POWERSHELL", "powershell"),
            ("BROWSER", "start https://google.com"), ("VOL CTRL", "sndvol"), ("DATE/TIME", "timedate.cpl"),
            ("OSK", "osk"), ("MAGNIFIER", "magnify")
        ]
        for i, (txt, cmd) in enumerate(util_cmds): self.add_btn(self.tab_dev, txt, cmd, i//3, i%3)

if __name__ == "__main__":
    app = NexusMatrix()
    app.mainloop()