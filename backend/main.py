from fastapi import FastAPI
from app.routes import chat, faqs, projects, clients
from app.database import Base, engine

app = FastAPI(title="TechTicks Chatbot")

# Create tables
Base.metadata.create_all(bind=engine)

# Include routes
app.include_router(chat.router, prefix="/api", tags=["Chat"])
app.include_router(faqs.router, prefix="/api/faqs", tags=["FAQs"])
app.include_router(projects.router, prefix="/api/projects", tags=["Projects"])
app.include_router(clients.router, prefix="/api/clients", tags=["Clients"])
