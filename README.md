# Personal Agent - Telegram Task Manager

A FastAPI-based personal task management system with Telegram bot integration. This application allows you to manage tasks and categories through both REST API endpoints and Telegram commands.

## Features

- **Task Management**: Create, read, update, and delete tasks
- **Category Management**: Organize tasks into categories
- **Telegram Bot Integration**: Manage tasks directly from Telegram
- **REST API**: Full CRUD operations via HTTP endpoints
- **SQLite Database**: Lightweight local database storage
- **Docker Support**: Easy deployment with Docker

## Project Structure

```
app/
├── __init__.py          # Package initialization
├── main.py             # FastAPI application entry point
├── config.py           # Configuration settings
├── db.py               # Database connection and session management
├── models.py           # SQLAlchemy database models
├── schemas.py          # Pydantic schemas for API validation
├── utils.py            # Utility functions
└── routers/            # API route handlers
    ├── tasks.py        # Task-related endpoints
    ├── categories.py   # Category-related endpoints
    └── telegram.py     # Telegram webhook handler
```

## Installation

### Prerequisites

- Python 3.11+
- pip
- Docker (optional)

### Local Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd AI-AGENT
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the application:
```bash
uvicorn app.main:app --reload
```

### Docker Installation

1. Build the Docker image:
```bash
docker build -t personal-agent .
```

2. Run the container:
```bash
docker run -p 8000:8000 personal-agent
```

## Configuration

Create a `.env` file with the following variables:

```env
TELEGRAM_TOKEN=your_telegram_bot_token
DATABASE_URL=sqlite:///./personal_agent.db
OPENAI_API_KEY=your_openai_api_key
API_BASE=http://localhost:8000
```

## API Endpoints

### Tasks

- `POST /tasks/` - Create a new task
- `GET /tasks/` - List all tasks
- `GET /tasks/{task_id}` - Get a specific task
- `PATCH /tasks/{task_id}/done` - Mark task as completed
- `DELETE /tasks/{task_id}` - Delete a task
- `GET /tasks/grouped/by-category` - Get tasks grouped by category

### Categories

- `POST /categories/` - Create a new category
- `GET /categories/` - List all categories
- `GET /categories/{category_id}` - Get a specific category
- `DELETE /categories/{category_id}` - Delete a category
- `GET /categories/{category_id}/tasks` - Get tasks in a category

### Health Check

- `GET /health` - Application health status

## Telegram Bot Commands

The bot supports the following commands:

- `/ping` - Test bot connectivity (returns "pong ✅")
- `/task <title> [@category]` - Create a new task
  - Example: `/task Buy groceries @shopping`
- `/list` - List all tasks

## Database Models

### User
- `id`: Primary key
- `name`: User's name
- `email`: User's email
- `telegram_id`: Telegram user ID
- `created_at`: Creation timestamp

### Category
- `id`: Primary key
- `name`: Category name (unique)

### Task
- `id`: Primary key
- `title`: Task title
- `due_date`: Optional due date
- `completed`: Completion status
- `created_at`: Creation timestamp
- `category_id`: Foreign key to Category

## Development

### Running in Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Database Migrations

The application uses SQLAlchemy with automatic table creation. For production environments, consider using Alembic for database migrations.

## Dependencies

- **FastAPI**: Modern web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server implementation
- **python-dotenv**: Environment variable management
- **httpx**: HTTP client for Telegram API calls

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue in the repository or contact the development team.
