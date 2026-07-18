#practice with @wraps in python

from functools import wraps
from typing import Callable, Any
import time

def get_time(func: Callable) -> Callable:
    """Gets the time of the given function. """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        """Wrapper docstring"""

        start_time: float = time.perf_counter()
        result: Any = func(*args, **kwargs)
        end_time: float = time.perf_counter()
        print(f'Ran {func.__name__} in {end_time - start_time: .2f} seconds')

        return result
    return wrapper


@get_time
def expensive_function() -> None:
    """expensive_function() docstring"""
    time.sleep(2)
    print("Done !")

def main() -> None:
    print(expensive_function.__name__)
    print(expensive_function.__doc__)
    print(expensive_function.__annotations__)
    #expensive_function()

if __name__ == '__main__':
    main()

"""
u will get the info of the decorator that we created like the below outpot
wrapper
Wrapper docstring
{'return': typing.Any}

when we use the wrap decorator it return the relavent kinda same output it will be very easy to debug 
expensive_function
expensive_function() docstring
{'return': None}

"""