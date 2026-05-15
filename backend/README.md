# AI Startup OS - Backend

A modular, production-ready FastAPI backend designed to serve the AI Startup OS frontend. It processes unstructured inputs into structured tasks using LLMs, and manages actions, tasks, and metrics.

## Setup Instructions

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment:**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp .env.example .env
   ```

5. **Run the server:**
   ```bash
   uvicorn main:app --reload
   ```

6. **Test the API:**
   Navigate to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser to view the interactive Swagger API documentation.

## Next Steps for Development
- Connect a real PostgreSQL database by modifying `database.py`.
- Add authentication middleware.
- Expand the LLM prompt in `services/extraction.py` for your specific use-cases.
