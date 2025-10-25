from tkinter import Tk, Label, Button, Entry, Listbox, Scrollbar, messagebox, Frame
from tkinter import ttk
import json
import os
import random
import string


class PasswordManager:

    def __init__(self, root):
        self.root = root
        self.root.title("🔐 SecurePass Manager")
        self.root.geometry("1200x750")
        self.root.resizable(width=True, height=True)

        # Modern color scheme
        self.bg_color = '#1a1a2e'
        self.secondary_bg = '#16213e'
        self.accent_color = '#0f3460'
        self.highlight_color = '#e94560'
        self.text_color = '#eee'
        self.success_color = '#00d9ff'

        self.root.configure(bg=self.bg_color)

        # Data file to store passwords
        self.data_file = "passwords.json"
        self.passwords = self.load_passwords()

        # Create main container with padding
        main_container = Frame(self.root, bg=self.bg_color)
        main_container.pack(fill='both', expand=True, padx=30, pady=20)

        # Header with modern styling
        self.create_header(main_container)

        # Entry section with cards
        self.create_entry_section(main_container)

        # Buttons with modern styling
        self.create_button_section(main_container)

        # Password list with modern design
        self.create_password_list_section(main_container)

        # Status bar
        self.create_status_bar(main_container)

    def create_header(self, parent):
        """Create modern header"""
        header_frame = Frame(parent, bg=self.secondary_bg, relief='flat', bd=0)
        header_frame.pack(fill='x', pady=(0, 30))

        # Title with icon
        title_label = Label(header_frame, text="🔐 SecurePass Manager",
                            font=("Helvetica", 32, "bold"),
                            fg=self.success_color, bg=self.secondary_bg,
                            pady=20)
        title_label.pack()

        subtitle_label = Label(header_frame, text="Keep your passwords safe and organized",
                               font=("Helvetica", 12),
                               fg=self.text_color, bg=self.secondary_bg)
        subtitle_label.pack(pady=(0, 15))

    def create_entry_section(self, parent):
        """Create entry section with card design"""
        entry_frame = Frame(parent, bg=self.bg_color)
        entry_frame.pack(fill='x', pady=(0, 20))

        # Card container
        card_frame = Frame(entry_frame, bg=self.secondary_bg, relief='flat', bd=0)
        card_frame.pack(fill='x', padx=10, pady=10)

        # Inner padding
        inner_frame = Frame(card_frame, bg=self.secondary_bg)
        inner_frame.pack(fill='x', padx=20, pady=20)

        labels_info = [
            ('🆔 ID', 0),
            ('🌐 Website', 1),
            ('👤 Username', 2),
            ('🔑 Password', 3)
        ]

        self.entry_boxes = []

        for label_text, col in labels_info:
            # Column frame
            col_frame = Frame(inner_frame, bg=self.secondary_bg)
            col_frame.grid(row=0, column=col, padx=15, pady=5, sticky='ew')

            # Label with icon
            Label(col_frame, text=label_text,
                  bg=self.secondary_bg, fg=self.success_color,
                  font=("Helvetica", 11, "bold")).pack(anchor='w', pady=(0, 8))

            # Entry with modern styling
            show = "*" if col == 3 else ""
            entry_box = Entry(col_frame, width=22,
                              font=("Helvetica", 12),
                              bg=self.accent_color, fg=self.text_color,
                              insertbackground=self.text_color,
                              relief='flat', bd=0,
                              show=show)
            entry_box.pack(fill='x', ipady=8)

            # Add subtle border effect
            border_frame = Frame(col_frame, bg=self.highlight_color, height=2)
            border_frame.pack(fill='x')

            self.entry_boxes.append(entry_box)

            # Configure column weights
            inner_frame.columnconfigure(col, weight=1)

    def create_button_section(self, parent):
        """Create modern button section"""
        button_frame = Frame(parent, bg=self.bg_color)
        button_frame.pack(fill='x', pady=(0, 20))

        # Center the buttons
        center_frame = Frame(button_frame, bg=self.bg_color)
        center_frame.pack()

        buttons_info = [
            ('💾 Save', '#27ae60', self.save_password),
            ('✏️ Update', '#3498db', self.update_password),
            ('🗑️ Delete', '#e74c3c', self.delete_password),
            ('📋 Copy', '#9b59b6', self.copy_password),
            ('🎲 Generate', '#f39c12', self.generate_password),
            ('🔄 Clear', '#95a5a6', self.clear_entries)
        ]

        for i, (text, color, command) in enumerate(buttons_info):
            btn = Button(center_frame, text=text, bg=color, fg='white',
                         font=("Helvetica", 11, "bold"),
                         width=14, height=2,
                         relief='flat', bd=0,
                         cursor='hand2',
                         activebackground=self._darken_color(color),
                         activeforeground='white',
                         command=command)
            btn.grid(row=0, column=i, padx=8, pady=5)

            # Add hover effect
            btn.bind('<Enter>', lambda e, b=btn, c=color: b.configure(bg=self._lighten_color(c)))
            btn.bind('<Leave>', lambda e, b=btn, c=color: b.configure(bg=c))

    def create_password_list_section(self, parent):
        """Create modern password list"""
        list_frame = Frame(parent, bg=self.secondary_bg, relief='flat', bd=0)
        list_frame.pack(fill='both', expand=True, padx=10, pady=10)

        # Header
        list_header = Label(list_frame, text="📋 Saved Passwords",
                            font=("Helvetica", 14, "bold"),
                            fg=self.success_color, bg=self.secondary_bg,
                            anchor='w')
        list_header.pack(fill='x', padx=20, pady=(15, 10))

        # Listbox container
        listbox_container = Frame(list_frame, bg=self.secondary_bg)
        listbox_container.pack(fill='both', expand=True, padx=20, pady=(0, 20))

        # Scrollbar with modern styling
        scrollbar = Scrollbar(listbox_container, bg=self.accent_color,
                              troughcolor=self.secondary_bg,
                              relief='flat', bd=0, width=15)
        scrollbar.pack(side='right', fill='y')

        # Listbox with modern styling
        self.password_listbox = Listbox(listbox_container,
                                        font=("Consolas", 11),
                                        bg=self.accent_color,
                                        fg=self.text_color,
                                        selectbackground=self.highlight_color,
                                        selectforeground='white',
                                        relief='flat', bd=0,
                                        highlightthickness=0,
                                        yscrollcommand=scrollbar.set,
                                        activestyle='none')
        self.password_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.password_listbox.yview)

        # Bind double-click to load entry
        self.password_listbox.bind('<Double-Button-1>', self.load_selected)

        # Instructions label
        info_label = Label(list_frame,
                           text="💡 Double-click any entry to edit",
                           font=("Helvetica", 9, "italic"),
                           fg='#95a5a6', bg=self.secondary_bg)
        info_label.pack(pady=(0, 10))

        self.refresh_password_list()

    def create_status_bar(self, parent):
        """Create status bar at bottom"""
        status_frame = Frame(parent, bg=self.accent_color, relief='flat', bd=0)
        status_frame.pack(fill='x', pady=(10, 0))

        self.status_label = Label(status_frame,
                                  text=f"📊 Total Passwords: {len(self.passwords)}",
                                  font=("Helvetica", 10),
                                  fg=self.text_color, bg=self.accent_color,
                                  anchor='w', padx=10, pady=8)
        self.status_label.pack(fill='x')

    def update_status_bar(self):
        """Update status bar information"""
        self.status_label.config(text=f"📊 Total Passwords: {len(self.passwords)}")

    def _lighten_color(self, hex_color):
        """Lighten a hex color for hover effect"""
        # Simple lighten by adding to RGB values
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
        rgb = tuple(min(255, c + 30) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*rgb)

    def _darken_color(self, hex_color):
        """Darken a hex color for active effect"""
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
        rgb = tuple(max(0, c - 30) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*rgb)

    def load_passwords(self):
        """Load passwords from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_passwords(self):
        """Save passwords to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.passwords, f, indent=4)

    def save_password(self):
        """Save a new password entry"""
        id_val = self.entry_boxes[0].get().strip()
        website = self.entry_boxes[1].get().strip()
        username = self.entry_boxes[2].get().strip()
        password = self.entry_boxes[3].get().strip()

        if not all([id_val, website, username, password]):
            messagebox.showerror("❌ Error", "All fields are required!", parent=self.root)
            return

        # Check if ID already exists
        if any(p['id'] == id_val for p in self.passwords):
            messagebox.showerror("❌ Error", "ID already exists!", parent=self.root)
            return

        entry = {
            'id': id_val,
            'website': website,
            'username': username,
            'password': password
        }

        self.passwords.append(entry)
        self.save_passwords()
        self.refresh_password_list()
        self.clear_entries()
        self.update_status_bar()
        messagebox.showinfo("✅ Success", "Password saved successfully!", parent=self.root)

    def update_password(self):
        """Update an existing password entry"""
        id_val = self.entry_boxes[0].get().strip()
        website = self.entry_boxes[1].get().strip()
        username = self.entry_boxes[2].get().strip()
        password = self.entry_boxes[3].get().strip()

        if not id_val:
            messagebox.showerror("❌ Error", "ID is required to update!", parent=self.root)
            return

        for entry in self.passwords:
            if entry['id'] == id_val:
                if website:
                    entry['website'] = website
                if username:
                    entry['username'] = username
                if password:
                    entry['password'] = password

                self.save_passwords()
                self.refresh_password_list()
                self.clear_entries()
                messagebox.showinfo("✅ Success", "Password updated successfully!", parent=self.root)
                return

        messagebox.showerror("❌ Error", "ID not found!", parent=self.root)

    def delete_password(self):
        """Delete a password entry"""
        id_val = self.entry_boxes[0].get().strip()

        if not id_val:
            messagebox.showerror("❌ Error", "ID is required to delete!", parent=self.root)
            return

        for i, entry in enumerate(self.passwords):
            if entry['id'] == id_val:
                confirm = messagebox.askyesno("⚠️ Confirm",
                                              f"Delete password for {entry['website']}?",
                                              parent=self.root)
                if confirm:
                    self.passwords.pop(i)
                    self.save_passwords()
                    self.refresh_password_list()
                    self.clear_entries()
                    self.update_status_bar()
                    messagebox.showinfo("✅ Success", "Password deleted successfully!", parent=self.root)
                return

        messagebox.showerror("❌ Error", "ID not found!", parent=self.root)

    def copy_password(self):
        """Copy password to clipboard"""
        id_val = self.entry_boxes[0].get().strip()

        if not id_val:
            messagebox.showerror("❌ Error", "ID is required to copy password!", parent=self.root)
            return

        for entry in self.passwords:
            if entry['id'] == id_val:
                self.root.clipboard_clear()
                self.root.clipboard_append(entry['password'])
                messagebox.showinfo("✅ Success", "Password copied to clipboard!", parent=self.root)
                return

        messagebox.showerror("❌ Error", "ID not found!", parent=self.root)

    def generate_password(self):
        """Generate a random strong password"""
        length = 16
        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))

        # Clear password field and insert generated password
        self.entry_boxes[3].delete(0, 'end')
        self.entry_boxes[3].insert(0, password)

        messagebox.showinfo("✅ Success",
                            f"Strong password generated!\nLength: {length} characters",
                            parent=self.root)

    def clear_entries(self):
        """Clear all entry boxes"""
        for entry in self.entry_boxes:
            entry.delete(0, 'end')

    def refresh_password_list(self):
        """Refresh the password listbox"""
        self.password_listbox.delete(0, 'end')
        for entry in self.passwords:
            # Format the display with better alignment
            display_text = f"🔑 {entry['id']:12} │ 🌐 {entry['website']:25} │ 👤 {entry['username']:25}"
            self.password_listbox.insert('end', display_text)

    def load_selected(self, event):
        """Load selected password entry into entry boxes"""
        try:
            selection = self.password_listbox.curselection()
            if selection:
                index = selection[0]
                entry = self.passwords[index]

                self.clear_entries()
                self.entry_boxes[0].insert(0, entry['id'])
                self.entry_boxes[1].insert(0, entry['website'])
                self.entry_boxes[2].insert(0, entry['username'])
                self.entry_boxes[3].insert(0, entry['password'])
        except:
            pass


if __name__ == "__main__":
    root = Tk()
    root_class = PasswordManager(root)
    root.mainloop()