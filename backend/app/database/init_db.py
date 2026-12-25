from app.database.connection import Base, engine
from app.models import User, Match, Ball, Prediction, ChatMessage


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Krikbuzz Live database tables created successfully!")


if __name__ == "__main__":
    create_tables()