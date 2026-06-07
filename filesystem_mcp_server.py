import json
import time
from pathlib import Path

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


# =========================================================
# Load Configuration
# =========================================================

CONFIG_FILE = "config.json"

with open(CONFIG_FILE, "r") as f:
    CONFIG = json.load(f)

RESUME_FOLDER = CONFIG["resume_folder"]
JOB_FOLDER = CONFIG["job_folder"]


# =========================================================
# Resume Watcher
# =========================================================

class ResumeWatcher(FileSystemEventHandler):

    def on_created(self, event):

        if not event.is_directory:

            print(
                f"\n[WATCHER] New Resume Added: "
                f"{event.src_path}"
            )


# =========================================================
# MCP Resource Functions
# =========================================================

def list_resumes():

    files = list(
        Path(RESUME_FOLDER).rglob("*.txt")
    )

    return [str(file) for file in files]


def read_resume(file_path):

    file = Path(file_path)

    if not file.exists():

        raise FileNotFoundError(
            f"Resume not found: {file_path}"
        )

    return file.read_text(
        encoding="utf-8"
    )


def list_jobs():

    files = list(
        Path(JOB_FOLDER).glob("*.txt")
    )

    return [str(file) for file in files]


def read_job_description(file_path):

    file = Path(file_path)

    if not file.exists():

        raise FileNotFoundError(
            f"Job description not found: {file_path}"
        )

    return file.read_text(
        encoding="utf-8"
    )


def batch_process(folder=None):

    folder = folder or RESUME_FOLDER

    files = list(
        Path(folder).rglob("*.txt")
    )

    results = []

    for file in files:

        try:

            content = file.read_text(
                encoding="utf-8"
            )

            results.append(
                {
                    "file": file.name,
                    "status": "processed",
                    "characters": len(content)
                }
            )

        except Exception as e:

            results.append(
                {
                    "file": file.name,
                    "status": "failed",
                    "error": str(e)
                }
            )

    return {
        "processed_count": len(results),
        "results": results
    }


def watch_directory(folder=None):

    folder = folder or RESUME_FOLDER

    observer = Observer()

    observer.schedule(
        ResumeWatcher(),
        folder,
        recursive=True
    )

    observer.start()

    print(
        f"\nWatching directory: {folder}"
    )

    return {
        "status": "watching",
        "folder": folder
    }


def list_resources():

    return {
        "resources": [
            {
                "name": "list_resumes",
                "description":
                    "List all resume files"
            },
            {
                "name": "read_resume",
                "description":
                    "Read resume content"
            },
            {
                "name": "list_jobs",
                "description":
                    "List job descriptions"
            },
            {
                "name": "read_job_description",
                "description":
                    "Read job description"
            },
            {
                "name": "batch_process",
                "description":
                    "Process resumes in bulk"
            },
            {
                "name": "watch_directory",
                "description":
                    "Watch resume directory"
            }
        ]
    }


# =========================================================
# MCP Server
# =========================================================

class MCPServer:

    def __init__(self):

        self.resources = {

            "list_resumes":
                list_resumes,

            "read_resume":
                read_resume,

            "list_jobs":
                list_jobs,

            "read_job_description":
                read_job_description,

            "batch_process":
                batch_process,

            "watch_directory":
                watch_directory,

            "list_resources":
                list_resources
        }

    def handle_request(self, request):

        try:

            method = request.get("method")
            params = request.get("params", {})
            request_id = request.get("id")

            if method not in self.resources:

                return {
                    "jsonrpc": "2.0",
                    "error": {
                        "code": -32601,
                        "message":
                            f"Method not found: {method}"
                    },
                    "id": request_id
                }

            result = self.resources[method](
                **params
            )

            return {
                "jsonrpc": "2.0",
                "result": result,
                "id": request_id
            }

        except Exception as e:

            return {
                "jsonrpc": "2.0",
                "error": {
                    "code": -32000,
                    "message": str(e)
                },
                "id": request.get("id")
            }


# =========================================================
# Singleton Server Instance
# =========================================================

server = MCPServer()


# =========================================================
# Local Testing
# =========================================================

if __name__ == "__main__":

    print("\n===== MCP SERVER TEST =====")

    response = server.handle_request(
        {
            "jsonrpc": "2.0",
            "method": "list_resources",
            "params": {},
            "id": 1
        }
    )

    print(
        json.dumps(
            response,
            indent=2
        )
    )

    print("\nServer Ready...")