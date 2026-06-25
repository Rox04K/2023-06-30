import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDSquadra(self):
        opzioni = self._model.getTeams()

        opzioniDD = list(map(lambda x: ft.dropdown.Option(x), opzioni))
        self._view._ddSquadra.options = opzioniDD

    def handleCreaGrafo(self,e):
        squadra = self._view._ddSquadra.value
        if squadra == "":
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f'ATTENZIONE! SELEZIONARE UNA SQUADRA!', color='red'))
            self._view.update_page()
            return

        self._view.txt_result.controls.clear()
        self._model.creaGrafo(squadra)
        self._view.txt_result.controls.append(ft.Text(f'Grafo creato:', color='green'))

        nodi, archi = self._model.getInfo()
        self._view.txt_result.controls.append(ft.Text(f'#Vertici: {nodi}'))
        self._view.txt_result.controls.append(ft.Text(f'#Archi: {archi}'))

        self._fillDDYear()
        self._view.update_page()

    def _fillDDYear(self):
        opzioni = self._model.getYears()

        opzioniDD = list(map(lambda x: ft.dropdown.Option(x), opzioni))
        self._view._ddAnno.options = opzioniDD

    def handleDettagli(self, e):
        anno = self._view._ddAnno.value
        if anno == "":
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f'ATTENZIONE! SELEZIONARE UN ANNO!', color='red'))
            self._view.update_page()
            return

        self._view.txt_result.controls.append(ft.Text())
        best = self._model.getArchiPesati(anno)
        self._view.txt_result.controls.append(ft.Text(f'Dettagli per l\'anno scelto'))
        for b in best:
            self._view.txt_result.controls.append(ft.Text(f'{b[0]} <-> anno: {b[1]}; peso: {b[2]['weight']}'))

        self._view.update_page()

    def handleCerca(self):
        pass