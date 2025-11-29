# Задание 4: Race Condition

import threading
import time


counter = 0
counter_lock = threading.Lock()


def increment_without_lock(iterations: int):
    global counter
    for _ in range(iterations):
        # Эти 3 операции не атомарны - возникает race condition
        temp = counter
        # Микрозадержка чтобы другие потоки успели прочитать старое значение
        time.sleep(0.00001)
        temp += 1
        counter = temp


def increment_with_lock(iterations: int):
    global counter
    for _ in range(iterations):
        # Lock гарантирует что только один поток работает с counter
        with counter_lock:
            temp = counter
            temp += 1
            counter = temp


def test_race_condition(num_threads: int, iterations_per_thread: int):
    global counter
    
    print("\n--- ТЕСТ 1: БЕЗ блокировки ---")
    
    counter = 0
    threads = []
    start_time = time.perf_counter()
    
    for _ in range(num_threads):
        thread = threading.Thread(target=increment_without_lock, args=(iterations_per_thread,))
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()
    
    elapsed = time.perf_counter() - start_time
    expected = num_threads * iterations_per_thread
    actual = counter
    
    print(f"Потоков: {num_threads}")
    print(f"Итераций: {iterations_per_thread}")
    print(f"Ожидалось: {expected}")
    print(f"Получено: {actual}")
    print(f"Потеряно: {expected - actual}")
    print(f"Время: {elapsed:.4f} сек")
    
    if actual != expected:
        print("RACE CONDITION! Результат неправильный")


def test_with_lock(num_threads: int, iterations_per_thread: int):
    global counter
    
    print("\n--- ТЕСТ 2: С блокировкой ---")
    
    counter = 0
    threads = []
    start_time = time.perf_counter()
    
    for _ in range(num_threads):
        thread = threading.Thread(target=increment_with_lock, args=(iterations_per_thread,))
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()
    
    elapsed = time.perf_counter() - start_time
    expected = num_threads * iterations_per_thread
    actual = counter
    
    print(f"Потоков: {num_threads}")
    print(f"Итераций: {iterations_per_thread}")
    print(f"Ожидалось: {expected}")
    print(f"Получено: {actual}")
    print(f"Время: {elapsed:.4f} сек")
    
    if actual == expected:
        print("Результат правильный - Lock работает")




def main():
    print("\n--- Задание 4: Race Condition ---")
    
    num_threads = 5
    iterations_per_thread = 1000  # Уменьшено из-за задержки
    
    test_race_condition(num_threads, iterations_per_thread)
    test_with_lock(num_threads, iterations_per_thread)


if __name__ == "__main__":
    main()
