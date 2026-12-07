from knowledgebase.retriever import Retriever

class KnowledgeBaseAgent:

    @staticmethod
    def search(classified_errors):

        return Retriever.retrieve(
            classified_errors
        )