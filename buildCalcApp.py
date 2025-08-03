#pyinstaller --onefile --windowed your_script.py

import customtkinter as ctk
import tkinter as tk
from components.nav_bar import NavBar
from components.body import Body
import json

class App:
    def __init__(self, root):
        self.root = root
        self.enviros_partial_costs = []
        self.enviros_total_costs = []
        self.enviros_total_cost = 0
        self.enviro_quantity = []

        # Read and initialize data
        self.data = self.read_json_file('assets/data/data.json')

        # Initialize components
        if self.data is not None:
            enviros_size = len(self.data)
            for enviro in self.data:
                self.enviros_partial_costs.append([0] * len(enviro["body"]))
                self.enviro_quantity.append([0] * len(enviro["body"]))

            self.enviros_total_costs = [0] * len(self.data)

            self.navbar = NavBar(self.enviros_partial_costs, self.enviros_total_costs, self.enviros_total_cost, self.enviro_quantity, self.data, self.show_popup, self.show_conf_popup)
            self.navbar.initialize(master=self.root)

            self.body = Body(self.data, self.costs_callback, self.enviros_total_costs, self.enviros_partial_costs, self.enviro_quantity)
            self.body.initialize(master=self.root)
        else:
            print("todo: error handling")

    def read_json_file(self, file_path):
        """Read and parse a JSON file."""
        try:
            with open(file_path, 'r') as file:
                data = json.load(file)
                return data
        except FileNotFoundError:
            print(f"File not found: {file_path}")
        except json.JSONDecodeError:
            print(f"Error decoding JSON from file: {file_path}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def costs_callback(self, enviros_partial, enviros_total, total, quantity):
        """Update cost data based on the callback from the body."""
        self.enviros_partial_costs = enviros_partial
        self.enviros_total_costs = enviros_total
        self.enviros_total_cost = total
        self.enviro_quantity = quantity

        self.navbar.update(self.enviros_partial_costs, self.enviros_total_costs, self.enviros_total_cost, quantity)

    def show_popup(self, title, message):
        # Create a pop-up window as a class attribute using tkinter.Toplevel
        self.popup = tk.Toplevel(self.root)
        self.popup.geometry("300x100")
        self.popup.title(f"{title}")

        # Make the window modal
        self.popup.transient(self.root)
        self.popup.grab_set()

        frame = ctk.CTkFrame(master=self.popup)
        frame.pack(expand=True, fill="both")

        # Add a label to the pop-up window
        popup_label = ctk.CTkLabel(master=frame, text=f"{message}")
        popup_label.pack(pady=10)
        
        # Add a close button to the pop-up window
        close_button = ctk.CTkButton(master=frame, text="OK", command=self.popup.destroy)
        close_button.pack(pady=10)

        # Center the pop-up window
        self.center_popup(self.popup)

    def show_conf_popup(self, data):
        # Create a pop-up window as a class attribute using tkinter.Toplevel
        self.cpopup = tk.Toplevel(self.root)
        self.cpopup.geometry("1000x800")
        self.cpopup.title("Modify configuration data.")

        # Make the window modal
        self.cpopup.transient(self.root)
        self.cpopup.grab_set()

        frame = ctk.CTkFrame(master=self.cpopup)
        frame.pack(expand=True, fill="both")

        #enviros start
        self.entry_vars_enviro_names = []
        self.entry_vars_enviro_services_names = [[] for _ in range(len(data))]
        self.entry_vars_enviro_services_prices = [[] for _ in range(len(data))]
        self.entry_vars_enviro_services_units = [[] for _ in range(len(data))]

        for i, enviro in enumerate(data):
            print(enviro["enviro"])
            entry_var_name = ctk.CTkEntry(master=frame)
            entry_var_name.insert(0, enviro["enviro"])
            self.entry_vars_enviro_names.append(entry_var_name)
            entry_var_name.pack(pady=5)

            enviro_frame = ctk.CTkFrame(master=frame)
            enviro_frame.pack(expand=True, fill="both")

            for j, service in enumerate(enviro["body"]):
                # Create a horizontal frame for each service (new line per service)
                service_frame = ctk.CTkFrame(master=enviro_frame)
                service_frame.pack(fill="x", pady=5)  # Vertical stacking with spacing

                # Entries packed horizontally within the service frame
                entry_var_service_name = ctk.CTkEntry(master=service_frame)
                entry_var_service_name.insert(0, service["name"])
                entry_var_service_name.pack(side="left", padx=2, expand=True, fill="x")

                entry_var_service_price = ctk.CTkEntry(master=service_frame)
                entry_var_service_price.insert(0, service["price"])
                entry_var_service_price.pack(side="left", padx=2, expand=True, fill="x")

                entry_var_service_unit = ctk.CTkEntry(master=service_frame)
                entry_var_service_unit.insert(0, service["unit"])
                entry_var_service_unit.pack(side="left", padx=2, expand=True, fill="x")

                # Store references to the entry variables
                self.entry_vars_enviro_services_names[i].append(entry_var_service_name)
                self.entry_vars_enviro_services_prices[i].append(entry_var_service_price)
                self.entry_vars_enviro_services_units[i].append(entry_var_service_unit)

            button = ctk.CTkButton(master=frame, text="Add Service",command=lambda: self.add_service())
            button.pack(pady=5)

        button = ctk.CTkButton(master=frame, text="Add Environment",command=lambda: self.add_enviro())
        button.pack(pady=5)

        button = ctk.CTkButton(master=frame, text="Save",command=lambda: self.save_conf_file())
        button.pack(pady=5)
        #enviros end

        # Center the pop-up window
        self.center_popup(self.cpopup)

    def save_conf_file(self):
        data = []
        for i, entry in enumerate(self.entry_vars_enviro_names):
            data.append({"enviro": entry.get()})

        print(f"Saving: {data}")

    def add_service(self):
        print("adding service")

    def add_enviro(self):
        print("adding enviro")

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    root = ctk.CTk()
    root.geometry("1000x800")

    app = App(root)

    root.mainloop()
