# Запуск всех заданий

import subprocess
import sys


def run_task(task_file: str, task_name: str):
    print(f"\n--- Запуск: {task_name} ---")
    
    try:
        subprocess.run([sys.executable, task_file], check=True)
        print(f"Завершено: {task_name}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Ошибка в {task_name}: код {e.returncode}")
        return False
    except KeyboardInterrupt:
        print(f"Прервано: {task_name}")
        return False


def main():
    print("\n" + "=" * 50)
    print("ЛАБОРАТОРНАЯ РАБОТА 13")
    print("Concurrency & Parallelism")
    print("=" * 50)
    
    tasks = [
        ("task1_io_bound.py", "Задание 1: I/O-bound"),
        ("task2_cpu_bound.py", "Задание 2: CPU-bound"),
        ("task3_analysis.py", "Задание 3: Анализ"),
        ("task4_race_condition.py", "Задание 4: Race condition"),
        ("task5_performance_table.py", "Задание 5: Таблица"),
    ]
    
    print("\nЗадания:")
    for i, (_, name) in enumerate(tasks, 1):
        print(f"  {i}. {name}")
    
    input("\nНажмите Enter...")
    
    for task_file, task_name in tasks:
        success = run_task(task_file, task_name)
        
        if not success:
            response = input("\nПродолжить? (y/n): ")
            if response.lower() != 'y':
                break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nПрервано")
        sys.exit(0)
