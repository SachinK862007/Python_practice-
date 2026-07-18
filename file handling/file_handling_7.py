# the parctice consept of  iterator and iterable 

from typing import Iterable, Iterator, Generator

people: list[str] = ['Bob', 'James', 'Luigi']
people_iter: Iterator[str] = iter(people)

print(next(people_iter))
print(next(people_iter))
print(next(people_iter))
print()


def say_hello(names: Iterable[str]) -> None: 
    for n in names:
        print(f"Hello, {n} !")

say_hello(['Bob', 'James', 'Luigi'])