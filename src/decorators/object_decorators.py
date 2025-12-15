from typing import List
from statistics import fmean
from src.logger import StatisticsLogger


class StatisticsLoggerDecorator(StatisticsLogger):
    def __init__(self, wrapped: StatisticsLogger) -> None:
        self._wrapped = wrapped

    def get_execution_times(self) -> List[float]:
        return self._wrapped.get_execution_times()

    def display_statistics(self) -> None:
        self._wrapped.display_statistics()


class WithMeanStatisticsLogger(StatisticsLoggerDecorator):
    def display_statistics(self) -> None:
        times = self.get_execution_times()
        if times:
            print(f"Średnia: {fmean(times)}")
        else:
            print("Średnia: brak danych")
        super().display_statistics()


class WithSummaryStatisticsLogger(StatisticsLoggerDecorator):
    def display_statistics(self) -> None:
        times = self.get_execution_times()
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
        super().display_statistics()