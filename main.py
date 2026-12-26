# Методы в  main.py сгенерированы ИИ для проверки созданного функционала сервисов . Чистую реализацию см. ранее в коммитах )



import sys
import json
import time
from services.ParsDocs import ParsDocs
from services.Vocabulary import Vocabulary
from services.VectorSpace import VectorSpace
from services.SearchService import SearchService

# Глобальная переменная для хранения сервиса поиска, чтобы не инициализировать его дважды
search_service = None


def initialize_search():
    """Инициализирует все модели и возвращает объект SearchService."""
    global search_service
    if search_service is not None:
        return search_service

    print("⏳ Инициализация моделей (парсинг, словарь, векторизация)...")
    try:
        pars_docs = ParsDocs()()
        vocabulary = Vocabulary(pars_docs)()
        vector_space = VectorSpace(pars_docs, vocabulary)
        vector_space()

        search_service = SearchService(
            vector_space.vocabulary,
            vector_space.idf,
            vector_space.tfidf
        )
        print("✅ Модели готовы.\n")
        return search_service
    except Exception as e:
        print(f"❌ Ошибка инициализации: {e}")
        return None


def run_batch_tests(json_file_path: str = "queries.json"):
    """Функция для пакетного тестирования из JSON."""
    service = initialize_search()
    if not service:
        return

    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            queries_data = json.load(f)
    except FileNotFoundError:
        print(f"❌ Файл {json_file_path} не найден.")
        return
    except json.JSONDecodeError:
        print("❌ Ошибка чтения JSON.")
        return

    total_queries = len(queries_data)
    successful_searches = 0
    failed_searches = 0
    total_time = 0

    print(f"🚀 Начинаем тестирование {total_queries} запросов...\n")
    print("-" * 60)

    for i, item in enumerate(queries_data, 1):
        if isinstance(item, str):
            query_text = item
            expected_book = "Unknown"
        elif isinstance(item, dict):
            query_text = item.get('query') or item.get('text')
            expected_book = item.get('expected_book', 'Unknown')
        else:
            continue

        if not query_text:
            continue

        start_time = time.time()
        try:
            results = service(query_text)
            end_time = time.time()
            duration = end_time - start_time

            total_time += duration
            successful_searches += 1

            status = "✅"
            if expected_book != "Unknown" and results:
                top_3_docs = [res[0] for res in results[:3]]
                hit = any(
                    expected_book.lower() in doc_name.lower() for doc_name in top_3_docs
                )
                status = "✅ HIT" if hit else "⚠️ MISS"

            print(f"[{i}/{total_queries}] {status} | Время: {duration:.4f}s")
            print(f"   Query: \"{query_text[:50]}...\"")

            if results:
                top_doc_name, top_score = results[0]
                print(f"   Top 1: {top_doc_name} (Score: {top_score:.4f})")
            else:
                print(f"   Результатов: 0")

            print("-" * 60)

        except Exception as e:
            failed_searches += 1
            print(
                f"[{i}/{total_queries}] ❌ ERROR | Query: \"{query_text[:30]}...\" -> {e}"
            )

    print("\n" + "=" * 60)
    print("📊 ИТОГОВАЯ СТАТИСТИКА")
    print("=" * 60)
    print(f"Всего запросов:      {total_queries}")
    print(f"Успешных поисков:    {successful_searches}")
    print(f"Ошибок:              {failed_searches}")
    if successful_searches > 0:
        avg_time = total_time / successful_searches
        print(f"Среднее время поиска: {avg_time:.4f} сек.")
    print("=" * 60)

def run_interactive_mode():
    """Обычный интерактивный режим работы поиска."""
    service = initialize_search()
    if not service:
        return

    while True:
        try:
            query = input('\nВведите запрос (или "exit" для выхода): ')
            if query.lower() == 'exit':
                break

            results = service(query)

            print(f'\n🔍 Запрос: "{query}"')
            if results:
                for name, score in results:
                    print(f"  {name}: {score:.4f}")
            else:
                print("  Ничего не найдено")
        except KeyboardInterrupt:
            print("\nВыход из программы.")
            break
        except Exception as e:
            print(f"❌ {e}")


if __name__ == "__main__":
    # Проверяем аргументы командной строки
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        run_batch_tests()
    else:
        run_interactive_mode()