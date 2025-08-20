#  Book API + CLI Reading List Manager

A simple project where you manage a book reading list using **FastAPI + SQLite**, and a **CLI tool** that consumes it or sum idk. 

(only runs locally for now) 

---

##  Features
- Add books with title & author  
- List books (all or filtered by status)  
- Update book status (to-read / reading / done)  
- Rate books with a score (1–5)  
- Delete books from your list    
---

##  Installation

Clone the repo and install requirements:

```bash
pip install -r requirements.txt
```

##  Running the API

Navigate into the `api/` folder and run FastAPI with Uvicorn:

```bash
uvicorn api.main:app --reload
```

- API runs at: `http://127.0.0.1:8000`  (told ya it's local only)


---

##  CLI Tool Usage

Navigate into the `cli/` folder:

```bash
cd cli
python manager.py <command> [options]
```

### list of commands ig

1. **Add a book**
```bash
python manager.py add "Art of War" "Sun Tzu"
```

2. **List all books**
```bash
python manager.py list
```

3. **List only "reading" books**
```bash
python manager.py list --status reading
```

4. **Update a book (mark as done and give rating)**
```bash
python manager.py update 1 --status done --rating 5
```

5. **Delete a book**
```bash
python manager.py delete 1
```

---

 
