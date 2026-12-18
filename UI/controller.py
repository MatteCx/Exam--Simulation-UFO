import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def populate_dd_year(self):
        """ Metodo per popolare i dropdown """
        # TODO
        years = self._model.get_years()
        for year in years:
            self._view.dd_year.options.append(ft.DropdownOption(key = year, text = year))

    def populate_dd_shape(self, e):
        year = self._view.dd_year.value
        shapes = self._model.get_shapes(year)
        for shape in shapes:
            self._view.dd_year.options.append(ft.DropdownOption(key = shape, text = shape))

    def handle_graph(self, e):
        """ Handler per gestire creazione del grafo """
        # TODO
        year = self._view.dd_year.value
        shapes = self._view.dd_shape.value
        self._model.build_graph(year, shapes)



    def handle_path(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del cammino """
        # TODO
