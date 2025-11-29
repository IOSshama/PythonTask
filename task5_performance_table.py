# Задание 5: Таблица производительности

import time
import threading
import multiprocessing
import urllib.request


class PerformanceTracker:
    def __init__(self):
        self.results = []
    
    def add_result(self, task_type: str, approach: str, time_sec: float, 
                   workers: int = 1, description: str = ""):
        self.results.append({
            "task_type": task_type,
            "approach": approach,
            "time_sec": time_sec,
            "workers": workers,
            "description": description
        })
    
    def print_table(self):
        print("\n--- ТАБЛИЦА ПРОИЗВОДИТЕЛЬНОСТИ ---")
        
        header = f"{'Тип':<15} | {'Подход':<20} | {'Время':<10} | {'Воркеры':<8} | {'Описание':<20}"
        print(header)
        print("-" * 90)
        
        for r in self.results:
            row = f"{r['task_type']:<15} | {r['approach']:<20} | {r['time_sec']:>9.2f}s | {r['workers']:>8} | {r['description']:<20}"
            print(row)
    
    def print_analysis(self):
        print("\n--- АНАЛИЗ ---")
        
        io_results = [r for r in self.results if "I/O" in r["task_type"]]
        cpu_results = [r for r in self.results if "CPU" in r["task_type"]]
        
        if io_results:
            print("\nI/O-bound:")
            seq = next((r for r in io_results if r["approach"] == "Sequential"), None)
            threaded = next((r for r in io_results if r["approach"] == "Threading"), None)
            
            if seq and threaded:
                speedup = seq["time_sec"] / threaded["time_sec"]
                print(f"   Threading ускорение: {speedup:.2f}x")
        
        if cpu_results:
            print("\nCPU-bound:")
            seq = next((r for r in cpu_results if r["approach"] == "Sequential"), None)
            threaded = next((r for r in cpu_results if r["approach"] == "Threading"), None)
            multiproc = next((r for r in cpu_results if r["approach"] == "Multiprocessing"), None)
            
            if seq and threaded:
                speedup_thread = seq["time_sec"] / threaded["time_sec"]
                print(f"   Threading: {speedup_thread:.2f}x (GIL мешает)")
            
            if seq and multiproc:
                speedup_proc = seq["time_sec"] / multiproc["time_sec"]
                print(f"   Multiprocessing: {speedup_proc:.2f}x")


def test_io_bound(tracker):
    print("\nТест I/O-bound...")
    
    urls = ["http://httpbin.org/delay/1"] * 5
    
    # Последовательная загрузка
    start = time.perf_counter()
    for url in urls:
        try:
            urllib.request.urlopen(url, timeout=10).read()
        except:
            pass
    seq_time = time.perf_counter() - start
    tracker.add_result("I/O-bound", "Sequential", seq_time, 1, "Загрузка URL")
    
    # Многопоточная загрузка
    start = time.perf_counter()
    threads = []
    for url in urls:
        def worker(u):
            try:
                urllib.request.urlopen(u, timeout=10).read()
            except:
                pass
        t = threading.Thread(target=worker, args=(url,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    thread_time = time.perf_counter() - start
    tracker.add_result("I/O-bound", "Threading", thread_time, 5, "Загрузка URL")


# Функция должна быть вне test_cpu_bound для multiprocessing
def _cpu_task_for_test(n):
    result = 0
    for i in range(n):
        result += sum(range(100))
    return result


def test_cpu_bound(tracker):
    print("Тест CPU-bound...")
    
    n = 100000
    workers = 4
    
    start = time.perf_counter()
    for _ in range(workers):
        _cpu_task_for_test(n)
    seq_time = time.perf_counter() - start
    tracker.add_result("CPU-bound", "Sequential", seq_time, 1, "Вычисления")
    
    start = time.perf_counter()
    threads = []
    for _ in range(workers):
        t = threading.Thread(target=_cpu_task_for_test, args=(n,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    thread_time = time.perf_counter() - start
    tracker.add_result("CPU-bound", "Threading", thread_time, workers, "Вычисления")
    
    start = time.perf_counter()
    with multiprocessing.Pool(workers) as pool:
        pool.map(_cpu_task_for_test, [n] * workers)
    proc_time = time.perf_counter() - start
    tracker.add_result("CPU-bound", "Multiprocessing", proc_time, workers, "Вычисления")


def test_race_condition(tracker):
    print("Тест race condition...")
    
    counter = [0]
    lock = threading.Lock()
    
    def increment_unsafe():
        for _ in range(10000):
            counter[0] += 1
    
    def increment_safe():
        for _ in range(10000):
            with lock:
                counter[0] += 1
    
    workers = 5
    
    counter[0] = 0
    start = time.perf_counter()
    threads = [threading.Thread(target=increment_unsafe) for _ in range(workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    time_without = time.perf_counter() - start
    tracker.add_result("Race Condition", "Without Lock", time_without, workers, "Счетчик")
    
    counter[0] = 0
    start = time.perf_counter()
    threads = [threading.Thread(target=increment_safe) for _ in range(workers)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    time_with = time.perf_counter() - start
    tracker.add_result("Race Condition", "With Lock", time_with, workers, "Счетчик")


def main():
    print("\n--- Задание 5: Таблица ---")
    print("Собираем данные...")
    
    tracker = PerformanceTracker()
    
    try:
        test_io_bound(tracker)
    except Exception as e:
        print(f"Ошибка I/O: {e}")
    
    try:
        test_cpu_bound(tracker)
    except Exception as e:
        print(f"Ошибка CPU: {e}")
    
    try:
        test_race_condition(tracker)
    except Exception as e:
        print(f"Ошибка Race: {e}")
    
    tracker.print_table()
    tracker.print_analysis()
    
    print("\n--- ВЫВОДЫ ---")
    print("Threading - для I/O-bound")
    print("Multiprocessing - для CPU-bound")
    print("Lock - для безопасности общих данных")


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
