from fastapi import FastAPI

app = FastAPI(title="FastAPI CURD-EH Test World")

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/todo")
def read_todo():
    my_todo_list = [
        {"id": 1, "task": "Buy groceries", "completed": False},
        {"id": 2, "task": "Read a book", "completed": True},
        {"id": 3, "task": "Write code", "completed": False},
    ]
    return my_todo_list

@app.get("/health")
def health_check():
    return {"status": "healthy"}