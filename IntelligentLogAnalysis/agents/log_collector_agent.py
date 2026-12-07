import os

class LogCollectorAgent:

    @staticmethod
    def collect(log_folder):

        combined_logs = ""

        for file in os.listdir(log_folder):

            if file.endswith(".log"):

                file_path = os.path.join(
                    log_folder,
                    file
                )

                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as f:

                    combined_logs += f.read()
                    combined_logs += "\n"

        return combined_logs