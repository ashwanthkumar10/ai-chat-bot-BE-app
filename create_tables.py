from db import engine, Base
from models import user , conversation, message
print(Base.metadata.tables.keys())
Base.metadata.create_all(bind=engine)
print(Base.metadata.tables.keys())
print("Tables created successfully!")
print(engine.url)