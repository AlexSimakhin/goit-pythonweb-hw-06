## 1. Start PostgreSQL in Docker
```
docker run --name some-postgres -p 5433:5432 -e POSTGRES_PASSWORD=mysecretpassword -d postgres
```

## 2. Install dependencies
```
pip install -r requirements.txt
```

## 3. Configure connection
- Make sure the port in all config files is `5433`.
- The connection string should be:
  `postgresql+psycopg2://postgres:mysecretpassword@localhost:5433/postgres`

## 4. Run migrations
```
alembic revision --autogenerate -m "init migration"
alembic upgrade head
```

## 5. Seed the database with test data
```
python seed.py
```

## 6. Test database connection (optional)
```
python test_db.py
```

## 7. Run select queries
Open Python shell or script and run:
```python
from my_select import select_1, select_2, select_3, select_4, select_5, select_6, select_7, select_8, select_9, select_10
print(select_1())  # Top 5 students by average grade
# Example: print(select_2(1))  # Best student in subject with id=1
```

## 8. Test CLI CRUD operations
```
python main.py -a create -m Teacher -n "Oleksandr Simakhin"
python main.py -a list -m Teacher
python main.py -a create -m Group -n "AD-101"
python main.py -a list -m Group
python main.py -a update -m Teacher --id 1 -n "John Doe"
python main.py -a remove -m Teacher --id 1
```