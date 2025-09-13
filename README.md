# Inventory Management System


A comprehensive inventory management system built with FastAPI, React, and MySQL.

## Project Structure

```
inventory-mng-sys/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── core/              # Core configuration
│   │   │   ├── config.py      # Settings and configuration
│   │   │   └── database.py    # Database connection
│   │   ├── models/            # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   └── inventory.py   # Item, Category, Supplier models
│   │   ├── routers/           # API routes
│   │   │   ├── __init__.py
│   │   │   ├── items.py       # Item endpoints
│   │   │   ├── categories.py  # Category endpoints
│   │   │   └── suppliers.py   # Supplier endpoints
│   │   ├── schemas/           # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   └── inventory.py   # Request/response models
│   │   └── main.py            # FastAPI application
│   ├── requirements.txt       # Python dependencies
│   ├── .env.example          # Environment variables template
│   ├── .gitignore            # Git ignore rules
│   └── Dockerfile            # Docker configuration
├── frontend/                  # React frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── common/        # Shared components
│   │   │   ├── inventory/     # Inventory-related components
│   │   │   ├── categories/    # Category components
│   │   │   └── suppliers/     # Supplier components
│   │   ├── pages/             # Page components
│   │   ├── services/          # API services
│   │   ├── types/             # TypeScript types
│   │   ├── utils/             # Utility functions
│   │   └── hooks/             # Custom React hooks
│   ├── Dockerfile            # Docker configuration
│   └── README.md             # Frontend setup guide
├── database/                  # Database files
│   └── init.sql              # Database initialization script
├── docker-compose.yml        # Docker Compose configuration
└── README.md                 # This file
```

## Features

### Backend (FastAPI)
- **Items Management**: CRUD operations for inventory items
- **Categories Management**: Organize items by categories
- **Suppliers Management**: Track supplier information
- **Stock Management**: Monitor stock levels and low stock alerts
- **Search & Filtering**: Advanced search and filtering capabilities
- **API Documentation**: Auto-generated OpenAPI/Swagger docs

### Frontend (React)
- **Dashboard**: Overview of inventory status
- **Item Management**: Add, edit, delete, and view items
- **Category Management**: Organize inventory categories
- **Supplier Management**: Manage supplier information
- **Search & Filters**: Real-time search and filtering
- **Responsive Design**: Mobile-friendly interface

### Database (MySQL)
- **Items Table**: Core inventory data
- **Categories Table**: Item categorization
- **Suppliers Table**: Supplier information
- **Indexes**: Optimized for performance
- **Sample Data**: Pre-populated with example data

## Quick Start

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd inventory-mng-sys
   ```

2. **Start all services**
   ```bash
   docker-compose up -d
   ```

3. **Access the applications**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Manual Setup

#### Backend Setup
1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

#### Frontend Setup
1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Create React application**
   ```bash
   npx create-react-app . --template typescript
   ```

3. **Install additional dependencies**
   ```bash
   npm install axios react-router-dom @types/react-router-dom
   npm install @mui/material @emotion/react @emotion/styled  # For Material-UI (optional)
   ```

4. **Start development server**
   ```bash
   npm start
   ```

#### Database Setup
1. **Install MySQL** (if not using Docker)

2. **Create database**
   ```sql
   CREATE DATABASE inventory_db;
   ```

3. **Run initialization script**
   ```bash
   mysql -u root -p inventory_db < database/init.sql
   ```

## API Endpoints

### Items
- `GET /api/v1/items/` - List all items
- `POST /api/v1/items/` - Create new item
- `GET /api/v1/items/{id}` - Get item by ID
- `PUT /api/v1/items/{id}` - Update item
- `DELETE /api/v1/items/{id}` - Delete item
- `PUT /api/v1/items/{id}/stock` - Update stock quantity
- `GET /api/v1/items/low-stock/` - Get low stock items

### Categories
- `GET /api/v1/categories/` - List all categories
- `POST /api/v1/categories/` - Create new category
- `GET /api/v1/categories/{id}` - Get category by ID
- `PUT /api/v1/categories/{id}` - Update category
- `DELETE /api/v1/categories/{id}` - Delete category

### Suppliers
- `GET /api/v1/suppliers/` - List all suppliers
- `POST /api/v1/suppliers/` - Create new supplier
- `GET /api/v1/suppliers/{id}` - Get supplier by ID
- `PUT /api/v1/suppliers/{id}` - Update supplier
- `DELETE /api/v1/suppliers/{id}` - Delete supplier

## Development

### Environment Variables
Create a `.env` file in the backend directory:
```env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/inventory_db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=["http://localhost:3000"]
ENVIRONMENT=development
```

### Database Migrations
To modify the database schema:
1. Update models in `backend/app/models/`
2. Generate migration: `alembic revision --autogenerate -m "description"`
3. Apply migration: `alembic upgrade head`

## Technologies Used

- **Backend**: FastAPI, SQLAlchemy, Pydantic, MySQL
- **Frontend**: React, TypeScript, Axios
- **Database**: MySQL 8.0
- **Deployment**: Docker, Docker Compose
- **Documentation**: OpenAPI/Swagger

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.