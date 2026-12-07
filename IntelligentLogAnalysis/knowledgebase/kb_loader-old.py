import os

class KBLoader:

    @staticmethod
    def load(folder):

        documents = []

        for file in os.listdir(folder):

            file_path = os.path.join(folder, file)

            if os.path.isfile(file_path):

                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as f:

                    documents.append(f.read())

        return documents