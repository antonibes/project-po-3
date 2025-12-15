from abc import ABC, abstractmethod
from typing import List


class StatisticsLogger(ABC):
    @abstractmethod
    def display_statistics(self) -> None:
        pass

    @abstractmethod
    def get_execution_times(self) -> List[float]:
        pass


class ExecutionTimesBaseStatistics(StatisticsLogger):
    def __init__(self, execution_times: List[float]) -> None:
        self._execution_times = execution_times

    def display_statistics(self) -> None:
        for i, t in enumerate(self._execution_times, start=1):
            print(f"{i}. {t}")

    def get_execution_times(self) -> List[float]:
        return self._execution_times