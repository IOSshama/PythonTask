# Задание 3: Анализ - когда что использовать

def analyze_scenarios():
    scenarios = [
        {
            "id": 1,
            "description": "Скачать 100 изображений с разных сайтов",
            "solution": "threading",
            "explanation": "I/O-bound задача с ожиданием сети"
        },
        {
            "id": 2,
            "description": "Обработать 1 млн записей с вычислением хешей",
            "solution": "multiprocessing",
            "explanation": "CPU-bound задача, нужны вычисления"
        },
        {
            "id": 3,
            "description": "Веб-сервер с 10000 одновременных соединений",
            "solution": "asyncio",
            "explanation": "Много I/O соединений, минимум ресурсов"
        },
        {
            "id": 4,
            "description": "Рендеринг 3D-сцены на всех ядрах",
            "solution": "multiprocessing",
            "explanation": "CPU-bound, максимум производительности"
        },
        {
            "id": 5,
            "description": "Чтение данных из 50 API",
            "solution": "asyncio или threading",
            "explanation": "I/O-bound, asyncio эффективнее"
        },
        {
            "id": 6,
            "description": "Обработка видео: фильтры к каждому кадру",
            "solution": "multiprocessing",
            "explanation": "CPU-интенсивная обработка"
        },
        {
            "id": 7,
            "description": "Отправка 1000 email",
            "solution": "asyncio",
            "explanation": "Много I/O операций"
        },
        {
            "id": 8,
            "description": "Перемножение больших матриц",
            "solution": "multiprocessing",
            "explanation": "Тяжелые CPU вычисления"
        }
    ]
    
    print("\n--- Задание 3: Анализ ---\n")
    
    print("Справка:")
    print("  threading       - I/O-bound задачи")
    print("  multiprocessing - CPU-bound задачи")
    print("  asyncio         - много I/O соединений")
    
    for s in scenarios:
        print(f"\n{s['id']}. {s['description']}")
        print(f"   Решение: {s['solution']}")
        print(f"   Причина: {s['explanation']}")
    
    print("\n--- ПРАВИЛА ---")
    print("""
1. I/O-bound (сеть, диск):
   - Мало операций (< 100): threading
   - Много операций (> 1000): asyncio

2. CPU-bound (вычисления):
   - Всегда multiprocessing
   - Threading НЕ поможет из-за GIL
    """)


def main():
    analyze_scenarios()


if __name__ == "__main__":
    main()
