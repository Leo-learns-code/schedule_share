from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, groups, availability
# 1. Import your routers (we will create these files later)
# from app.routers import auth, availability, groups 

# 2. Initialize the App
app = FastAPI(
    title="Calendar Sharing Map API",
    description="Backend for finding overlapping free time between friends.",
    version="1.0.0"
)

# 3. CORS Setup (Crucial for Frontend/Backend communication)
# This allows your React app (running on port 5173) to talk to this Python app (on port 8000).
origins = [
    "http://localhost:5173",  # Vite (React) default port
    "http://localhost:3000",  # Standard React default port
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],      # Allows all methods (GET, POST, DELETE, etc.)
    allow_headers=["*"],      # Allows all headers (Auth tokens, etc.)
)

# 4. The Health Check (Root Endpoint)
# Open http://localhost:8000/ in your browser to see this.
@app.get("/")
async def health_check():
    return {"status": "ok", "message": "Calendar API is running smoothly!"}

# 5. Include Routers
# Once you build the specific logic in app/routers/, you will uncomment these:
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(availability.router, prefix="/api/availability", tags=["Availability"])
app.include_router(groups.router, prefix="/api/groups", tags=["Groups"])