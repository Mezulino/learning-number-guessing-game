import customtkinter as ctk


class App(ctk.CTk):
	def __init__(self):
		super().__init__()

		# System Settings
		ctk.set_appearance_mode("System")
		ctk.set_default_color_theme("green")

		self.geometry("720 x 480")
		self.title("Number Guessing Game")

		# Create container for pages
		self.container = ctk.CTkFrame(self)
		self.container.pack(fill="both", expand=True)

		# Dictionary
		self.frames = {}
		
		for Page in (MainMenu, SettingsPage):
			page = Page(parent=self.container, controller=self)
			self.frames[Page] = page
			page.grid(row=0, column=0, sticky="nsew")

		self.show_frame(MainMenu)

	def show_frame(self, page_class):
		frame = self.frames[page_class]
		frame.tkraise()


class MainMenu(ctk.CTkFrame):
	def __init__(self, parent, controller):
		super().__init__(parent)
		self.controller = controller

		title = ctk.CTkLabel(self, text="Number Guessing Game", font=("Arial", 20))
		title.pack(padx=5, pady=5)

		start_btn = ctk.CTkButton(self, text="Start", command=self.start_game)
		start_btn.pack(padx=5, pady=5)

		settings_btn = ctk.CTkButton(self, text="Settings", command=lambda: controller.show_frame(SettingsPage))
		settings_btn.pack(padx=5, pady=5)

	def start_game(self):
		print("Game started!")


class SettingsPage(ctk.CTkFrame):
	def __init__(self, parent, controller):
		super().__init__(parent)
		self.controller = controller

		label = ctk.CTkLabel(self, text="Settings", font=("Arial", 20))
		label.pack(padx=5, pady=5)

		back_btn = ctk.CTkButton(self, text="Back", command=lambda: controller.show_frame(MainMenu))
		back_btn.pack(padx=5, pady=5)


def run_gui():
	app = App()
	app.mainloop()


# # Adding UI Elements
# title = ctk. CTkLabel(self, text = "Number Guessing Game")
# title.pack(padx = 5, pady = 5)

# # Buttons
# def button_event():
#     print("Button pressed!");

# start = ctk.CTkButton(self, text = "Start", command = start)
# start.place(x = 10, y = 10)


# # Run App
# app.mainloop()
