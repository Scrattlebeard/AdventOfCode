"""Graph data structures and algorithms"""

from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Set, Dict, Callable, Optional, List, Tuple
from dataclasses import dataclass
import heapq
from collections import defaultdict

T = TypeVar('T')


@dataclass(frozen=True)
class Edge(Generic[T]):
    """An edge in a graph"""
    from_node: T
    to_node: T
    cost: int = 1


class IGraph(ABC, Generic[T]):
    """Interface for graph implementations"""

    @abstractmethod
    def get_nodes(self) -> Set[T]:
        """Get all nodes in the graph"""
        pass

    @abstractmethod
    def get_connections_from(self, node: T) -> Set[T]:
        """Get all nodes connected from this node"""
        pass

    @abstractmethod
    def get_connections_with_cost_from(self, node: T) -> Set[Tuple[T, int]]:
        """Get all connections with their costs from this node"""
        pass

    def shortest_distance_from_to(
        self,
        start: T,
        end: T
    ) -> Optional[int]:
        """Find shortest distance between two nodes using Dijkstra's algorithm"""
        distances = self._dijkstra(start)
        return distances.get(end)

    def shortest_distance_from_to_where(
        self,
        start: T,
        predicate: Callable[[T], bool]
    ) -> Optional[int]:
        """Find shortest distance to any node matching the predicate"""
        distances = self._dijkstra(start)

        min_distance = None
        for node, distance in distances.items():
            if predicate(node) and distance is not None:
                if min_distance is None or distance < min_distance:
                    min_distance = distance

        return min_distance

    def _dijkstra(self, start: T) -> Dict[T, Optional[int]]:
        """Run Dijkstra's algorithm from a start node"""
        distances: Dict[T, Optional[int]] = {node: None for node in self.get_nodes()}
        distances[start] = 0

        # Priority queue: (distance, node)
        pq: List[Tuple[int, T]] = [(0, start)]
        visited: Set[T] = set()

        while pq:
            current_dist, current = heapq.heappop(pq)

            if current in visited:
                continue

            visited.add(current)

            for neighbor, cost in self.get_connections_with_cost_from(current):
                if neighbor in visited:
                    continue

                new_dist = current_dist + cost
                old_dist = distances.get(neighbor)

                if old_dist is None or new_dist < old_dist:
                    distances[neighbor] = new_dist
                    heapq.heappush(pq, (new_dist, neighbor))

        return distances

    def compute_distances(self) -> Dict[T, Dict[T, Optional[int]]]:
        """Compute all pairs shortest paths"""
        result = {}
        for node in self.get_nodes():
            result[node] = self._dijkstra(node)
        return result


class Graph(IGraph[T]):
    """Weighted graph implementation"""

    def __init__(
        self,
        node_function: Optional[Callable[[], Set[T]]] = None,
        edge_function: Optional[Callable[[T], Set[Tuple[T, int]]]] = None,
        connections: Optional[Dict[T, List[Tuple[T, int]]]] = None
    ):
        """
        Create a graph either from functions or a connection map

        Args:
            node_function: Function that returns all nodes
            edge_function: Function that returns edges from a node as (neighbor, cost) pairs
            connections: Dict mapping nodes to lists of (neighbor, cost) pairs
        """
        if connections is not None:
            self._nodes = set(connections.keys())
            self._connections = {k: set(v) for k, v in connections.items()}
        elif node_function and edge_function:
            self._node_function = node_function
            self._edge_function = edge_function
            self._nodes = node_function()
            self._connections = {node: edge_function(node) for node in self._nodes}
        else:
            raise ValueError("Must provide either connections or both node_function and edge_function")

    def get_nodes(self) -> Set[T]:
        """Get all nodes in the graph"""
        return self._nodes

    def get_connections_from(self, node: T) -> Set[T]:
        """Get all nodes connected from this node"""
        return {neighbor for neighbor, _ in self._connections.get(node, set())}

    def get_connections_with_cost_from(self, node: T) -> Set[Tuple[T, int]]:
        """Get all connections with their costs from this node"""
        return self._connections.get(node, set())


class UnitValueGraph(IGraph[T]):
    """Graph where all edges have weight 1"""

    def __init__(
        self,
        node_function: Optional[Callable[[], Set[T]]] = None,
        edge_function: Optional[Callable[[T], Set[T]]] = None,
        connections: Optional[Dict[T, Set[T]]] = None
    ):
        """
        Create a unit-weight graph

        Args:
            node_function: Function that returns all nodes
            edge_function: Function that returns neighbors from a node
            connections: Dict mapping nodes to sets of neighbors
        """
        if connections is not None:
            self._nodes = set(connections.keys())
            self._connections = connections
        elif node_function and edge_function:
            self._node_function = node_function
            self._edge_function = edge_function
            self._nodes = node_function()
            self._connections = {node: edge_function(node) for node in self._nodes}
        else:
            raise ValueError("Must provide either connections or both node_function and edge_function")

    def get_nodes(self) -> Set[T]:
        """Get all nodes in the graph"""
        return self._nodes

    def get_connections_from(self, node: T) -> Set[T]:
        """Get all nodes connected from this node"""
        return self._connections.get(node, set())

    def get_connections_with_cost_from(self, node: T) -> Set[Tuple[T, int]]:
        """Get all connections with their costs (always 1) from this node"""
        return {(neighbor, 1) for neighbor in self._connections.get(node, set())}


def build_graph_from_edges(edges: List[Edge[T]]) -> IGraph[T]:
    """Build a graph from a list of edges"""
    connections: Dict[T, List[Tuple[T, int]]] = defaultdict(list)
    nodes = set()

    for edge in edges:
        nodes.add(edge.from_node)
        nodes.add(edge.to_node)
        connections[edge.from_node].append((edge.to_node, edge.cost))

    # Ensure all nodes have an entry
    for node in nodes:
        if node not in connections:
            connections[node] = []

    return Graph(connections=dict(connections))
