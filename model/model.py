from database.dao import DAO

class Model:
    def __init__(self):
        self._index = None
        self._graph = None
        self.edges = None
        self.nodes = None


    def get_years(self):
        return DAO.get_years()

    def get_shapes(self, year):
        return DAO.get_shapes(year)

    def build_graph(self, year, shape):
        self._graph.clear()

        self.nodes = DAO.get_nodes()
        self.edges = DAO.get_edges()

        self._graph.add_nodes_from(self.nodes)
        for edge in self.edges:
            self._graph.add_edge(edge[0], edge[1], weight=edge[2])

        for node in self.nodes:
            self._index[node.id] = node

        weights = DAO.get_weights(year, shape)
