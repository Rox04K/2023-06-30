import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Esame del 30/06/2023"
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._page.bgcolor = "#ebf4f4"
        self._page.window_height = 800
        page.window_center()
        self._controller = None
        # graphical elements
        self._title = None
        self._txt_name = None
        self._txt_result = None

    def load_interface(self):
        # title
        self._title = ft.Text("Esame del 30/06/2023", color="blue", size=24)
        self._page.controls.append(self._title)

        self._ddSquadra = ft.Dropdown(label="Squadra", hint_text="Squadra")
        self._controller.fillDDSquadra()

        self._ddAnno = ft.Dropdown(label="Anno", hint_text="Anno")
        self._btnCreaGrafo = ft.ElevatedButton(text="Crea Grafo", on_click=self._controller.handleCreaGrafo)

        cont1 = ft.Container(self._ddSquadra, width=250)
        cont2 = ft.Container(self._ddAnno, width=250)
        row1 = ft.Row([cont1,cont2, self._btnCreaGrafo], alignment=ft.MainAxisAlignment.CENTER,
                      vertical_alignment=ft.CrossAxisAlignment.END)

        self._btnDettagli = ft.ElevatedButton(text="Dettagli",
                                           on_click=self._controller.handleDettagli)
        row2 = ft.Row([ft.Container(self._btnDettagli, width=250)
                       ], alignment=ft.MainAxisAlignment.CENTER)


        self._txtInK = ft.TextField(label="Tifosi")
        self._btnCerca = ft.ElevatedButton(text="Simula Tifosi",
                                           on_click=self._controller.handleCerca,
                                           disabled=True)
        row3 = ft.Row([ft.Container(self._txtInK, width=250), ft.Container(self._btnCerca, width=250)], alignment=ft.MainAxisAlignment.CENTER)

        self._page.controls.append(row1)
        self._page.controls.append(row2)
        self._page.controls.append(row3)
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(self.txt_result)
        self._page.update()

    def set_controller(self, controller):
        self._controller = controller

    def update_page(self):
        self._page.update()