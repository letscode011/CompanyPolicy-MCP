from fastmcp import FastMCP
import json

mcp = FastMCP("Company Document server")

DOCUMENTS_DB = {
    "hr_policy.txt": "HR POLICY: Remote work is permitted up to 3 days a week. Core hours are 10 AM to 4 PM.",
    "q3_finance.txt": "FINANCE REPORT Q3: Revenue grew by 14%. Total infrastructure spend was $450,000.",
    "it_support.txt": "IT SUPPORT: For password resets, hardware issues, laptop battery drain, power consumption,contact tech-support@company.com or use the portal."
}

@mcp.tool
def search_documents(query: str) -> str:
    """Searches internal company documents for a keyword and returns matching documents URLs."""
    results = []
    for filename, content in DOCUMENTS_DB.items():
        if query.lower() in content.lower() or query.lower() in filename.lower():
            results.append(f"company://docs/{filename}")

    if not results:
        return "No documents found matching the query."
    
    return f"Found the following documents:Have the client read these URIs: {', '.join(results)}"


@mcp.resource("company://docs/{filename}")
def get_document(filename: str) -> str:
    """Retrieves the content of a document given its filename."""
    content = DOCUMENTS_DB.get(filename)
    if content:
        return content
    else:
        return f"Error: Document {filename} not found."
    
if __name__ == "__main__":
    mcp.run(transport = "stdio")