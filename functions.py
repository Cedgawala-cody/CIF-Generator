import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path
from datetime import date
import textwrap
import threading

def generate_CIF(data):
    #get Data
    name = data["name"]
    address = data["address"]
    phone = data["phone"]
    unit = data["unit"]
    notes = data["notes"]
    agent = data["agent"]
    cif_type = data["survey"]
    creation_date = date.today().strftime("%m-%d-%y")

    notes_wrapped = "\n".join(textwrap.wrap(notes, width=30))
    address_wrapped = "\n".join(textwrap.wrap(address, width=60))

    folder_name = "CIF"

    desktop = Path.home() / "Downloads"

    # Search for the folder anywhere under Desktop
    matches = [p for p in desktop.rglob(folder_name) if p.is_dir()]

    if matches:
        output_folder = matches[0]  # Use the first match found
        print(f"Found existing folder: {output_folder}")
    else:
        output_folder = desktop / folder_name
        output_folder.mkdir(parents=True, exist_ok=True)
        print(f"Created folder: {output_folder}")
    
    #Path
    script_dir = os.path.dirname(os.path.abspath(__file__))

    template_path_survey = os.path.join(
        script_dir,
        "CIF_Template-Survey.png"
    )

    template_path_service = os.path.join(
        script_dir,
        "CIF_Template-Service.png"
    )

    template_path_installation = os.path.join(
        script_dir,
        "CIF_Template-Installation.png"
    )

    if cif_type == "Survey":
            img = Image.open(template_path_survey)
            draw = ImageDraw.Draw(img)
            try:
                font = ImageFont.truetype(
                    r"C:\Windows\Fonts\arial.ttf",
                    30
                )
            except:
                font = ImageFont.load_default()
            draw.text(
                (195, 269),
                name,
                fill="black",
                font=font
            )
            draw.text(
                (844, 269),
                creation_date,
                fill="black",
                font=font
            )
            draw.multiline_text(
                    (210, 325),
                    address_wrapped,
                    fill="black",
                    font=font
                )
            draw.text(
                (242, 420),
                phone,
                fill="black",
                font=font
            )
            draw.text(
                (226, 468),
                unit,
                fill="black",
                font=font
            )
            draw.multiline_text(
                    (1147, 348),
                    notes_wrapped,
                    fill="black",
                    font=font
                )
            draw.text(
                (226, 515),
                agent,
                fill="black",
                font=font
            )
            output_file = output_folder / f"CIF-{name}.jpg"
            img.save(output_file)
            print("Saved to:", output_file)
            return output_file

    elif cif_type == "Service":
            img = Image.open(template_path_service)
            draw = ImageDraw.Draw(img)
            try:
                font = ImageFont.truetype(
                    r"C:\Windows\Fonts\arial.ttf",
                    30
                )
            except:
                font = ImageFont.load_default()
            draw.text(
                (195, 269),
                name,
                fill="black",
                font=font
            )
            draw.text(
                (844, 269),
                creation_date,
                fill="black",
                font=font
            )
            draw.multiline_text(
                    (210, 325),
                    address_wrapped,
                    fill="black",
                    font=font
                )
            draw.text(
                (242, 420),
                phone,
                fill="black",
                font=font
            )
            draw.text(
                (226, 468),
                unit,
                fill="black",
                font=font
            )
            draw.multiline_text(
                    (1147, 348),
                    notes_wrapped,
                    fill="black",
                    font=font
                )
            draw.text(
                (226, 515),
                agent,
                fill="black",
                font=font
            )
            output_file = output_folder / f"CIF-{name}.jpg"
            img.save(output_file)
            print("Saved to:", output_file)
            return output_file

    elif cif_type == "Installation":
            img = Image.open(template_path_installation)
            draw = ImageDraw.Draw(img)
            try:
                font = ImageFont.truetype(
                    r"C:\Windows\Fonts\arial.ttf",
                    30
                )
            except:
                font = ImageFont.load_default()
            draw.text(
                (195, 269),
                name,
                fill="black",
                font=font
            )
            draw.text(
                (844, 269),
                creation_date,
                fill="black",
                font=font
            )
            draw.multiline_text(
                    (210, 325),
                    address_wrapped,
                    fill="black",
                    font=font
                )
            draw.text(
                (242, 420),
                phone,
                fill="black",
                font=font
            )
            draw.text(
                (226, 468),
                unit,
                fill="black",
                font=font
            )
            draw.multiline_text(
                    (1147, 348),
                    notes_wrapped,
                    fill="black",
                    font=font
                )
            draw.text(
                (226, 515),
                agent,
                fill="black",
                font=font
            )
            output_file = output_folder / f"CIF-{name}.jpg"
            img.save(output_file)
            print("Saved to:", output_file)
            return output_file


def custom_popup(master, text, data):
    popup = ctk.CTkToplevel(master)
    popup.title("Confirm CIF")
    popup.geometry("600x350")

    popup.attributes("-topmost", True)
    popup.lift()
    popup.focus_force()

    popup.grid_columnconfigure(0, weight=1)
    popup.grid_columnconfigure(1, weight=1)

    label = ctk.CTkLabel(
        popup,
        text=text,
        justify="left",
        wraplength=550
    )
    label.grid(
        row=0,
        column=0,
        columnspan=2,
        padx=20,
        pady=20,
        sticky="w"
    )

    def generation_done(output_file):
        print("Image generation complete!")

        label.configure(
            text=(
                "✅ Image generated successfully!\n\n"
                f"Saved to:\n{output_file}"
            )
        )

        confirm_btn.configure(
            text="Open Image",
            state="normal",
            command=lambda: os.startfile(output_file)
        )

        return_btn.configure(
            text="Close",
            state="normal",
            command=popup.destroy
        )

    def generate_and_finish():
        try:
            output_file = generate_CIF(data)

            popup.after(
                0,
                lambda: generation_done(output_file)
            )

        except Exception as e:
            popup.after(
                0,
                lambda: label.configure(
                    text=f"Error:\n\n{e}"
                )
            )

            print("Error:", e)

            popup.after(
                0,
                lambda: confirm_btn.configure(
                    state="normal",
                    text="Close",
                    command=popup.destroy
                )
            )

    def on_ok():
        print("User clicked Confirm")

        label.configure(
            text="Generating image...\n\nPlease wait..."
        )

        confirm_btn.configure(state="disabled")
        return_btn.configure(state="disabled")

        threading.Thread(
            target=generate_and_finish,
            daemon=True
        ).start()

    def on_return():
        print("User clicked Return")
        popup.destroy()

    confirm_btn = ctk.CTkButton(
        popup,
        text="Confirm",
        command=on_ok
    )
    confirm_btn.grid(
        row=1,
        column=0,
        padx=10,
        pady=20
    )

    return_btn = ctk.CTkButton(
        popup,
        text="Return",
        command=on_return
    )
    return_btn.grid(
        row=1,
        column=1,
        padx=10,
        pady=20
    )

    popup.grab_set()

def on_generate(master, name, address, phone, unit, notes, survey, agent):
    data = {
        "name": name,
        "address": address,
        "phone": phone,
        "unit": unit,
        "notes": notes,
        "survey": survey,
        "agent" : agent
    }

    data_text = (
        f"=== CIF DATA ===\n\n"
        f"Name: {name}\n"
        f"Address: {address}\n"
        f"Phone: {phone}\n"
        f"Unit: {unit}\n"
        f"Notes: {notes}\n"
        f"Survey: {survey}"
    )

    custom_popup(master, data_text, data)