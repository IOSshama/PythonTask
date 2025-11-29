# Лабораторная №13 - Параллелизм в Python

## Запуск

Запустить все задания:
```bash
python run_all_tasks.py
```

Запустить отдельное задание:
```bash
python task1_io_bound.py        # I/O задачи
python task2_cpu_bound.py       # CPU задачи
python task3_analysis.py        # Анализ
python task4_race_condition.py  # Race condition
python task5_performance_table.py  # Таблица
```

## Что изучается

- **Threading** - для I/O задач (сеть, файлы)
- **Multiprocessing** - для CPU задач (вычисления)
- **GIL** - почему threading не ускоряет CPU задачи
- **Lock** - защита от race conditions

## Структура

- task1 - Сравнение threading vs sequential для I/O
- task2 - Сравнение multiprocessing vs threading для CPU
- task3 - Когда что использовать
- task4 - Демонстрация race condition
- task5 - Сводная таблица результатов

