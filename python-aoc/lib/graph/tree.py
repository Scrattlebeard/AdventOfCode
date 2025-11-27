"""Tree data structure"""

from abc import ABC, abstractmethod
from typing import TypeVar, Generic, List, Iterator, Optional

T = TypeVar('T')


class Tree(ABC, Generic[T]):
    """Abstract tree node"""

    def __init__(self, contents: T):
        self.contents = contents
        self._children: List['Tree[T]'] = []
        self.parent: Optional['Tree[T]'] = None

    @property
    def children(self) -> List['Tree[T]']:
        """Get children of this node"""
        return self._children

    @abstractmethod
    def is_leaf(self) -> bool:
        """Check if this is a leaf node"""
        pass

    def nodes(self) -> Iterator['Tree[T]']:
        """Iterate over all nodes in the tree"""
        yield self
        for child in self._children:
            yield from child.nodes()

    def add_child(self, child: 'Tree[T]') -> None:
        """Add a child to this node"""
        self._children.append(child)
        child.parent = self


class Root(Tree[T]):
    """Root node of a tree"""

    def __init__(self, contents: T, children: Optional[List[Tree[T]]] = None):
        super().__init__(contents)
        if children:
            for child in children:
                self.add_child(child)

    def is_leaf(self) -> bool:
        """Root is not a leaf if it has children"""
        return len(self._children) == 0


class Node(Tree[T]):
    """Internal node of a tree"""

    def __init__(
        self,
        contents: T,
        children: Optional[List[Tree[T]]] = None,
        parent: Optional[Tree[T]] = None
    ):
        super().__init__(contents)
        self.parent = parent
        if children:
            for child in children:
                self.add_child(child)

    def is_leaf(self) -> bool:
        """Internal node is not a leaf if it has children"""
        return len(self._children) == 0


class Leaf(Tree[T]):
    """Leaf node of a tree"""

    def __init__(self, contents: T, parent: Optional[Tree[T]] = None):
        super().__init__(contents)
        self.parent = parent

    def is_leaf(self) -> bool:
        """Leaf is always a leaf"""
        return True

    def add_child(self, child: Tree[T]) -> None:
        """Cannot add children to a leaf"""
        raise ValueError("Cannot add children to a leaf node")
