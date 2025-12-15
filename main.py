from src.logger import ExecutionTimesBaseStatistics
from src.decorators.object_decorators import (
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger,
)

from src.decorators.functional_decorators import (
    with_mean_statistics,
    with_summary_statistics
)


def display_times(times):
    for i, t in enumerate(times, start=1):
        print(f"{i}. {t}")


def main():
    times = [0.31, 0.29, 0.33, 0.30]

    print("=== Obiektowo: brak dekoratorów ===")
    base = ExecutionTimesBaseStatistics(times)
    base.display_statistics()

    print("\n=== Obiektowo: mean ===")
    mean_logger = WithMeanStatisticsLogger(base)
    mean_logger.display_statistics()

    print("\n=== Obiektowo: summary ===")
    summary_logger = WithSummaryStatisticsLogger(base)
    summary_logger.display_statistics()

    print("\n=== Obiektowo: summary + mean ===")
    stacked_logger = WithMeanStatisticsLogger(
        WithSummaryStatisticsLogger(base)
    )
    stacked_logger.display_statistics()

    print("\n=== Funkcyjnie: summary + mean ===")
    decorated = with_mean_statistics(
        with_summary_statistics(display_times)
    )
    decorated(times)

    print("\n=== Funkcyjnie: składnia @ ===")

    @with_mean_statistics
    @with_summary_statistics
    def display(ts):
        display_times(ts)

    display(times)


if __name__ == "__main__":
    main()