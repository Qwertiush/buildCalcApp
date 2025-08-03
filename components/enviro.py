import customtkinter as ctk

class Enviro:

    def __init__(self,idx, data, update_total_callback):
        self.idx = idx
        self.expanded = False
        self.data = data
        self.quantity = [0] * len(self.data["body"])
        self.total = [0] * len(self.data["body"])
        self.total_labels = []
        self.update_total_callback = update_total_callback

    def toggleFrame(self):
        if self.enviroFrame.winfo_ismapped():
            self.enviroFrame.pack_forget()
        else:
            self.enviroFrame.pack()

    def on_entry_change(self, idx, *args):
        try:
            self.quantity[idx] = float(self.entry_vars[idx].get())
            self.total[idx] = round(float(self.entry_vars[idx].get()) * float(self.data["body"][idx]["price"]),2)
        except ValueError:
            self.total[idx] = 0
        self.update_totals()

    def update_totals(self):
        total_sum = sum(self.total)
        self.totalTotal.configure(text=f"{total_sum} £")
        self.update_total_callback(self.idx,total_sum,self.total,self.quantity)

        for i, total_label in enumerate(self.total_labels):
            total_label.configure(text=f"{self.total[i]} £")

    def select_all(self, event):
        event.widget.select_range(0, 'end')
        return 'break'

    def initialize(self, master):
        frame = ctk.CTkFrame(master=master, width=900)
        frame.pack()

        button = ctk.CTkButton(master=frame, text=self.data["enviro"], command=self.toggleFrame, width=900)
        button.pack(pady=5)

        self.enviroFrame = ctk.CTkFrame(master=frame, width=900)
        self.entry_vars = []

        for i, item in enumerate(self.data["body"]):
            optionFrame = ctk.CTkFrame(master=self.enviroFrame, width=900)
            optionFrame.pack()

            name = ctk.CTkLabel(master=optionFrame, text=item["name"], width=650, anchor="w")
            name.pack(side="left")

            entry_var = ctk.StringVar(value="0")
            entry_var.trace_add("write", lambda name, index, mode, idx=i: self.on_entry_change(idx))
            self.entry_vars.append(entry_var)

            entry = ctk.CTkEntry(master=optionFrame, placeholder_text="0", width=50, textvariable=entry_var)
            entry.pack(side="left")
            entry.bind("<FocusIn>", self.select_all)  # Bind the focus-in event to select all text

            unit = ctk.CTkLabel(master=optionFrame, text=item["unit"], width=100)
            unit.pack(side="left")

            total_label = ctk.CTkLabel(master=optionFrame, text=f"{self.total[i]} £", width=100)
            total_label.pack(side="left")
            self.total_labels.append(total_label)

        totalFrame = ctk.CTkFrame(master=frame, width=900)
        totalFrame.pack()

        spacer = ctk.CTkLabel(master=totalFrame, text="", width=700)
        spacer.pack(side="left")

        totalTotalLabel = ctk.CTkLabel(master=totalFrame, text="total: ", width=100)
        totalTotalLabel.pack(side="left")

        self.totalTotal = ctk.CTkLabel(master=totalFrame, text="0 £", width=100, bg_color="#1b6698")
        self.totalTotal.pack(side="left")
