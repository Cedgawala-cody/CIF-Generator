
import customtkinter as ctk


class Label(ctk.CTkLabel):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class Button(ctk.CTkButton):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class Entry(ctk.CTkEntry):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class Frame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class CheckBox(ctk.CTkCheckBox):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class Switch(ctk.CTkSwitch):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class RadioButton(ctk.CTkRadioButton):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class Slider(ctk.CTkSlider):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class ProgressBar(ctk.CTkProgressBar):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class ComboBox(ctk.CTkComboBox):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class OptionMenu(ctk.CTkOptionMenu):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class TextBox(ctk.CTkTextbox):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class ScrollableFrame(ctk.CTkScrollableFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class TabView(ctk.CTkTabview):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)


class SegmentedButton(ctk.CTkSegmentedButton):
    def __init__(self, master, **kwargs):
        super().__init__(master=master, **kwargs)