from abc import ABC
from math import floor
from typing import Callable, TypeVar, Generic

T = TypeVar('T')
R = TypeVar('R')


class Optional(Generic[T], ABC):
    pass


class Just(Optional[T]):
    value: T
    
    def __init__(self, value: T):
        self.value = value

        
class Nothing(Optional[T]):
    pass


def fmap(f: Callable[[T], R], o: Optional[T]) -> Optional[R]:
    if isinstance(o, Just):
        return Just(f(o.value))
    else:
        return Nothing()


class QuadruplyLinkedNode(Generic[T]):
    next: 'QuadruplyLinkedNode | None'
    prev: 'QuadruplyLinkedNode | None'
    next_2: 'QuadruplyLinkedNode | None'
    prev_2: 'QuadruplyLinkedNode | None'
    value: T

    def __init__(self, value: T):
        self.value = value


class QuadruplyLinkedList(Generic[T]):
    snaking_factor: int
    first: QuadruplyLinkedNode[T] | None
    last: QuadruplyLinkedNode[T] | None
    _count: int

    def __init__(self, snaking_factor: int = 5):
        self.snaking_factor = snaking_factor
        self.first = None
        self.last = None
        self._count = 0

    def append(self, element: T):
        node = QuadruplyLinkedNode(element)
        if self.last is None:
            self.first = self.last = node
            return
            
        self.last.next = node
        node.prev = self.last
        self.last = node


    def prepend(self):pass

    def remove(self):pass

    def count(self): 
        return self._count
    
    def insert(self): pass

    def reverse(self): pass

    def _get_node(self, index: int):
        if (not (0 <= index < self._count)):
            return Nothing()

        node = self.first
        for _ in range(index):
            node = node.next

        return node

    def _prev_snake_index(self, index: int):
        offset = index % (2 * self.snaking_factor)
        base = index - offset

        if offset < self.snaking_factor:
            return base - offset - 1
        else:
            return base + 2 * self.snaking_factor - offset - 1

    def _next_snake_index(self, index: int):
        offset = index % (2 * self.snaking_factor)
        base = index - offset

        if offset < self.snaking_factor:
            return base + 2 * self.snaking_factor - offset - 1
        else:
            return base + 4 * self.snaking_factor - offset - 1
            

if __name__ == '__main__':
    lst = QuadruplyLinkedList()
    for i in range(0, 40):
        print(
            i,
            lst._prev_snake_index(i),
            lst._next_snake_index(i),
        )