# Задание 1: I/O-bound задачи - threading vs sequential

import threading
import time
import urllib.request
from typing import List


URLS = [
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/delay/1",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
    "http://httpbin.org/bytes/1024",
]


def download_url(url: str) -> int:
    # Загружает данные по URL
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = response.read()
            return len(data)
    except Exception as e:
        print(f"Ошибка: {e}")
        return 0


def sequential_download(urls: List[str]) -> float:
    print("\nПоследовательная загрузка...")
    start_time = time.perf_counter()
    
    total_bytes = 0
    for url in urls:
        bytes_downloaded = download_url(url)
        total_bytes += bytes_downloaded
    
    elapsed = time.perf_counter() - start_time
    print(f"Загружено: {total_bytes} байт")
    print(f"Время: {elapsed:.2f} сек")
    return elapsed


def threaded_download(urls: List[str], num_threads: int = 10) -> float:
    print(f"\nМногопоточная загрузка ({num_threads} потоков)...")
    start_time = time.perf_counter()
    
    results = []
    threads = []
    
    def worker(url: str):
        result = download_url(url)
        results.append(result)
    
    # Создаем потоки для каждого URL
    for url in urls:
        thread = threading.Thread(target=worker, args=(url,))
        threads.append(thread)
        thread.start()
        
        # Ограничиваем количество одновременных потоков
        if len(threads) >= num_threads:
            for t in threads:
                t.join()
            threads = []
    
    # Ждем завершения оставшихся потоков
    for thread in threads:
        thread.join()
    
    elapsed = time.perf_counter() - start_time
    total_bytes = sum(results)
    print(f"Загружено: {total_bytes} байт")
    print(f"Время: {elapsed:.2f} сек")
    return elapsed


def main():
    print("\n--- Задание 1: I/O-bound ---\n")
    
    seq_time = sequential_download(URLS)
    thread_time = threaded_download(URLS, num_threads=10)
    
    print("\n--- РЕЗУЛЬТАТЫ ---")
    print(f"Последовательная: {seq_time:.2f} сек")
    print(f"Многопоточная:    {thread_time:.2f} сек")
    print(f"Ускорение:        {seq_time/thread_time:.2f}x")


if __name__ == "__main__":
    main()
