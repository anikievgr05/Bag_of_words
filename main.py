import os
from pprint import pprint

from dotenv import load_dotenv

from services.CreateVectorService import CreateVectorService
from services.GetDocumentsService import GetDocumentsService
from services.IDFService import IDFService
from services.NormalizeTextService import NormalizeTextService
from services.CreateDictionaryService import CreateDictionaryService
from services.TFService import TFService
from services.TFIDFService import TFIDFService

load_dotenv()

path = os.getenv("DOC_PATH", "")

if path == "":
    print("No path provided")
    exit(0)

# Загрузка документов
DocS = GetDocumentsService(path)
docs = DocS()

print('Документы')
pprint(docs)

# Нормализация
normS = NormalizeTextService(docs)
texts = normS()

print('Текст документов')
pprint(texts)

# Составление словаря
createDictionary = CreateDictionaryService(texts)
words = createDictionary()

print("Слова документов")
pprint(words)

# Создаем BoW-векторы для документов
createVector = CreateVectorService(words, texts)
bow_vectors = createVector()

print('BoW вектора')
# pprint(bow_vectors)

# TF
tfCreate = TFService(texts, bow_vectors)
tf_vectors = tfCreate()

print("Результат TF")
# pprint(tf_vectors)

# IDF (принимаем BoW-векторы, а не TF)
idfCreate = IDFService(bow_vectors)
idf_vector = idfCreate()

print("Результат IDF")
pprint(idf_vector)

# TF-IDF (перемножаем TF и IDF)
tfidfCreate = TFIDFService(tf_vectors, idf_vector)
tfidf_vectors = tfidfCreate()

print("Результат TF-IDF")
pprint(tfidf_vectors)