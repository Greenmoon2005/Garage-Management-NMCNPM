import tkinter as tk
from tkinter import messagebox, ttk
from database import init_db
import auth
import utils

class GarageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Garage Management Demo - Module 1")
        self.root.geometry("850x550")
        self.current_user = None
        self.show_login()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_screen()
        frame = tk.Frame(self.root, pady=60)
        frame.pack()

        tk.Label(frame, text="QUẢN TRỊ & PHÂN QUYỀN", font=("Arial", 20, "bold"), fg="#2980b9").pack(pady=20)
        
        tk.Label(frame, text="Username:").pack()
        self.ent_user = tk.Entry(frame, font=("Arial", 12))
        self.ent_user.pack(pady=5)
        self.ent_user.insert(0, "admin")

        tk.Label(frame, text="Password:").pack()
        self.ent_pass = tk.Entry(frame, show="*", font=("Arial", 12))
        self.ent_pass.pack(pady=5)
        self.ent_pass.insert(0, "admin123")

        tk.Button(frame, text="Đăng nhập", command=self.handle_login, bg="#3498db", fg="white", font=("Arial", 11, "bold"), width=15).pack(pady=25)

    def handle_login(self):
        u = self.ent_user.get()
        p = self.ent_pass.get()
        user = auth.login_user(u, p)

        if user:
            if user[2] == 'Locked':
                messagebox.showerror("Lỗi", "Tài khoản này đang bị khóa!")
            else:
                self.current_user = user
                self.show_dashboard()
        else:
            messagebox.showerror("Lỗi", "Sai thông tin đăng nhập!")

    def show_dashboard(self):
        self.clear_screen()
        
        # Navbar
        nav = tk.Frame(self.root, bg="#34495e", height=50)
        nav.pack(fill="x")
        tk.Label(nav, text=f"User: {self.current_user[0]} | Role: {self.current_user[1]}", bg="#34495e", fg="white", padx=15).pack(side="left")
        tk.Button(nav, text="Đăng xuất", command=self.show_login, bg="#c0392b", fg="white", bd=0, padx=10).pack(side="right", padx=10, pady=10)

        # Content
        content = tk.Frame(self.root, padx=30, pady=20)
        content.pack(fill="both", expand=True)

        tk.Label(content, text="DANH SÁCH TÀI KHOẢN HỆ THỐNG", font=("Arial", 14, "bold")).pack(anchor="w", pady=(0, 15))

        # Treeview
        columns = ("id", "username", "role", "status")
        self.tree = ttk.Treeview(content, columns=columns, show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("username", text="Tên tài khoản")
        self.tree.heading("role", text="Quyền hạn")
        self.tree.heading("status", text="Trạng thái")
        
        self.tree.column("id", width=50)
        self.tree.pack(fill="both", expand=True)
        self.refresh_table()

        # Buttons
        actions = tk.Frame(content, pady=20)
        actions.pack(fill="x")

        tk.Button(actions, text="Khóa/Mở tài khoản", command=self.handle_toggle, bg="#f1c40f", font=("Arial", 10, "bold"), padx=10).pack(side="left", padx=5)
        tk.Button(actions, text="Sao lưu CSDL (Backup)", command=self.handle_backup, bg="#27ae60", fg="white", font=("Arial", 10, "bold"), padx=10).pack(side="left", padx=5)

    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in auth.get_all_users():
            tag = 'locked' if row[3] == 'Locked' else 'active'
            self.tree.insert("", "end", values=row, tags=(tag,))
        self.tree.tag_configure('locked', foreground='red')

    def handle_toggle(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Chú ý", "Hãy chọn một dòng để thực hiện!")
            return
        
        item = self.tree.item(selected)
        uid, uname, role, status = item['values']
        new_status = 'Locked' if status == 'Active' else 'Active'
        
        auth.update_user_status(uid, new_status)
        messagebox.showinfo("Thành công", f"Đã cập nhật trạng thái {uname} thành {new_status}")
        self.refresh_table()

    def handle_backup(self):
        success, msg = utils.backup_database()
        if success:
            messagebox.showinfo("Backup", f"Sao lưu thành công!\nĐường dẫn: {msg}")
        else:
            messagebox.showerror("Lỗi", f"Không thể sao lưu: {msg}")

if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = GarageApp(root)
    root.mainloop()
