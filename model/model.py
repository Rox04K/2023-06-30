import itertools

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._grafo = nx.Graph()

    def getTeams(self):
        return DAO.getAllTeams()

    def creaGrafo(self, squadra):
        # Come prima cosa bisogna pulire il grafo per poterlo ricreare senza dati vecchi
        self._grafo.clear()
        self._IDMap = {}

        # Poi bisogna prendere i nodi e aggiungerli sia al grafo che all'id map
        nodi = DAO.getNodi(squadra)
        self._grafo.add_nodes_from(nodi)

        archi = DAO.getArchi(squadra)
        tuttiArchi = itertools.combinations(nodi, 2)
        for a in tuttiArchi:
            chiave = f'{a[0]}-{a[1]}'
            if chiave in archi:
                self._grafo.add_edge(a[0], a[1], weight=archi[chiave])
            else:
                self._grafo.add_edge(a[0], a[1], weight=0)

    def getYears(self):
        return sorted(self._grafo.nodes())

    def getInfo(self):
        return len(self._grafo.nodes()), len(self._grafo.edges())

    def getArchiPesati(self, nodo):
        archi_ordinati = []
        vicini = self._grafo.neighbors(nodo)
        for n in vicini:
            archi_ordinati.append((nodo, n, self._grafo[nodo][n]['weight']))

        archi_ordinati.sort(key=lambda x: x[2], reverse=True)

        return archi_ordinati

