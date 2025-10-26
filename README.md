# render-mcp-http

A Python-based HTTP server for render using FastAPI.

## Getting Started

### Prerequisites

*   Python 3.7+
*   pip

### Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    ```
2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Running the application

You can run the application using uvicorn:

```bash
uvicorn mcp_server:app --reload
```

The application will be available at `http://127.0.0.1:8000`.
