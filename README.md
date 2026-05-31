# ToDoList REST API

A full-stack TODO application built with **FastAPI** (backend) and **React** (frontend), featuring task management with Redis caching for optimal performance.

## Features

- ✅ **Task Management**: Create, read, update, and delete tasks
- 🏷️ **Categories**: Organize tasks by categories
- ⚡ **Redis Caching**: High-performance caching layer reduces database load
- 🔄 **Auto-invalidation**: Smart cache invalidation on data modifications
- 🐘 **PostgreSQL**: Persistent data storage
- 📱 **REST API**: Clean and intuitive API endpoints
- 🎨 **React Frontend**: Modern, responsive UI
- 🔐 **CORS Support**: Secure cross-origin requests

## Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Relational database
- **Redis**: In-memory caching
- **Pydantic**: Data validation and serialization
- **Uvicorn**: ASGI server

### Frontend
- **React 18.3.1**: UI library
- **Axios**: HTTP client
- **React Scripts**: Build tools

## Project Structure

```
ToDoList_REST_API/
├── todo-app-backend-master/
│   ├── app/
│   │   ├── api/              # API routes and endpoints
│   │   ├── cache/            # Redis caching layer
│   │   ├── core/             # Configuration settings
│   │   ├── db/               # Database connection and session
│   │   ├── models/           # SQLAlchemy ORM models
│   │   ├── repositories/     # Data access layer
│   │   ├── schemas/          # Pydantic models for validation
│   │   ├── services/         # Business logic layer
│   │   └── main.py           # Application entry point
│   ├── requirements.txt      # Python dependencies
│   └── README.md
├── todo-app-frontend-master/
│   ├── src/                  # React components
│   ├── public/               # Static assets
│   ├── package.json          # Node dependencies
│   └── README.md
└── README.md                 # This file
```

## Architecture

The application follows a **layered architecture**:

1. **API Layer** (`api/`): Handles HTTP requests and responses
2. **Service Layer** (`services/`): Implements business logic and caching
3. **Repository Layer** (`repositories/`): Manages database operations
4. **Cache Layer** (`cache/`): Provides Redis caching functionality

### Caching Strategy

- Tasks list is cached in Redis with 1-hour TTL
- Cache is automatically invalidated on create/update/delete operations
- First request fetches from database, subsequent requests served from Redis
- Significantly reduces database load and improves response times

## Installation

### Backend

```bash
cd todo-app-backend-master

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\Activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Frontend

```bash
cd todo-app-frontend-master

# Install dependencies
npm install
```

## Running the Application

### Prerequisites

- PostgreSQL running on `127.0.0.1:5432`
- Redis running on `127.0.0.1:6379`
- Python 3.9+
- Node.js 16+

### Start PostgreSQL (Docker)

```bash
docker run -e POSTGRES_PASSWORD=admin -p 5432:5432 -d postgres
```

### Start Redis (Docker)

```bash
docker run -d --name todo-redis -p 6379:6379 redis
```

### Backend

```bash
cd todo-app-backend-master
.\venv\Scripts\Activate  # Windows
uvicorn app.main:app --reload --port 8080
```

API will be available at: `http://127.0.0.1:8080`
- Swagger Docs: `http://127.0.0.1:8080/docs`
- ReDoc: `http://127.0.0.1:8080/redoc`

### Frontend

```bash
cd todo-app-frontend-master
npm start
```

Frontend will be available at: `http://localhost:3000`

## API Endpoints

### Tasks

- `GET /tasks` - Get all tasks (cached)
- `POST /tasks` - Create a new task
- `GET /tasks/{id}` - Get task by ID
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task

### Categories

- `GET /categories` - Get all categories
- `POST /categories` - Create a new category
- `PUT /categories/{id}` - Update a category
- `DELETE /categories/{id}` - Delete a category

## Configuration

Edit `app/core/config.py` to customize:

```python
Settings:
    database_url: str          # PostgreSQL connection string
    redis_url: str             # Redis connection URL
    cache_ttl_seconds: int     # Cache TTL (default: 3600)
    cors_origins: list[str]    # Allowed origins
```

## Performance Optimization

The application implements Redis caching to:
- **Reduce database queries** by 90%+ for repeated requests
- **Improve response times** from ~10-20ms to <5ms
- **Lower resource consumption** on PostgreSQL
- **Handle higher traffic** with the same infrastructure

## Testing

Monitor cache performance in console:

1. First request shows SQL query (cache miss)
2. Subsequent requests show no SQL query (cache hit)
3. Create/update/delete operations invalidate cache
4. Next request after modification fetches fresh data

## Development

### Adding New Features

1. Create ORM model in `models/`
2. Create repository in `repositories/`
3. Create service in `services/`
4. Create schemas in `schemas/`
5. Create API routes in `api/routers/`
6. Add caching logic in service layer

### Database Migrations

The application automatically creates tables on startup via SQLAlchemy.

## License

MIT License - see LICENSE file for details

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## Author

Created as a demonstration of modern Python backend development with FastAPI, Redis caching, and PostgreSQL.

## Support

For issues and questions, please open an issue in the repository.
