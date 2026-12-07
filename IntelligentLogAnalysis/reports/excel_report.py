import pandas as pd

class ExcelReport:

    @staticmethod
    def generate(filename,
                 root_cause,
                 recommendations):

        df = pd.DataFrame({
            "Root Cause":[root_cause],
            "Recommendations":[recommendations]
        })

        df.to_excel(
            filename,
            index=False
        )