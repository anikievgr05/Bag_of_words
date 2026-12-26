class CreateTF_IDFAction():
    def __init__(self, tf_vectors, idf_vector):
        self.tf_vectors = tf_vectors
        self.idf_vector = idf_vector

    def __call__(self):
        tfidf_vectors = {}

        for name, tf_vec in self.tf_vectors.items():

            tfidf_vec = tf_vec * self.idf_vector
            tfidf_vectors[name] = tfidf_vec

        return tfidf_vectors