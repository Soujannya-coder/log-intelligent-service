import uuid
import time
from typing import Dict

# Simulated DB (replace with Redis / DB)
JOB_STORE: Dict[str, dict] = {}


async def create_rca_job_service(request):
    job_id = str(uuid.uuid4())

    JOB_STORE[job_id] = {
        "status": "pending",
        "request": request,
        "result": None,
        "error": None,
    }

    # Trigger async processing
    process_rca_job_async(job_id)

    return job_id


def process_rca_job_async(job_id: str):
    """
    In production → push to Kafka / Celery / background worker
    """
    import threading
    thread = threading.Thread(target=_run_rca_pipeline, args=(job_id,))
    thread.start()


def _run_rca_pipeline(job_id: str):
    try:
        JOB_STORE[job_id]["status"] = "running"

        request = JOB_STORE[job_id]["request"]

        # 🔍 STEP 1: Fetch logs (simulate)
        logs = fetch_logs(request)

        # 📊 STEP 2: Fetch metrics (simulate)
        metrics = fetch_metrics(request)

        # 🧠 STEP 3: Run LLM RCA (mock)
        result = run_llm_rca(logs, metrics)

        JOB_STORE[job_id]["status"] = "completed"
        JOB_STORE[job_id]["result"] = result

    except Exception as e:
        JOB_STORE[job_id]["status"] = "failed"
        JOB_STORE[job_id]["error"] = str(e)


# ----------------------------
# MOCK IMPLEMENTATIONS
# ----------------------------

def fetch_logs(request):
    return [
        "ERROR 500 in payment-service",
        "Timeout connecting to DB"
    ]


def fetch_metrics(request):
    return {
        "cpu": "90%",
        "memory": "80%"
    }


def run_llm_rca(logs, metrics):
    # Replace with OpenAI / Ollama / LangChain
    return {
        "root_cause": "Database connection saturation",
        "confidence_score": 0.87,
        "suggested_fix": "Increase DB pool size or optimize queries",
        "supporting_evidence": logs,
    }


def get_job_service(job_id: str):
    return JOB_STORE.get(job_id)