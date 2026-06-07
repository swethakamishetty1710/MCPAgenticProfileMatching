from filesystem_mcp_server import server
from mcp_client import MCPClient

client = MCPClient(server)

print("\nResources")
print(
    client.call(
        "list_resources"
    )
)

print("\nResumes")
print(
    client.call(
        "list_resumes"
    )
)

print("\nJobs")
print(
    client.call(
        "list_jobs"
    )
)

print("\nBatch Processing")
print(
    client.call(
        "batch_process"
    )
)