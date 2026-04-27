import tkinter as tk
from tkinter import messagebox
import requests
import threading
import re

class TokenCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PHANTOM - Token Checker")
        self.root.geometry("500x400")
        self.root.configure(bg="#0B0B0E")
        self.root.resizable(False, False)
        
        # Colors
        self.bg_color = "#0B0B0E"
        self.container_color = "#15151B"
        self.accent_color = "#00A2FF"
        self.text_color = "#FFFFFF"
        self.gray_text = "#8E8E93"
        self.border_color = "#2C2C34"
        self.success_color = "#00FF7F"
        self.error_color = "#FF4B4B"
        
        self.create_widgets()
        
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.bg_color, padx=30, pady=25)
        header_frame.pack(fill=tk.X)
        
        tk.Label(header_frame, text="PHANTOM", font=("Segoe UI", 24, "bold"), 
                 fg=self.accent_color, bg=self.bg_color).pack(side=tk.LEFT)
        
        tk.Label(header_frame, text="V2.2 LITE", font=("Segoe UI", 10, "bold"), 
                 fg=self.gray_text, bg=self.bg_color).pack(side=tk.LEFT, padx=10, pady=(10, 0))
        
        # Main Container
        container = tk.Frame(self.root, bg=self.bg_color, padx=30)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Token Input
        tk.Label(container, text="DISCORD TOKEN", font=("Segoe UI", 10, "bold"), 
                 fg=self.accent_color, bg=self.bg_color).pack(anchor=tk.W, pady=(10, 5))
        
        self.token_entry = tk.Entry(container, font=("Segoe UI", 11), bg=self.container_color, 
                                   fg=self.text_color, insertbackground=self.text_color,
                                   relief=tk.FLAT, bd=10)
        self.token_entry.pack(fill=tk.X, pady=(0, 20))
        self.token_entry.config(highlightthickness=1, highlightbackground=self.border_color, 
                               highlightcolor=self.accent_color)
        
        # Visual Indicator (Status Light & Label)
        self.status_frame = tk.Frame(container, bg=self.container_color, padx=20, pady=20)
        self.status_frame.pack(fill=tk.X, pady=10)
        self.status_frame.config(highlightthickness=1, highlightbackground=self.border_color)
        
        self.indicator = tk.Canvas(self.status_frame, width=20, height=20, bg=self.container_color, 
                                 highlightthickness=0)
        self.indicator.pack(side=tk.LEFT)
        self.light = self.indicator.create_oval(2, 2, 18, 18, fill=self.gray_text)
        
        self.status_label = tk.Label(self.status_frame, text="READY TO SCAN", font=("Segoe UI", 12, "bold"),
                                   fg=self.text_color, bg=self.container_color)
        self.status_label.pack(side=tk.LEFT, padx=15)
        
        # Action Button
        self.verify_btn = tk.Button(container, text="VERIFY TOKEN", font=("Segoe UI", 12, "bold"),
                                   bg=self.accent_color, fg=self.text_color, relief=tk.FLAT,
                                   activebackground="#0086D4", activeforeground=self.text_color,
                                   cursor="hand2", command=self.start_verification, pady=12)
        self.verify_btn.pack(fill=tk.X, pady=30)

    def set_status(self, text, color):
        self.status_label.config(text=text, fg=color)
        self.indicator.itemconfig(self.light, fill=color)
        self.status_frame.config(highlightbackground=color)

    def start_verification(self):
        token = self.token_entry.get().strip()
        if not token:
            messagebox.showwarning("PHANTOM", "PLEASE ENTER A TOKEN.")
            return
        
        # Basic format check
        if not re.match(r"^[A-Za-z0-9\-_]+\.[A-Za-z0-9\-_]+\.[A-Za-z0-9\-_]+$", token):
            self.set_status("INVALID FORMAT", self.error_color)
            return
            
        self.verify_btn.config(state=tk.DISABLED, bg=self.border_color)
        self.set_status("CHECKING...", self.accent_color)
        
        threading.Thread(target=self.check_token, args=(token,), daemon=True).start()

    def check_token(self, token):
        headers = {"Authorization": token, "Content-Type": "application/json"}
        try:
            response = requests.get("https://discord.com/api/v10/users/@me", headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                username = data.get("username", "VALID")
                self.root.after(0, lambda: self.set_status(f"VALID: {username.upper()}", self.success_color))
            elif response.status_code == 401:
                self.root.after(0, lambda: self.set_status("INVALID / EXPIRED", self.error_color))
            elif response.status_code == 429:
                self.root.after(0, lambda: self.set_status("RATE LIMITED", self.error_color))
            else:
                self.root.after(0, lambda: self.set_status(f"ERROR {response.status_code}", self.error_color))
                
        except Exception:
            self.root.after(0, lambda: self.set_status("CONNECTION ERROR", self.error_color))
        finally:
            self.root.after(0, lambda: self.verify_btn.config(state=tk.NORMAL, bg=self.accent_color))

if __name__ == "__main__":
    root = tk.Tk()
    app = TokenCheckerApp(root)
    root.mainloop()
