uv init CURD-EH-Test

cd CURD-EH-Test

uv add fastapi[standard]
       OR 
uv add fastapi && uv add uvicorn

CODE in main.py for API

uv run uvicorn main:app --reload  (for activley reload browser responce)

For Pytest:
uv add pytest
 uv run pytest tests/ -v              # Verbose output
  uv run pytest tests/ --cov=main      # With coverage