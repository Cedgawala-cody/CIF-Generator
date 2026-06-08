import customtkinter as window
from widgets import Frame, Label, Entry, RadioButton, Button
from functions import on_generate

window.set_appearance_mode("dark")

class App(window.CTk):
    def __init__(self, fg_color = None, **kwargs):
        super().__init__(fg_color, **kwargs)

    
        self.geometry("270x380")
        self.title("CIF Generator")

        frame = Frame(self)
        frame.pack(fill="both", expand=True)

        title = Label(frame,
                    text="CIF Generator",
                    font=("Arial", 24, "bold")
                    )
        title.grid(row=0, column=0, columnspan=2, pady=20, padx=20)

        name_label = Label(frame, text="Customer Name:")
        name_label.grid(row=1, column=0, sticky="w", padx=5, pady=2)

        name_entry = Entry(frame)
        name_entry.grid(row=1, column=1, padx=5, pady=2)

        address_label = Label(frame, text="Customer Address:")
        address_label.grid(row=2, column=0, sticky="w", padx=5, pady=2)

        address_entry = Entry(frame)
        address_entry.grid(row=2, column=1, padx=5, pady=2)

        phone_label = Label(frame, text="Phone Number:")
        phone_label.grid(row=3, column=0, sticky="w", padx=5, pady=2)

        phone_entry = Entry(frame)
        phone_entry.grid(row=3, column=1, padx=5, pady=2)

        unit_label = Label(frame, text="Unit :")
        unit_label.grid(row=4, column=0, sticky="w", padx=5, pady=2)

        unit_entry = Entry(frame)
        unit_entry.grid(row=4, column=1, padx=5, pady=2)

        notes_label = Label(frame, text="Notes :")
        notes_label.grid(row=5, column=0, sticky="w", padx=5, pady=2)

        notes_entry = Entry(frame)
        notes_entry.grid(row=5, column=1, sticky="w", padx=10, pady=2)
        
        agent_label = Label(frame, text="Agent Name :")
        agent_label.grid(row=6, column=0, sticky="w", padx=5, pady=2)

        agent_entry = Entry(frame)
        agent_entry.grid(row=6, column=1, sticky="w", padx=10, pady=2)

        self.survey_var = window.StringVar()

        RadioButton(
            frame,
            text="Service",
            variable=self.survey_var,
            value="Service"
        ).grid(row=7, column=1, sticky="w")

        RadioButton(
            frame,
            text="Installation",
            variable=self.survey_var,
            value="Installation"
        ).grid(row=8, column=1, sticky="w")

        RadioButton(
            frame,
            text="Survey",
            variable=self.survey_var,
            value="Survey"
        ).grid(row=9, column=1, sticky="w")

        gen_button = Button(
            frame,
            text="Generate",
            command=lambda: on_generate(
                self,
                name_entry.get(),
                address_entry.get(),
                phone_entry.get(),
                unit_entry.get(),
                notes_entry.get(),
                self.survey_var.get(),
                agent_entry.get()
            )
        )
        gen_button.grid(row=10, column=0, columnspan=2, pady=5)
        


app = App()
app.mainloop()