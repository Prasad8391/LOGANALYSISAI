from config import LOG_FOLDER
from config import KB_FOLDER

from knowledgebase.kb_loader import KBLoader
from knowledgebase.vector_store import VectorStore

from agents.log_collector_agent import LogCollectorAgent
from agents.error_classifier_agent import ErrorClassifierAgent
from agents.knowledge_base_agent import KnowledgeBaseAgent
from agents.root_cause_agent import RootCauseAgent
from agents.recommendation_agent import RecommendationAgent

from reports.pdf_report import PDFReport
from reports.excel_report import ExcelReport

print("Loading Knowledge Base...")

documents = KBLoader.load(KB_FOLDER)

VectorStore.add_documents(documents)

print("Collecting Logs...")

logs = LogCollectorAgent.collect(
    LOG_FOLDER
)

print("Classifying Errors...")

classified_errors = (
    ErrorClassifierAgent.classify(logs)
)

print("Searching Knowledge Base...")

kb_context = (
    KnowledgeBaseAgent.search(
        classified_errors
    )
)

print("Performing RCA...")

root_cause = (
    RootCauseAgent.analyze(
        classified_errors,
        kb_context
    )
)

print("Generating Recommendations...")

recommendation = (
    RecommendationAgent.recommend(
        root_cause
    )
)

print("\n")
print("=" * 80)
print("ROOT CAUSE")
print("=" * 80)
print(root_cause)

print("\n")
print("=" * 80)
print("RECOMMENDATION")
print("=" * 80)
print(recommendation)

with open(
        "output/incident_report.txt",
        "w",
        encoding="utf-8"
) as f:

    f.write(
        "ROOT CAUSE ANALYSIS\n\n"
    )
    f.write(root_cause)
    f.write("\n\n")
    f.write(recommendation)

PDFReport.generate(
    "output/incident_report.pdf",
    root_cause,
    recommendation
)

ExcelReport.generate(
    "output/incident_report.xlsx",
    root_cause,
    recommendation
)

print("\nReports generated successfully.")