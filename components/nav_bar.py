import customtkinter as ctk
import tkinter as tk
import tkinter.filedialog as fd
from PIL import Image, ImageTk 
import json
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Image as Img
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

class NavBar:

    def __init__(self,enviros_partial_costs, enviros_total_costs,enviros_total, quantity, configuration_data, show_pop_up_callback, show_conf_pop_up_callback):
        self.enviros_partial_costs = enviros_partial_costs
        self.enviros_total_costs = enviros_total_costs
        self.enviros_total = enviros_total
        self.enviro_quantity = quantity
        self.configuration_data = configuration_data
        self.show_pop_up_callback = show_pop_up_callback
        self.show_conf_pop_up_callback = show_conf_pop_up_callback

        self.jsonified_data = []

    def update(self, partial_costs, total_costs, total, quantity):
        self.enviros_partial_costs = partial_costs
        self.enviros_total_costs = total_costs
        self.enviros_total = total
        self.enviro_quantity = quantity

    def createJSON(self):

        print(self.enviro_quantity)
        print(self.enviros_partial_costs)

        print("Generating JSON file")
        data_to_json = []

        total_to_json = self.enviros_total
        j = 0
        for enviro in self.configuration_data:
            body_to_json = []
            i = 0
            for service in enviro["body"]:
                body_to_json.append({"name": service["name"], "quantity": self.enviro_quantity[j][i], "price": service["price"],"unit": service["unit"], "total": self.enviros_partial_costs[j][i]})
                i += 1
            enviro_total_json = self.enviros_total_costs[j]
            j +=  1

            data_to_json.append({"enviro": enviro["enviro"], "total": enviro_total_json, "body": body_to_json})

        full_data_to_json = {"total": total_to_json, "info": data_to_json}

        self.jsonified_data = full_data_to_json

        print(self.jsonified_data)

    def create_receipt(self, data, filename):
        doc = SimpleDocTemplate(filename, pagesize=letter)
        elements = []

        styles = getSampleStyleSheet()
        style_normal = styles["Normal"]
        style_title = styles["Title"]
        style_right_align = ParagraphStyle(name="RightAlign", parent=style_normal, alignment=2)

        def create_table(data):
            table = Table(data, colWidths=[150, 100, 100, 100, 100])
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), (0.5, 0.5, 0.5)),
                ('TEXTCOLOR', (0, 0), (-1, 0), (1, 1, 1)),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('GRID', (0, 0), (-1, -1), 1, (0, 0, 0)),
                ('BACKGROUND', (0, 1), (-1, -1), (1, 1, 1)),
            ]))
            return table
        
        image_path = "assets/pics/logo.png"
        with Image.open(image_path) as img:
            original_width, original_height = img.size

        # Define the desired height and calculate the corresponding width
        desired_height = 1 * inch
        aspect_ratio = original_width / original_height
        desired_width = aspect_ratio * desired_height

            # Add the image to the elements with the adjusted width and height
        img = Img(image_path, width=desired_width, height=desired_height)
        elements.append(img)

        for enviro in data["info"]:
            if enviro["total"] > 0:
                # Enviro title
                enviro_title = enviro['enviro']
                elements.append(Paragraph(enviro_title, style_title))

                # Body table
                body_data = [["Name", "Quantity", "Price", "Unit", "Total"]]
                for item in enviro["body"]:
                    if item["quantity"] > 0:
                        body_data.append([
                            item["name"],
                            item["quantity"],
                            f"{item['price']:.2f} £",
                            item["unit"],
                            f"{item['total']:.2f} £"
                        ])

                table = create_table(body_data)
                elements.append(table)
                elements.append(Paragraph("<br/><br/>", style_normal))  # Adding space between entries
                elements.append(Paragraph(f"{enviro_title} Total: {enviro['total']:.2f} £", style_right_align))
                elements.append(Paragraph("<br/><br/>", style_normal))  # Adding space between entries

        elements.append(Paragraph(f"Overall Total: {data['total']:.2f} £", style_right_align))

        doc.build(elements)

    def openFile(self):
        print("Openning file")

    def saveFile(self):
        print("Filing saves")
        try:
            self.createJSON()
        except:
            self.show_pop_up_callback("Hi","The error has occured.")
        self.show_pop_up_callback("Hi","The file has been saved.")
    
    def generatePdf(self):
        print("Pdfing generates")
        try:
            # Open file explorer to set the path and name of the file
            file_path = fd.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
                title="Save PDF As"
            )

            # If the user cancels the save dialog, file_path will be empty
            if file_path:
                self.createJSON()
                self.create_receipt(self.jsonified_data, file_path)
                self.show_pop_up_callback("Hi", "The pdf has been generated.")
            else:
                self.show_pop_up_callback("Hi", "The pdf generation was canceled.")

        except Exception as e:
            self.show_pop_up_callback(f"Hi", f"The error has occurred. {e}")

    def modifyJSON(self):
        print("Modyfing data")
        self.show_conf_pop_up_callback(self.configuration_data)

    def initialize(self,master):
        print("initializing navbar")
        frame = ctk.CTkFrame(master=master, height=50,width=1000)
        frame.pack()

        image_path = "assets/pics/logo.png"
        image = Image.open(image_path)

        ctk_image = ctk.CTkImage(light_image=image, dark_image=image)

        logo = ctk.CTkLabel(master=frame, image=ctk_image, text="")
        logo.pack(side="left")

        spacer = ctk.CTkLabel(master=frame, text="", width=700)
        spacer.pack(side="left", expand=True)

        openBtn = ctk.CTkButton(master=frame,text="open", command=self.openFile, width=60)
        openBtn.pack(side="left",padx=2)
        saveBtn = ctk.CTkButton(master=frame,text="save", command=self.saveFile, width=60)
        saveBtn.pack(side="left",padx=2)
        genPdfBtn = ctk.CTkButton(master=frame,text="pdf", command=lambda: self.generatePdf(), width=60)
        genPdfBtn.pack(side="left",padx=2)
        changeDataBtn = ctk.CTkButton(master=frame,text="conf", command=lambda: self.modifyJSON(), width=60)
        changeDataBtn.pack(side="left",padx=2)