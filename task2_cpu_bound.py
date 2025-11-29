# Задание 2: CPU-bound задачи - multiprocessing vs threading

import time
import threading
import multiprocessing
from typing import Callable


def cpu_intensive_task(n: int) -> int:
    # Тяжелая CPU задача - вычисление факториалов
    result = 0
    for i in range(n):
        factorial = 1
        for j in range(1, 100):
            factorial *= j
        result += factorial % 1000000
    return result


def sequential_execution(task_func: Callable, n: int, iterations: int) -> float:
    print("\nПоследовательное выполнение...")
    start_time = time.perf_counter()
    
    results = []
    for _ in range(iterations):
        result = task_func(n)
        results.append(result)
    
    elapsed = time.perf_counter() - start_time
    print(f"Выполнено {iterations} задач")
    print(f"Время: {elapsed:.2f} сек")
    return elapsed


def threaded_execution(task_func: Callable, n: int, num_threads: int) -> float:
    print(f"\nМногопоточное ({num_threads} потоков)...")
    start_time = time.perf_counter()
    
    threads = []
    results = []
    
    def worker():
        result = task_func(n)
        results.append(result)
    
    for _ in range(num_threads):
        thread = threading.Thread(target=worker)
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()
    
    elapsed = time.perf_counter() - start_time
    print(f"Выполнено {num_threads} задач")
    print(f"Время: {elapsed:.2f} сек")
    return elapsed


def multiprocess_execution(task_func: Callable, n: int, num_processes: int) -> float:
    print(f"\nМногопроцессное ({num_processes} процессов)...")
    start_time = time.perf_counter()
    
    # Pool создает отдельные процессы, каждый со своим GIL
    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.map(task_func, [n] * num_processes)
    
    elapsed = time.perf_counter() - start_time
    print(f"Выполнено {num_processes} задач")
    print(f"Время: {elapsed:.2f} сек")
    return elapsed


def main():
    print("\n--- Задание 2: CPU-bound ---\n")
    
    n = 50000
    num_workers = 10
    
    print(f"Параметры: {n} итераций, {num_workers} воркеров")
    
    seq_time = sequential_execution(cpu_intensive_task, n, num_workers)
    thread_time = threaded_execution(cpu_intensive_task, n, num_workers)
    process_time = multiprocess_execution(cpu_intensive_task, n, num_workers)
    
    print("\n--- РЕЗУЛЬТАТЫ ---")
    print(f"Последовательное: {seq_time:.2f} сек")
    print(f"Многопоточное:    {thread_time:.2f} сек ({seq_time/thread_time:.2f}x)")
    print(f"Многопроцессное:  {process_time:.2f} сек ({seq_time/process_time:.2f}x)")
    
    print("\nВЫВОД: Потоки НЕ ускоряют CPU задачи из-за GIL")
    print("       Процессы ускоряют - используйте multiprocessing")


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
