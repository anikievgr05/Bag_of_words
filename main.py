from services.ParsDocs import ParsDocs
from services.Vocabulary import Vocabulary
from services.VectorSpace import VectorSpace
from services.SearchService import SearchService


try:
    parsDocs = ParsDocs()()
    vocabulary = Vocabulary(parsDocs)()

    vectorSpace = VectorSpace(parsDocs, vocabulary)
    vectorSpace()

    search = SearchService(vectorSpace.vocabulary, vectorSpace.idf, vectorSpace.tfidf)

    query = input('Введите запрос: ')
    results = search(query)

    print(f'\n🔍 Запрос: "{query}"')
    if results:
        for name, score in results:
            print(f"  {name}: {score:.4f}")
    else:
        print("  Ничего не найдено")
except Exception as e:
    print(f"❌ {e}")
