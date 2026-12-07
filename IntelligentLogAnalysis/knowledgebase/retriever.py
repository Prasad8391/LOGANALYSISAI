from knowledgebase.vector_store import collection

class Retriever:

    @staticmethod
    def retrieve(query):

        result = collection.query(
            query_texts=[query],
            n_results=3
        )

        if result["documents"]:
            return "\n".join(
                result["documents"][0]
            )

        return ""