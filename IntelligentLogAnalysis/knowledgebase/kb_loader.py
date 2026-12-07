import os
import chardet


class KBLoader:

    @staticmethod
    def load(folder):

        documents = []

        for file in os.listdir(folder):

            file_path = os.path.join(folder, file)

            if os.path.isfile(file_path):

                with open(file_path, "rb") as f:
                    raw = f.read()

                encoding = (
                    chardet.detect(raw)["encoding"]
                    or "utf-8"
                )

                text = raw.decode(
                    encoding,
                    errors="ignore"
                )

                documents.append(text)

        return documents