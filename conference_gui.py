import tkinter as tk
from tkinter import messagebox
from conference_system import ConferenceSystem

class ConferenceGUI:
    def __init__(self):
        self.system = ConferenceSystem()
        self.window = tk.Tk()
        self.window.title("GreenWave Conference System")
        self.window.geometry("600x500")

        self.email_entry = None
        self.name_entry = None
        self.login_email = None

        self.main_menu()

        self.window.mainloop()

    def clear(self):
        for widget in self.window.winfo_children():
            widget.destroy()

    def main_menu(self):
        self.clear()
        tk.Label(self.window, text="GreenWave Conference", font=("Arial", 18)).pack(pady=20)

        tk.Button(self.window, text="Create Account", width=25, command=self.create_account).pack(pady=10)
        tk.Button(self.window, text="Login", width=25, command=self.login_screen).pack(pady=10)
        tk.Button(self.window, text="Admin Login", width=25, command=self.admin_screen).pack(pady=10)

    def create_account(self):
        self.clear()
        tk.Label(self.window, text="Create Account", font=("Arial", 16)).pack(pady=20)

        tk.Label(self.window, text="Email").pack()
        self.email_entry = tk.Entry(self.window)
        self.email_entry.pack()

        tk.Label(self.window, text="Name").pack()
        self.name_entry = tk.Entry(self.window)
        self.name_entry.pack()

        tk.Button(self.window, text="Create", command=self.save_account).pack(pady=10)
        tk.Button(self.window, text="Back", command=self.main_menu).pack()

    def save_account(self):
        try:
            email = self.email_entry.get()
            name = self.name_entry.get()
            if email == "" or name == "":
                raise ValueError

            self.system.register_attendee(email, name)
            messagebox.showinfo("Success", "Account Created")
            self.main_menu()

        except ValueError:
            messagebox.showerror("Error", "Invalid input")

    def login_screen(self):
        self.clear()
        tk.Label(self.window, text="Login", font=("Arial", 16)).pack(pady=20)

        tk.Label(self.window, text="Email").pack()
        self.email_entry = tk.Entry(self.window)
        self.email_entry.pack()

        tk.Button(self.window, text="Login", command=self.login).pack(pady=10)
        tk.Button(self.window, text="Back", command=self.main_menu).pack()

    def login(self):
        email = self.email_entry.get()
        att = self.system.find_attendee(email)

        if att:
            self.login_email = email
            self.attendee_menu()
        else:
            messagebox.showerror("Error", "Account not found")

    def attendee_menu(self):
        self.clear()
        tk.Label(self.window, text="Attendee Dashboard", font=("Arial", 16)).pack(pady=20)

        tk.Button(self.window, text="Buy Exhibition Pass", width=25,
                  command=self.buy_ex_pass).pack(pady=10)
        tk.Button(self.window, text="Buy All Access Pass", width=25,
                  command=self.buy_all_access).pack(pady=10)
        tk.Button(self.window, text="Reserve Workshop", width=25,
                  command=self.reserve_workshop).pack(pady=10)
        tk.Button(self.window, text="View Profile", width=25,
                  command=self.view_profile).pack(pady=10)
        tk.Button(self.window, text="Logout", width=25,
                  command=self.main_menu).pack(pady=20)

    def buy_ex_pass(self):
        self.clear()
        tk.Label(self.window, text="Select Exhibition ID (1,2,3)", font=("Arial", 14)).pack(pady=20)

        self.ex_entry = tk.Entry(self.window)
        self.ex_entry.pack()

        tk.Button(self.window, text="Buy",
                  command=self.confirm_ex_pass).pack(pady=10)
        tk.Button(self.window, text="Back", command=self.attendee_menu).pack()

    def confirm_ex_pass(self):
        try:
            eid = int(self.ex_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a number")
            return

        att = self.system.find_attendee(self.login_email)
        ok = self.system.buy_exhibition_pass(att, eid)

        if ok:
            messagebox.showinfo("Success", "Exhibition Pass Purchased")
        else:
            messagebox.showerror("Error", "Invalid Exhibition ID")

    def buy_all_access(self):
        att = self.system.find_attendee(self.login_email)
        self.system.buy_all_access_pass(att)
        messagebox.showinfo("Success", "All Access Pass Purchased")

    def reserve_workshop(self):
        self.clear()
        tk.Label(self.window, text="Enter Workshop ID", font=("Arial", 14)).pack(pady=20)

        self.ws_entry = tk.Entry(self.window)
        self.ws_entry.pack()

        tk.Button(self.window, text="Reserve",
                  command=self.confirm_reservation).pack(pady=10)
        tk.Button(self.window, text="Back", command=self.attendee_menu).pack()

    def confirm_reservation(self):
        wid = self.ws_entry.get()
        att = self.system.find_attendee(self.login_email)

        msg = self.system.reserve_workshop(att, wid)
        messagebox.showinfo("Status", msg)

    def view_profile(self):
        self.clear()
        att = self.system.find_attendee(self.login_email)

        tk.Label(self.window, text=f"Email: {att.email}", font=("Arial", 12)).pack(pady=5)
        tk.Label(self.window, text=f"Name: {att.name}", font=("Arial", 12)).pack(pady=5)

        if att.ticket:
            tk.Label(self.window, text=f"Ticket Type: {att.ticket.get_type()}").pack(pady=5)
        else:
            tk.Label(self.window, text="No Ticket Purchased").pack(pady=5)

        tk.Button(self.window, text="Back", command=self.attendee_menu).pack(pady=20)

    def admin_screen(self):
        self.clear()
        tk.Label(self.window, text="Admin Panel", font=("Arial", 16)).pack(pady=20)

        tk.Button(self.window, text="View Daily Sales", width=25,
                  command=self.show_sales).pack(pady=10)

        tk.Button(self.window, text="Upgrade Ticket", width=25,
                  command=self.upgrade_screen).pack(pady=10)

        tk.Button(self.window, text="Back", width=25,
                  command=self.main_menu).pack(pady=10)

    def show_sales(self):
        count = self.system.get_daily_sales()
        messagebox.showinfo("Sales", f"Tickets sold today: {count}")

    def upgrade_screen(self):
        self.clear()
        tk.Label(self.window, text="Enter Attendee Email", font=("Arial", 14)).pack(pady=20)

        self.upg_email = tk.Entry(self.window)
        self.upg_email.pack()

        tk.Label(self.window, text="Enter New Exhibition ID (1-3)").pack(pady=10)
        self.upg_ex = tk.Entry(self.window)
        self.upg_ex.pack()

        tk.Button(self.window, text="Upgrade", command=self.confirm_upgrade).pack(pady=10)
        tk.Button(self.window, text="Back", command=self.admin_screen).pack()

    def confirm_upgrade(self):
        email = self.upg_email.get()
        att = self.system.find_attendee(email)

        if att is None:
            messagebox.showerror("Error", "Attendee not found")
            return

        try:
            ex = int(self.upg_ex.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a number")
            return

        msg = self.system.upgrade_ticket(att, ex)
        messagebox.showinfo("Status", msg)
