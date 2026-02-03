import tkinter as tk
from tkinter import ttk, messagebox
import re
class PasswordStrengthChecker:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("650x700")
        self.root.configure(bg='#1E272E')
        
        # Title.
        title_label = tk.Label(
            root,
            text="Password Strength Analyzer",
            font=("Arial", 26, "bold"),
            bg='#1E272E',
            fg='#FFFFFF'
        )
        title_label.pack(pady=20)
        # Main Frame.
        main_frame = tk.Frame(root, bg='#2C3A47', padx=30, pady=30)
        main_frame.pack(padx=20, pady=10, fill='both', expand=True)
        
        # Password Entry Frame.
        entry_frame = tk.Frame(main_frame, bg='#2C3A47')
        entry_frame.pack(pady=10, fill='x')
        tk.Label(
            entry_frame,
            text="Enter Password:",
            font=("Arial", 13, "bold"),
            bg='#2C3A47',
            fg='#FFFFFF'
        ).pack(anchor='w', pady=5)
        
        password_entry_frame = tk.Frame(entry_frame, bg='#2C3A47')
        password_entry_frame.pack(fill='x')
        
        self.password_var = tk.StringVar()
        self.password_var.trace('w', self.on_password_change)
        
        self.password_entry = tk.Entry(
            password_entry_frame,
            textvariable=self.password_var,
            font=("Arial", 12),
            show="•",
            width=35
        )
        self.password_entry.pack(side=tk.LEFT, ipady=8, fill='x', expand=True)
        
        self.show_password_var = tk.BooleanVar()
        show_btn = tk.Checkbutton(
            password_entry_frame,
            text="👁",
            variable=self.show_password_var,
            command=self.toggle_password,
            font=("Arial", 12),
            bg='#2C3A47',
            fg='#FFFFFF',
            selectcolor='#2C3A47',
            activebackground='#2C3A47',
            activeforeground='#FFFFFF'
        )
        show_btn.pack(side=tk.LEFT, padx=5)
        
        # Check Button
        check_btn = tk.Button(
            main_frame,
            text="CHECK STRENGTH",
            command=self.check_strength,
            font=("Arial", 13, "bold"),
            bg='#3498DB',
            fg='white',
            padx=20,
            pady=12,
            cursor='hand2',
            relief=tk.RAISED,
            bd=3
        )
        check_btn.pack(pady=20)
        
        # Strength Meter Frame
        meter_frame = tk.Frame(main_frame, bg='#2C3A47')
        meter_frame.pack(pady=15, fill='x')
        
        tk.Label(
            meter_frame,
            text="Strength Level:",
            font=("Arial", 12, "bold"),
            bg='#2C3A47',
            fg='#FFFFFF'
        ).pack(anchor='w', pady=5)
        
        self.strength_canvas = tk.Canvas(
            meter_frame,
            height=40,
            bg='#34495E',
            highlightthickness=0
        )
        self.strength_canvas.pack(fill='x', pady=5)
        
        self.strength_label = tk.Label(
            meter_frame,
            text="",
            font=("Arial", 14, "bold"),
            bg='#2C3A47',
            fg='#FFFFFF'
        )
        self.strength_label.pack(pady=5)
        
        # Criteria Frame
        criteria_frame = tk.LabelFrame(
            main_frame,
            text="Password Criteria",
            font=("Arial", 12, "bold"),
            bg='#2C3A47',
            fg='#FFFFFF',
            padx=15,
            pady=15
        )
        criteria_frame.pack(pady=15, fill='both', expand=True)
        
        self.criteria_labels = {}
        criteria = [
            ("length", "✓ At least 8 characters long"),
            ("uppercase", "✓ Contains uppercase letters (A-Z)"),
            ("lowercase", "✓ Contains lowercase letters (a-z)"),
            ("numbers", "✓ Contains numbers (0-9)"),
            ("special", "✓ Contains special characters (!@#$%^&*)")
        ]
        
        for key, text in criteria:
            label = tk.Label(
                criteria_frame,
                text=text,
                font=("Arial", 11),
                bg='#2C3A47',
                fg='#95A5A6',
                anchor='w'
            )
            label.pack(anchor='w', pady=5)
            self.criteria_labels[key] = label
        
        # Score Frame
        score_frame = tk.Frame(main_frame, bg='#2C3A47')
        score_frame.pack(pady=10)
        
        self.score_label = tk.Label(
            score_frame,
            text="Score: 0/5",
            font=("Arial", 12, "bold"),
            bg='#2C3A47',
            fg='#FFFFFF'
        )
        self.score_label.pack()
        
        footer = tk.Label(
            root,
            text="SkillCraft Technology - Cybersecurity Internship Task 03",
            font=("Arial", 9),
            bg='#1E272E',
            fg='#95A5A6'
        )
        footer.pack(side=tk.BOTTOM, pady=10)
    
    
    def toggle_password(self):
        """Toggle password visibility"""
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="•")
    

    def on_password_change(self, *args):
        """Update strength meter in real-time"""
        if len(self.password_var.get()) > 0:
            self.check_strength()
        else:
            self.reset_display()
    
    def check_strength(self):
        """Check password strength and update display"""
        password = self.password_var.get()
        
        if not password:
            messagebox.showwarning("Input Error", "Please enter a password!")
            return
        
        # Check criteria
        checks = {
            'length': len(password) >= 8,
            'uppercase': bool(re.search(r'[A-Z]', password)),
            'lowercase': bool(re.search(r'[a-z]', password)),
            'numbers': bool(re.search(r'[0-9]', password)),
            'special': bool(re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password))
        }
        

        # Update criteria labels
        for key, passed in checks.items():
            if passed:
                self.criteria_labels[key].config(fg='#2ECC71', font=("Arial", 11, "bold"))
            else:
                self.criteria_labels[key].config(fg='#95A5A6', font=("Arial", 11))
        
        # Calculate score
        score = sum(checks.values())
        self.score_label.config(text=f"Score: {score}/5")
        
        
        # Determine strength level
        if score == 5:
            strength = "Very Strong"
            color = '#2ECC71'  # Green
            percentage = 100
        elif score == 4:
            strength = "Strong"
            color = '#3498DB'  # Blue
            percentage = 80
        elif score == 3:
            strength = "Medium"
            color = '#F39C12'  # Orange
            percentage = 60
        elif score == 2:
            strength = "Weak"
            color = '#E67E22'  # Dark Orange
            percentage = 40
        else:
            strength = "Very Weak"
            color = '#E74C3C'  # Red
            percentage = 20
        
        # Update strength label
        self.strength_label.config(text=strength, fg=color)
        
        # Update strength meter
        self.draw_strength_meter(percentage, color)
    
    def draw_strength_meter(self, percentage, color):
        """Draw the strength meter bar"""
        self.strength_canvas.delete("all")
        canvas_width = self.strength_canvas.winfo_width()
        if canvas_width <= 1:
            canvas_width = 500
        
        # Background
        self.strength_canvas.create_rectangle(
            0, 0, canvas_width, 40,
            fill='#34495E',
            outline=''
        )
        
        # Strength bar
        bar_width = (canvas_width * percentage) / 100
        self.strength_canvas.create_rectangle(
            0, 0, bar_width, 40,
            fill=color,
            outline=''
        )
        
        # Percentage text
        self.strength_canvas.create_text(
            canvas_width / 2, 20,
            text=f"{percentage}%",
            font=("Arial", 12, "bold"),
            fill='#FFFFFF'
        )
    
    def reset_display(self):
        """Reset all displays"""
        self.strength_label.config(text="")
        self.score_label.config(text="Score: 0/5")
        self.strength_canvas.delete("all")
        
        for label in self.criteria_labels.values():
            label.config(fg='#95A5A6', font=("Arial", 11))

def main():
    root = tk.Tk()
    app = PasswordStrengthChecker(root)
    root.mainloop()

if __name__ == "__main__":
    main()
