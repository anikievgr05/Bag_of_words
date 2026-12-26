import os
from pprint import pprint
from dotenv import load_dotenv

from services.ParsDocs import ParsDocs
from services.Vocabulary import Vocabulary
from services.VectorSpace import VectorSpace


try:
    parsDocs = ParsDocs()()
    vocabulary = Vocabulary(parsDocs)()
    vectorSpace = VectorSpace(parsDocs)()
except Exception as e:
    print(f"❌ {e}")