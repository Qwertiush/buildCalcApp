import customtkinter as ctk
from components.enviro import Enviro

class Body:

    def __init__(self,data,costs_callback,enviro_totals,enviros_partial_costs,enviros_quantity):
        self.data = data
        self.enviro_totals = enviro_totals
        self.enviros_partial_costs = enviros_partial_costs
        self.enviros_quantity = enviros_quantity
        self.sum_of_totals = 0
        self.cost_callback = costs_callback

    def update_total_sum(self,idx, total_sum, partial_costs, quantity):

        self.enviro_totals[idx] = total_sum

        self.sum_of_totals = round(sum(self.enviro_totals),2)

        self.totalTotal.configure(text=f"{self.sum_of_totals} £")

        self.enviros_partial_costs[idx] = partial_costs

        self.enviros_quantity[idx] = quantity

        self.cost_callback(self.enviros_partial_costs,self.enviro_totals,self.sum_of_totals, self.enviros_quantity)

    def initialize(self, master):

        print("initializing body")
        frame = ctk.CTkScrollableFrame(master=master, height=600, width=900)
        frame.pack(pady=20, padx=60, fill="both", expand=True)

        for i in range(len(self.data)):
            env = Enviro(i,self.data[i],self.update_total_sum)
            env.initialize(frame)

        totalFrame = ctk.CTkFrame(master=frame,width=900)
        totalFrame.pack(pady=10)

        spacer = ctk.CTkLabel(master=totalFrame, text="", width=650)
        spacer.pack(side="left")
        
        totalTotalLabel = ctk.CTkLabel(master=totalFrame, text="total: ",width=100,bg_color="#1b6698")
        totalTotalLabel.pack(side="left")

        self.totalTotal = ctk.CTkLabel(master=totalFrame, text="0 £",width=150,bg_color="#3498db")
        self.totalTotal.pack(side="left")


        