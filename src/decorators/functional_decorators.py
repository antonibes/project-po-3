from typing import Callable, List
from statistics import fmean

DisplayFn = Callable[[List[float]], None]


def with_mean_statistics(fn: DisplayFn) -> DisplayFn:
    def wrapper(times: List[float]) -> None:
        if times:
            print(f"Średnia: {fmean(times)}")
        else:
            print("Średnia: brak danych")
        fn(times)
    return wrapper


def with_summary_statistics(fn: DisplayFn) -> DisplayFn:
    def wrapper(times: List[float]) -> None:
        if times:
            print(f"Liczba rekordów: {len(times)}")
            print(f"Suma: {sum(times)}")
            print(f"Min: {min(times)}")
            print(f"Max: {max(times)}")
        else:
            print("Liczba rekordów: 0")
            print("Suma: 0")
            print("Min: brak danych")
            print("Max: brak danych")
        fn(times)
    return wrapper