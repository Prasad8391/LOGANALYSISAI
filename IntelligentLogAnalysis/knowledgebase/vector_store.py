import chromadb

client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_or_create_collection(
    name="incident_kb"
)

class VectorStore:

    @staticmethod
    def add_documents(documents):

        existing_count = collection.count()

        for idx, doc in enumerate(documents):

            collection.add(
                ids=[str(existing_count + idx)],
                documents=[doc]
            )