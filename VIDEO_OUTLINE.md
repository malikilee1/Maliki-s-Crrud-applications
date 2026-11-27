# Video Presentation Outline (with timestamp template)

Fill in the real times after you record, then paste them into your video description.

00:00 Intro: what the project is (Book Manager: FastAPI API + Flask frontend)
00:30 Code structure: walk the folders and run `ruff check .` to show it's clean
01:30 models.py: the Book model and the validation rules
02:15 routers/books.py: the 5 CRRUD endpoints
03:00 API demo in /docs (Swagger):
      POST → GET all → GET one → PATCH → DELETE → GET one again (404)
      Bonus: POST with rating = 9 to show the 422 validation error
05:00 Frontend code: api_client.py shows every call goes through HTTP, not the DB
05:45 Frontend demo:
      Add a book → see it in the table → click to see details →
      Edit (form is pre-filled) → Delete
07:15 Two-way sync:
      Create a book in /docs, then refresh the web app (it shows up)
      Edit it in the web app, then GET it in /docs (the change is there)
08:15 Unit tests: run `pytest -v` and show all 7 passing; point out each test checks the data too
09:00 Wrap-up + GitHub link
