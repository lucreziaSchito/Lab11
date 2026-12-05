import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.dizionario_stazioni = {}  #mapping
        self.lista_stazioni = []
        self.lista_tratte = []


    def get_stazioni(self):
        if len(self.lista_stazioni) == 0:
            self.lista_stazioni = DAO.read_all_stations()

        for stazione in self.lista_stazioni:
            self.dizionario_stazioni[stazione.id] = stazione

        return self.lista_stazioni

    def get_tratte(self):
        if len(self.lista_tratte) == 0:
            self.lista_tratte = DAO.read_all_route(self.dizionario_stazioni)
        return self.lista_tratte


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        if len(self.lista_tratte) == 0:
            self.get_stazioni()
            self.get_tratte()

        for tratta in self.lista_tratte:
            if tratta.anno <= year:
                self.G.add_edge(tratta.stazione1, tratta.stazione2)
        return self.G

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        lista_stazioni_considerate = []
        for node in self.G.nodes():
            lista_stazioni_considerate.append(node)
        return sorted(lista_stazioni_considerate, key = lambda node: node.id)
        # restituisco le stazioni d'interesse ordinate per id crescente

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        set_vicini = set()
        for vicino in self.G.neighbors(node):
            set_vicini.add(vicino)
        count = len(set_vicini)
        return count

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        if self.G is None:
            return 0
        return nx.number_connected_components(self.G) # funzione di nx che mi restituisce il numero di componenti connesse del grafo

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO

        # METODO NETWORKX : DFS
        a = self.get_reachable_dfs_tree(start)

        # METODO RICORSIVO
        b = self.get_reachable_recursive(start)

        return b


    def get_reachable_dfs_tree(self, start):
        if start not in self.G:
            return []

        albero = nx.dfs_tree(self.G, start)
        stazioni = list(albero.nodes())
        stazioni.remove(start)
        return stazioni

    def get_reachable_recursive(self,start):
        if start not in self.G:
            return []

        visitati = set()  # Insieme che uso per tener traccia dei nodi già visitati
        elenco_nodi = []  # Lista di nodi nell'ordine in cui vengono visitati durante la DFS

        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        # parte la ricorsione sul nodo sorgente
        ricorsione(start)

        if start in elenco_nodi:
            elenco_nodi.remove(start)

        return elenco_nodi