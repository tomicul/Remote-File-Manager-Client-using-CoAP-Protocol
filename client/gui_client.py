from time import sleep
import tkinter
import tkinter.messagebox
from multiprocessing.util import log_to_stderr

import customtkinter
from general.coap_codes import MethodCodes, MessageTypes, ResponseCodes
from coap_client import CoAPClient
from general.packet_generator import PacketGenerator
from general.thread_generator import ThreadGenerator

customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.client = CoAPClient("127.0.0.1", 5683)

        # file selection variables
        self.current_path = "/"
        self.selected_file = None
        self.main_panel_buttons = []
        self.sidebar_buttons = []

        # configure window
        self.title("Remote Storage")
        self.geometry(f"{1100}x{650}")


        # general configurations
        # grid layout (3 coloane)
        self.grid_columnconfigure(0, weight=0)  # sidebar fix
        self.grid_columnconfigure(1, weight=1)  # main expandabil
        self.grid_columnconfigure(2, weight=0)  # log fix

        # row layout
        self.grid_rowconfigure(0, weight=1)  # main content
        self.grid_rowconfigure(1, weight=0)  # selection bar
        self.grid_rowconfigure(2, weight=0)  # action bar

        # sidebar frame
        self.sidebar_frame = customtkinter.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=2, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)
        self.logo_label = customtkinter.CTkLabel(
            self.sidebar_frame,
            text="Structura fisierelor:",
            font=customtkinter.CTkFont(size=20, weight="bold"),
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        ##################################
        # sidebar frame- left file textbox
        self.file_tree_frame = customtkinter.CTkScrollableFrame(self.sidebar_frame)
        self.file_tree_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        # appearance settings
        self.appearance_mode_label = customtkinter.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = customtkinter.CTkOptionMenu(
            self.sidebar_frame, values=["Light", "Dark", "System"], command=self.change_appearance_mode_event
        )
        self.appearance_mode_optionemenu.grid(row=6, column=0, padx=20, pady=(10, 10))
        self.scaling_label = customtkinter.CTkLabel(self.sidebar_frame, text="UI Scaling:", anchor="w")
        self.scaling_label.grid(row=7, column=0, padx=20, pady=(10, 0))
        self.scaling_optionemenu = customtkinter.CTkOptionMenu(
            self.sidebar_frame, values=["80%", "90%", "100%", "110%", "120%"], command=self.change_scaling_event
        )
        self.scaling_optionemenu.grid(row=8, column=0, padx=20, pady=(10, 20))

        #################################
        # main content frame
        self.center_container = customtkinter.CTkFrame(self, fg_color="transparent")
        self.center_container.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.center_container.grid_rowconfigure(1, weight=1)
        self.center_container.grid_columnconfigure(1, weight=1)

        self.back_button = customtkinter.CTkButton(
            self.center_container,
            text="Back",
            width=40,
            fg_color="gray",
            hover_color="gray40",
            command=self.go_back_path
        )
        self.back_button.grid(row=0, column=0, sticky="w", padx=(0, 5), pady=(0, 0))

        self.path_bar = customtkinter.CTkEntry(
            self.center_container,
            placeholder_text="root > ",
            fg_color="white",
            text_color="gray30",
            border_width=1,
            corner_radius=0
        )
        self.path_bar.grid(row=0, column=1, sticky="ew", pady=(0, 0))
        self.path_bar.insert(0, "root > ")
        self.path_bar.configure(state="readonly")

        self.main_content_frame = customtkinter.CTkScrollableFrame(
            self.center_container,
            corner_radius=0,
            fg_color="white",
            border_width=2,
            scrollbar_button_color="gray",
            label_text=""
        )
        self.main_content_frame.grid(row=1, column=0, columnspan=2, sticky="nsew")
        self.main_content_frame.grid_columnconfigure(0, weight=1)
        self.main_content_frame.grid_columnconfigure(1, weight=0)

        #################################
        # down frame- choice selection
        self.selection_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        self.selection_frame.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

        self.selection_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # first column- MOVE, DELETE buttons
        self.action_var = tkinter.StringVar(value="MOVE")

        self.action_label = customtkinter.CTkLabel(
            self.selection_frame, text="Acțiune:", font=customtkinter.CTkFont(size=14, weight="bold")
        )
        self.action_label.grid(row=0, column=0, padx=10, pady=(70, 2), sticky="w")

        self.move_radio = customtkinter.CTkRadioButton(
            self.selection_frame, text="MOVE", variable=self.action_var, value="MOVE",
            command=self.action_selection_event
        )
        self.move_radio.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")
        self.delete_radio = customtkinter.CTkRadioButton(
            self.selection_frame, text="DELETE", variable=self.action_var, value="DELETE",
            command=self.action_selection_event
        )
        self.delete_radio.grid(row=2, column=0, padx=10, pady=(0, 5), sticky="w")

        self.download_radio = customtkinter.CTkRadioButton(
            self.selection_frame, text="DOWNLOAD", variable=self.action_var, value="DOWNLOAD",
            command=self.action_selection_event
        )
        self.download_radio.grid(row=3, column=0, padx=10, pady=(0, 5), sticky="w")

        self.upload_radio = customtkinter.CTkRadioButton(
            self.selection_frame, text="UPLOAD", variable=self.action_var, value="UPLOAD",
            command=self.action_selection_event
        )
        self.upload_radio.grid(row=4, column=0, padx=10, pady=(0, 5), sticky="w")

        self.create_radio = customtkinter.CTkRadioButton(
            self.selection_frame, text="CREATE FOLDER", variable = self.action_var, value="CREATE",
            command=self.action_selection_event
        )
        self.create_radio.grid(row=5, column=0, padx=10, pady=(0, 5), sticky="w")

        # second column- CON, NON buttons
        self.transmission_var = tkinter.StringVar(value="CON")
        self.transmission_label = customtkinter.CTkLabel(
            self.selection_frame, text="Tip Transmisie:", font=customtkinter.CTkFont(size=14, weight="bold")
        )
        self.transmission_label.grid(row=0, column=1, padx=10, pady=(70, 2), sticky="w")

        self.con_radio = customtkinter.CTkRadioButton(
            self.selection_frame, text="CON (Confirmable)", variable=self.transmission_var, value="CON"
        )
        self.con_radio.grid(row=1, column=1, padx=10, pady=(0, 5), sticky="w")
        self.non_radio = customtkinter.CTkRadioButton(
            self.selection_frame, text="NON (Non-confirmable)", variable=self.transmission_var, value="NON"
        )
        self.non_radio.grid(row=2, column=1, padx=10, pady=(0, 5), sticky="w")

        # down frame- entry + button
        self.selected_file_entry = customtkinter.CTkEntry(self, text_color="gray30", fg_color="#F0F0F0")
        self.selected_file_entry.grid(row=4, column=1, columnspan=2, padx=(20, 0), pady=(10, 2), sticky="nsew")
        self.selected_file_entry.insert(0, "Niciun fisier selectat")
        self.selected_file_entry.configure(state="readonly")

        self.entry = customtkinter.CTkEntry(self, placeholder_text="Introduceti noua locatie:")
        self.entry.grid(row=5, column=1, columnspan=2, padx=(20, 0), pady=(2, 20), sticky="nsew")

        self.main_button_1 = customtkinter.CTkButton(
            master=self, fg_color="transparent", border_width=2, text_color=("gray10", "#DCE4EE"), text="Send",
            command=self.send_button_click
        )
        self.main_button_1.grid(row=5, column=3, padx=(20, 20), pady=(10, 20), sticky="nsew")

        #################################
        # right frame- server frame
        self.server_frame = customtkinter.CTkFrame(self)
        self.server_frame.grid(row=0, column=3, rowspan=4, padx=(20, 20), pady=(20, 0), sticky="nsew")
        self.server_frame.grid_columnconfigure(0, weight=1)
        self.server_frame.grid_rowconfigure(1, weight=1)
        self.server_label = customtkinter.CTkLabel(
            self.server_frame, text="Raspunsuri server:", font=customtkinter.CTkFont(size=20, weight="bold")
        )
        self.server_label.grid(row=0, column=0, padx=20, pady=(10, 10))

        # right frame- server textbox
        self.server_textbox = customtkinter.CTkTextbox(self.server_frame, width=250, fg_color="transparent")
        self.server_textbox.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self.server_textbox.configure(state="disabled")  # disabled textbox for no writing by user allowed

        # default values
        self.appearance_mode_optionemenu.set("Light")
        self.scaling_optionemenu.set("100%")
        self.con_radio.configure(state="disabled")
        self.non_radio.configure(state="disabled")

        # after placing everything, load initial resources
        self.after(100, self.load_sidebar)

    ##################################
    # sidebar functions
    def load_sidebar(self):
        self.log_to_server("__Incarcare resurse__")

        packet = PacketGenerator.GET(path="/")
        ThreadGenerator.create_thread_and_start(self.client.general_request, packet, 'sidebar')

    def populate_sidebar(self, resource_list: list):
        self.log_to_server("Resurse incarcate cu succes")
        # delete everything before
        for widget in self.file_tree_frame.winfo_children():
            widget.destroy()

        # label for root
        root_label = customtkinter.CTkLabel(self.file_tree_frame, text="/root", anchor="w",
                                            font=customtkinter.CTkFont(weight="bold"))
        root_label.grid(row=0, column=0, padx=5, pady=2, sticky="ew")

        # add resources as buttons
        for i, item in enumerate(resource_list):
            path = item
            button = customtkinter.CTkButton(
                self.file_tree_frame,
                text=f"|-- {item}",
                anchor="w",
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray70", "gray30"),
                height=24
            )
            button.configure(command=lambda p=path, b=button: self.on_sidebar_select(p, b))
            button.grid(row=i + 1, column=0, padx=5, pady=2, sticky="ew")
            self.sidebar_buttons.append(button)

    def on_sidebar_select(self, p, b):
        self.current_path = p
        for btn in self.sidebar_buttons:
            btn.configure(fg_color="transparent")  # reset every button bg
        # highlight selected button
        b.configure(fg_color=("gray75", "gray25"))

        self.update_selection_display(p)
        self.selected_file = p

        is_file = "." in p.split('/')[-1]

        if is_file:
            self.selected_file = p
            self.update_selection_display(p)

            # update main path bar
            self.path_bar.configure(state="normal")
            self.path_bar.delete(0, "end")
            displayed_path = f"root > {p.strip('/').replace('/', '> ')}"

            self.path_bar.insert(0, displayed_path)
            self.path_bar.configure(state="readonly")

            if self.isPicture(p):
                self.show_file_preview("Preview indisponibil- imagine")
                return

            packet = PacketGenerator.GET(path=p)
            ThreadGenerator.create_thread_and_start(self.client.general_request, packet, 'file_content')

        else:
            # deschidem folderul
            self.load_main_panel_content(p)

    ##################################
    # main panel functions

    def load_main_panel_content(self, path):
        self.log_to_server(f"Deschid {path}")

        # update main path bar
        self.current_path = path
        self.path_bar.configure(state="normal")
        self.path_bar.delete(0, "end")
        displayed_path = f"root > {path.strip('/').replace('/', '> ')}"
        if path == "/":
            displayed_path = f"root > "

        self.path_bar.insert(0, displayed_path)
        self.path_bar.configure(state="readonly")

        if self.isPicture(path):
            self.show_file_preview("Preview indisponibil- imagine")
            return

        packet = PacketGenerator.GET(path=path)
        ThreadGenerator.create_thread_and_start(self.client.general_request, packet, 'main_panel')

    def clear_main_panel(self):
        for widget in self.main_content_frame.winfo_children():
            widget.destroy()

    def populate_main_panel(self, items):
        self.clear_main_panel()
        self.main_panel_buttons = []

        for i, item in enumerate(items):
            # file or folder
            is_file = "." in item.split('/')[-1]
            icon = "📄" if is_file else "📁"
            name = item.split('/')[-1]
            if not name:
                name = item

            # button with icon and name
            btn = customtkinter.CTkButton(
                self.main_content_frame,
                text=f"  {icon}  {name}",
                anchor="w",
                fg_color="transparent",
                text_color="black",
                hover_color="#E0E0E0",
                height=30,
                corner_radius=0,
                command=lambda p=item, b=None: self.on_single_main_item_click(p, b)
            )
            btn.configure(command=lambda p=item, b=btn: self.on_single_main_item_click(p, b))
            # bind double click action to every button
            btn.bind('<Double-Button-1>', lambda event, p=item, b=btn, f=is_file: self.on_double_main_item_click(p, b, f))
            btn.grid(row=i, column=0, sticky="ew", padx=0, pady=0)
            self.main_panel_buttons.append(btn)

    def on_single_main_item_click(self, path, btn_widget):
        self.selected_file = path

        # update colors for buttons
        for b in self.main_panel_buttons:
            b.configure(fg_color="transparent")
        btn_widget.configure(fg_color="#D6EAF8")

        # update selected file textbox
        self.update_selection_display(path)

    def on_double_main_item_click(self, path, btn_widget, is_file):
        self.current_path = path
        if is_file:
            self.log_to_server(f"Selectat: {path}")

            for b in self.main_panel_buttons:
                b.configure(fg_color="transparent")

            btn_widget.configure(fg_color="#D6EAF8")

            if self.action_var.get() == "DELETE":
                self.entry.delete(0, "end")
                self.entry.insert(0, path)

            self.log_to_server(f"Previzualizare: {path}")
            # update main path bar
            self.path_bar.configure(state="normal")
            self.path_bar.delete(0, "end")
            displayed_path = f"root > {path.strip('/').replace('/', '> ')}"
            if path == "/":
                displayed_path = f"root > "

            self.path_bar.insert(0, displayed_path)
            self.path_bar.configure(state="readonly")

            if self.isPicture(path):
                self.show_file_preview("Preview indisponibil- imagine")
                return

            packet = PacketGenerator.GET(path=path)
            ThreadGenerator.create_thread_and_start(self.client.general_request, packet, 'file_content')

        else:
            # nu previzualizez, intru in folder
            self.load_main_panel_content(path)

    def show_file_preview(self, content):
        self.clear_main_panel()

        title_lbl = customtkinter.CTkLabel(
            self.main_content_frame,
            text="Previzualizare fisier:",
            font=customtkinter.CTkFont(size=14, weight="bold"),
            anchor="w",
            text_color="gray30"
        )
        title_lbl.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 5))

        preview_box = customtkinter.CTkTextbox(
            self.main_content_frame,
            width=400,
            height=300,
            corner_radius=5,
            fg_color="#FDFDFD",
            text_color="black",
            border_width=1,
            border_color="gray70",
            font=customtkinter.CTkFont(family="Courier", size=13),
            wrap="word"
        )
        preview_box.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        preview_box.insert("0.0", content)

        preview_box.configure(state="disabled")

    def send_button_click(self):
        action = self.action_var.get()
        destination_path = self.entry.get()

        msg_type = MessageTypes.CON if self.transmission_var.get() == "CON" else MessageTypes.NON

        update_sidebar = False

        match (action):
            case "MOVE":
                if not self.selected_file:
                    self.log_to_server("EROARE: Selectati un fisier!")
                    return

                if not destination_path:
                    self.log_to_server("EROARE: Nu ati ales destinatia!")
                    return
                
                if len(self.selected_file.split('/')) <= 2 or destination_path.split('/')[1].__eq__(''):
                    update_sidebar = True

                self.log_to_server(f"MOVE de la {self.selected_file} la {destination_path}")
                packet = PacketGenerator.MOVE(self.selected_file, destination_path)

            case "DELETE":
                if not self.selected_file:
                    self.log_to_server("EROARE: Selectati un fisier!")
                    return
                
                if len(self.selected_file.split('/')) <= 2:
                    update_sidebar = True

                self.log_to_server(f"DELETE de la {self.selected_file}")
                packet = PacketGenerator.DELETE(self.selected_file, msg_type)

            case "DOWNLOAD":
                if not self.selected_file:
                    self.log_to_server("EROARE: Selectati un fisier!")
                    return

                self.log_to_server(f"DOWNLOAD la {self.selected_file}")
                packet = PacketGenerator.DOWNLOAD(self.selected_file)
                ThreadGenerator.create_thread_and_start(self.client.general_request, packet, 'download_file')

            case "UPLOAD":
                if not destination_path:
                    self.log_to_server("EROARE: Nu ati ales destinatia!")
                    return
                
                if destination_path.__eq__('/'):
                    update_sidebar = True

                self.log_to_server(f"UPLOAD la un fisier")
                packet = PacketGenerator.UPLOAD(destination_path)

            case "CREATE":
                if not destination_path:
                    self.log_to_server("Eroare: Nu ati dat un path pentru noul folder!")
                    return
                
                if len(destination_path.split('/')) <= 2:
                    update_sidebar = True
                
                self.log_to_server(f"Creare folder")
                packet = PacketGenerator.CREATE(destination_path)

        ThreadGenerator.create_thread_and_start(self.client.general_request, packet, '')
        
        if (update_sidebar == True):
            sleep(0.1)
            packet = PacketGenerator.GET('/')
            ThreadGenerator.create_thread_and_start(self.client.general_request, packet, 'sidebar')

    def log_to_server(self, message):
        self.server_textbox.configure(state="normal")
        self.server_textbox.insert("end", f"{message}\n")
        self.server_textbox.see("end")
        self.server_textbox.configure(state="disabled")

    def isPicture(self, path):
        image_extensions = ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.tiff', '.webp']
        return any(path.lower().endswith(extensie) for extensie in image_extensions)

    def go_back_path(self):
        if self.current_path == "/" or self.current_path == "":
            self.log_to_server("Esti deja in root.")
            return

        # calculez path parinte
        parts = [p for p in self.current_path.split('/') if p]

        if not parts:
            new_path = "/"
        else:
            parts.pop()  # pop la folderul curent
            new_path = "/" + "/".join(parts)  # refac calea cu celelalte

        self.log_to_server(f"M-am intors la {new_path}")

        self.load_main_panel_content(new_path)
        self.update_selection_display(new_path)

    def update_selection_display(self, text):
        self.selected_file_entry.configure(state="normal")
        self.selected_file_entry.delete(0, "end")
        self.selected_file_entry.insert(0, text)
        self.selected_file_entry.configure(state="disabled")

    # extras
    def change_appearance_mode_event(self, new_appearance_mode: str):
        customtkinter.set_appearance_mode(new_appearance_mode)

    def change_scaling_event(self, new_scaling: str):
        new_scaling_float = int(new_scaling.replace("%", "")) / 100
        customtkinter.set_widget_scaling(new_scaling_float)

    def action_selection_event(self):
        selected_action = self.action_var.get()

        if selected_action != "DELETE":
            self.transmission_var.set("")
            self.con_radio.configure(state="disabled")
            self.non_radio.configure(state="disabled")
        else:
            self.con_radio.configure(state="normal")
            self.non_radio.configure(state="normal")
            self.transmission_var.set("CON")

    def save_file(self, content):
        if not content:
            self.log_to_server("EROARE: Continutul fisierului este gol.")
            return
        file_name = self.selected_file.split("/")[-1] if self.selected_file.split else "download.txt"
        file_path = tkinter.filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile=file_name,
            title="Salvati fisierul",
            filetypes=[("All Files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, "w") as file:
                    file.write(content)
                self.log_to_server(f"Succes, fisier salvat la {file_path}")
            except Exception as e:
                self.log_to_server(f"Eroare la download: {e}")
        else:
            self.log_to_server("Eroare la download")


    def handle_response(self, sender, event: str):
        match (event):
            case 'file_content':
                self.show_file_preview(sender)

            case 'sidebar':
                self.populate_sidebar(sender)

            case 'main_panel':
                self.populate_main_panel(sender)

            case 'log':
                self.log_to_server(sender)
                # raspunsuri posibile de la server care ar arata o schimbare in interfata
                if isinstance(sender, str) and ("Succes" in sender or "Stearsa" in sender or "Mutata" in sender):
                    self.load_main_panel_content(self.current_path)

            case 'download_file':
                self.save_file(sender)

