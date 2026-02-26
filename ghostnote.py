import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import os
import re
import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class GhostNoteUltimate(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("GHOST NOTE ULTIMATE - V3.0")
        self.geometry("1100x750")
        self.configure(fg_color="#050505")

        # --- 1. Global State ---
        self.tabs = {} # Stores data for each tab
        self.font_family = "Consolas"
        self.font_size = 12

        # --- 2. CustomTkinter Tabview Setup ---
        # Note: CTkTabview manages its own frames
        self.notebook = ctk.CTkTabview(self, fg_color="#0A0A0A", segmented_button_selected_color="#00FF00", 
                                       segmented_button_selected_hover_color="#00CC00",
                                       segmented_button_fg_color="#111", text_color="black")
        self.notebook.pack(expand=True, fill="both", padx=5, pady=5)

        # --- 3. Status Bar ---
        self.status_bar = ctk.CTkLabel(self, text="Ready | Mainzz System", 
                                       fg_color="#00FF00", text_color="black", 
                                       font=("Consolas", 10, "bold"), height=25, corner_radius=5)
        self.status_bar.pack(side="bottom", fill="x", padx=5, pady=(0, 5))

        self.setup_menu()
        self.new_tab() # Start with one tab

    def new_tab(self, content="", file_path=None):
        tab_name = os.path.basename(file_path) if file_path else f"Untitled {len(self.tabs) + 1}"
        
        # Add a new tab to CustomTkinter tabview
        tab_frame = self.notebook.add(tab_name)
        
        # In custom tkinter, we stick to standard tk.Text for complex syntax highlighting
        # because CTkTextbox doesn't easily support the rich text tags we need for an IDE
        v_scroll = ctk.CTkScrollbar(tab_frame)
        v_scroll.pack(side="right", fill="y")

        # Line Numbering 
        ln_bar = tk.Text(tab_frame, width=4, padx=5, takefocus=0, border=0,
                        bg="#050505", fg="#555", state='disabled', 
                        font=(self.font_family, self.font_size),
                        spacing1=2, spacing3=2) 
        ln_bar.pack(side="left", fill="y")

        # Main Text Editor
        text_area = tk.Text(tab_frame, undo=True, bg="#0A0A0A", fg="#d4d4d4",
                           insertbackground="#00FF00", border=0, 
                           font=(self.font_family, self.font_size),
                           padx=10, pady=0, 
                           spacing1=2, spacing3=2, 
                           yscrollcommand=v_scroll.set)
        text_area.pack(side="right", expand=True, fill="both")
        
        v_scroll.configure(command=self.sync_scroll(ln_bar, text_area))

        self.notebook.set(tab_name)
        
        # Store metadata using the original tab name as key
        # Adding a highlight_timer to store the debounce job
        self.tabs[tab_name] = {"path": file_path, "text": text_area, "ln": ln_bar, "timer": None}
        
        text_area.insert("1.0", content)
        # Bindings for syntax highlighting and line numbers
        text_area.bind('<KeyRelease>', lambda e, name=tab_name: self.on_change(name))
        text_area.bind('<MouseWheel>', lambda e, name=tab_name: self.on_scroll(name))
        self.on_change(tab_name)

    def sync_scroll(self, ln, txt):
        def _on_scroll(*args):
            ln.yview(*args)
            txt.yview(*args)
        return _on_scroll

    def on_scroll(self, name):
        # Additional scroll sync for mouse wheel
        self.after(10, lambda: self.tabs[name]["ln"].yview_moveto(self.tabs[name]["text"].yview()[0]))

    def on_change(self, name):
        txt = self.tabs[name]["text"]
        ln = self.tabs[name]["ln"]
        
        # 1. Update line numbers immediately (cheap)
        ln.config(state='normal')
        ln.delete('1.0', 'end')
        lines = txt.get('1.0', 'end-1c').count('\n') + 1
        ln.insert('1.0', "\n".join(str(i) for i in range(1, lines + 1)))
        ln.config(state='disabled')
        ln.yview_moveto(txt.yview()[0]) 

        # 2. Debounce the expensive syntax highlighting
        if self.tabs[name]["timer"] is not None:
            self.after_cancel(self.tabs[name]["timer"])
        self.tabs[name]["timer"] = self.after(300, lambda: self.apply_syntax(txt))
        
        cursor_pos = txt.index(tk.INSERT).split(".")
        self.status_bar.configure(text=f"Ln {cursor_pos[0]}, Col {cursor_pos[1]} | Characters: {len(txt.get('1.0', 'end-1c'))}")

    def apply_syntax(self, txt):
        txt.tag_remove("keyword", "1.0", "end")
        txt.tag_remove("comment", "1.0", "end")
        txt.tag_remove("string", "1.0", "end")
        
        content = txt.get("1.0", "end-1c")
        
        # Keywords (Neon Green)
        keywords = r'\b(import|from|def|class|if|else|elif|return|print|for|while|try|except|with|as|None|True|False)\b'
        for m in re.finditer(keywords, content):
            txt.tag_add("keyword", f"1.0 + {m.start()} chars", f"1.0 + {m.end()} chars")
        txt.tag_configure("keyword", foreground="#00FF00", font=(self.font_family, self.font_size, "bold"))

        # Strings (Orange)
        for m in re.finditer(r'(["\'])(?:(?=(\\?))\2.)*?\1', content):
            txt.tag_add("string", f"1.0 + {m.start()} chars", f"1.0 + {m.end()} chars")
        txt.tag_configure("string", foreground="#CE9178")

        # Comments (Gray)
        for m in re.finditer(r'#.*', content):
            txt.tag_add("comment", f"1.0 + {m.start()} chars", f"1.0 + {m.end()} chars")
        txt.tag_configure("comment", foreground="#6A9955")

    def setup_menu(self):
        menubar = tk.Menu(self)
        
        # Use dark mode colors for the menu
        menu_bg = "#111"
        menu_fg = "#FFF"
        
        file_menu = tk.Menu(menubar, tearoff=0, bg=menu_bg, fg=menu_fg, activebackground="#00FF00", activeforeground="black")
        file_menu.add_command(label="New Tab", command=self.new_tab)
        file_menu.add_command(label="Open File", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_command(label="Save As...", command=lambda: self.save_file(as_new=True))
        menubar.add_cascade(label="File", menu=file_menu)
        
        edit_menu = tk.Menu(menubar, tearoff=0, bg=menu_bg, fg=menu_fg, activebackground="#00FF00", activeforeground="black")
        edit_menu.add_command(label="Undo", command=lambda: self.get_active()["text"].edit_undo())
        edit_menu.add_command(label="Redo", command=lambda: self.get_active()["text"].edit_redo())
        edit_menu.add_separator()
        edit_menu.add_command(label="Find", command=self.find_text)
        edit_menu.add_command(label="Insert Timestamp", command=self.insert_time)
        menubar.add_cascade(label="Edit", menu=edit_menu)

        tools_menu = tk.Menu(menubar, tearoff=0, bg=menu_bg, fg=menu_fg, activebackground="#00FF00", activeforeground="black")
        tools_menu.add_command(label="Run Script (CMD)", command=self.run_current_script)
        tools_menu.add_command(label="Toggle Always on Top", command=self.toggle_topmost)
        tools_menu.add_command(label="Increase Font", command=lambda: self.change_font(2))
        tools_menu.add_command(label="Decrease Font", command=lambda: self.change_font(-2))
        menubar.add_cascade(label="Tools", menu=tools_menu)

        self.config(menu=menubar)

    def get_active(self):
        current_tab = self.notebook.get()
        return self.tabs[current_tab]

    def insert_time(self):
        curr_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.get_active()["text"].insert(tk.INSERT, curr_time)

    def run_current_script(self):
        active = self.get_active()
        if active["path"]:
            os.system(f"start cmd /k python \"{active['path']}\"")
        else:
            messagebox.showwarning("Vault", "Save the file first to run it!")

    def toggle_topmost(self):
        state = not self.attributes("-topmost")
        self.attributes("-topmost", state)
        self.status_bar.configure(fg_color="#FF0000" if state else "#00FF00", text="TOPMOST ACTIVE" if state else "Ready | Mainzz System")

    def change_font(self, delta):
        self.font_size += delta
        for t in self.tabs.values():
            t["text"].config(font=(self.font_family, self.font_size))
            t["ln"].config(font=(self.font_family, self.font_size))

    def find_text(self):
        q = simpledialog.askstring("Find", "Find what?")
        if q:
            t = self.get_active()["text"]
            t.tag_remove("find", "1.0", "end")
            idx = t.search(q, "1.0", stopindex="end")
            if idx:
                t.tag_add("find", idx, f"{idx}+{len(q)}c")
                t.tag_configure("find", background="yellow", foreground="black")

    def open_file(self):
        p = filedialog.askopenfilename()
        if p:
            with open(p, "r") as f: self.new_tab(f.read(), p)

    def save_file(self, as_new=False):
        active = self.get_active()
        if not active.get("path") or as_new:
            p = filedialog.asksaveasfilename(defaultextension=".py")
            if not p: return
            active["path"] = p
            
        with open(active["path"], "w") as f:
            f.write(active["text"].get("1.0", "end-1c"))
        self.status_bar.configure(text=f"Saved: {active['path']}")

if __name__ == "__main__":
    app = GhostNoteUltimate()
    app.mainloop()