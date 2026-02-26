import customtkinter as ctk
import tkinter as tk
import random
import ctypes

ctk.set_appearance_mode("dark")

# Windows System Optimization
ES_CONTINUOUS = 0x80000000
ES_DISPLAY_REQUIRED = 0x00000002

class UltimateRestMode(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.attributes("-fullscreen", True, "-topmost", True)
        self.configure(fg_color="black", cursor="none")
        
        # High-speed canvas (standard TK canvas is best for this specific raw drawing task)
        self.canvas = tk.Canvas(self, bg="black", highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)

        self.width = self.winfo_screenwidth()
        self.height = self.winfo_screenheight()

        # --- HIGH DENSITY CONFIG ---
        self.font_size = 14
        self.columns = self.width // self.font_size
        self.drops = [random.randint(-self.height, 0) for _ in range(self.columns)]
        
        # Expanded Character Set for Matrix Feel
        self.chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789$+-*/=%\"'()#&_?!\\|{}<>[]^~"
        
        # --- MEMORY OPTIMIZATION: Object Pooling ---
        # Instead of creating and deleting canvas items 60 times a second (which fragments RAM/CPU),
        # we pre-create them and just move/configure them.
        self.pool = []
        for i in range(self.columns):
            x = i * self.font_size
            head = self.canvas.create_text(x, -100, text="", fill="#CCFFCC", 
                                          font=("Consolas", self.font_size, "bold"))
            body = self.canvas.create_text(x, -100, text="", fill="#00FF00", 
                                          font=("Consolas", self.font_size))
            self.pool.append({"head": head, "body": body})

        # Prevent Sleep
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_DISPLAY_REQUIRED)

        self.bind("<Escape>", self.exit_nexus)
        self.bind("<Motion>", self.wake_overlay) # Wake up a small overlay if mouse moves
        
        self.overlay_active = False
        self.after_id = None
        
        # Draw static header once
        self.header_text1 = self.canvas.create_text(self.width//2, 80, text="NEXUS REST MODE", fill="#00FF00", 
                                font=("Consolas", 45, "bold"))
        self.header_text2 = self.canvas.create_text(self.width//2, self.height-60, text="PRESS 'ESC' TO WAKE UP", 
                                fill="#005500", font=("Consolas", 16, "bold"))
        
        self.run_engine()

    def run_engine(self):
        # 1. THE FADE (This creates the 'smooth' trails)
        self.canvas.create_rectangle(0, 0, self.width, self.height, fill="black", stipple="gray50")
        
        # Ensure header stays visible
        if self.overlay_active:
            self.canvas.itemconfig(self.header_text1, state="hidden")
            self.canvas.itemconfig(self.header_text2, state="hidden")
        else:
            self.canvas.itemconfig(self.header_text1, state="normal")
            self.canvas.itemconfig(self.header_text2, state="normal")
            self.canvas.tag_raise(self.header_text1)
            self.canvas.tag_raise(self.header_text2)

        # 3. THE PARTICLE ENGINE (USING PRE-ALLOCATED POOL)
        for i in range(self.columns):
            y = self.drops[i]
            x = i * self.font_size
            pool_item = self.pool[i]

            if y > 0 and y < self.height + 100:
                char = random.choice(self.chars)
                # Update Head
                self.canvas.coords(pool_item["head"], x, y)
                self.canvas.itemconfig(pool_item["head"], text=char, state="normal")
                # Update Body
                self.canvas.coords(pool_item["body"], x, y - self.font_size)
                self.canvas.itemconfig(pool_item["body"], text=char, state="normal")
            else:
                self.canvas.itemconfig(pool_item["head"], state="hidden")
                self.canvas.itemconfig(pool_item["body"], state="hidden")

            # SPEED: High-velocity drop increment
            self.drops[i] += 25  

            # Reset logic: If it hits bottom, reset to a random height above the screen
            if self.drops[i] > self.height:
                if random.random() > 0.90: 
                    self.drops[i] = random.randint(-400, 0)

        # 4. OVERCLOCK: Target 10ms for smooth 100+ FPS feel
        self.after(15, self.run_engine)

    def wake_overlay(self, event):
        if not self.overlay_active:
            self.overlay_active = True
            self.configure(cursor="arrow")
            
            # Sleek CustomTkinter Overlay
            self.overlay_frame = ctk.CTkFrame(self, fg_color="#111", border_width=2, border_color="#00FF00", corner_radius=15, width=300, height=150)
            self.overlay_frame.place(relx=0.5, rely=0.5, anchor="center")
            
            ctk.CTkLabel(self.overlay_frame, text="SYSTEM LOCKED", font=("Consolas", 18, "bold"), text_color="#00FF00").pack(pady=(20, 10))
            
            ctk.CTkButton(self.overlay_frame, text="WAKE SYSTEM (ESC)", fg_color="#111", hover_color="#222", 
                          border_width=1, border_color="#00FF00", font=("Consolas", 12, "bold"), 
                          command=self.exit_nexus).pack(pady=10, padx=20)
                          
        # Reset hide timer to keep it awake as long as mouse is moving
        if self.after_id:
            self.after_cancel(self.after_id)
        self.after_id = self.after(3000, self.hide_overlay)

    def hide_overlay(self):
        if hasattr(self, 'overlay_frame') and self.overlay_frame.winfo_exists():
            self.overlay_frame.destroy()
        self.overlay_active = False
        self.configure(cursor="none")

    def exit_nexus(self, event=None):
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        self.destroy()

if __name__ == "__main__":
    app = UltimateRestMode()
    app.mainloop()