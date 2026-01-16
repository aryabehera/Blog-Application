# Blog App - Full Stack Application

## Problem Statement

In the digital age, content moderation and quality control are critical challenges for blogging platforms. Many platforms struggle with:

- **Unmoderated Content**: Spam, inappropriate, or low-quality posts that diminish user experience
- **Lack of Accountability**: No proper user authentication or authorization systems
- **Poor User Experience**: Complex interfaces that aren't mobile-friendly
- **Security Issues**: Vulnerable authentication mechanisms and data exposure
- **Limited Role Management**: No distinction between regular users and administrators

## Business Solution

This Blog App provides a comprehensive solution to these challenges by implementing:

### 1. **Admin Approval System**
- All posts require admin approval before being publicly visible
- Admin dashboard with pending, approved, and rejected post management
- Ensures content quality and platform integrity

### 2. **Role-Based Access Control (RBAC)**
- Two distinct user roles: `user` and `admin`
- Users can create, edit, and delete their own posts
- Admins have full moderation capabilities
- Protected routes ensure proper authorization

### 3. **Secure Authentication**
- JWT (JSON Web Token) based authentication
- Password hashing using industry-standard algorithms
- Token-based session management
- Protected API endpoints

### 4. **User-Friendly Interface**
- Modern, responsive design that works on all devices
- Intuitive navigation and user experience
- Real-time feedback for user actions
- Clean, professional UI with gradient themes

### 5. **Complete CRUD Operations**
- Create: Users can write and submit posts
- Read: Browse approved posts and view details
- Update: Edit own posts before or after approval
- Delete: Remove own posts with proper authorization

---

## Project Overview

A modern, full-stack blog application with user authentication, role-based access control, and admin moderation. Built with FastAPI (Python) backend and React (TypeScript) frontend.

### Key Features
- ✅ User registration and authentication (JWT)
- ✅ Role-based access (User & Admin)
- ✅ Post creation, editing, and deletion
- ✅ Admin approval workflow for posts
- ✅ Responsive mobile-friendly design
- ✅ Comprehensive test coverage
- ✅ RESTful API architecture

---

## Technology Stack

### Backend
- **Framework**: FastAPI (Python 3.13)
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: JWT (JSON Web Tokens)
- **Password Hashing**: Passlib with bcrypt
- **Testing**: Pytest
- **API Documentation**: Auto-generated Swagger/OpenAPI

### Frontend
- **Framework**: React 18 with TypeScript
- **Routing**: React Router DOM v6
- **HTTP Client**: Axios
- **Styling**: Custom CSS with responsive design
- **Testing**: Vitest + React Testing Library
- **Build Tool**: Vite

---

## Backend File Structure

```
Backend/
├── main.py                 # FastAPI application entry point
├── database.py             # Database connection and session management
├── models.py               # SQLAlchemy database models (User, Post)
├── schemas.py              # Pydantic schemas for request/response validation
├── auth.py                 # Authentication routes (signup, login)
├── utils.py                # JWT token utilities and password hashing
├── requirements.txt        # Python dependencies
├── pytest.ini              # Pytest configuration
├── blog.db                 # SQLite database file
├── routers/
│   ├── users.py           # User management endpoints
│   ├── posts.py           # Post CRUD operations
│   └── admin.py           # Admin moderation endpoints
└── tests/
    ├── conftest.py        # Pytest fixtures and test configuration
    ├── test_auth.py       # Authentication tests
    ├── test_users.py      # User endpoint tests
    ├── test_posts.py      # Post endpoint tests
    ├── test_admin.py      # Admin functionality tests
    ├── test_models.py     # Database model tests
    ├── test_utils.py      # Utility function tests
    └── test_integration.py # End-to-end workflow tests
```

### Backend Functionality

#### **Authentication (`auth.py`, `utils.py`)**
- User signup with role selection (user/admin)
- Login with JWT token generation
- Password hashing and verification
- Token validation and user extraction

#### **Database Models (`models.py`)**
- **User Model**: id, email, username, hashed_password, role
- **Post Model**: id, title, content, status, author_id, created_at, updated_at
- Relationships: One user to many posts

#### **API Endpoints**

**Authentication:**
- `POST /signup` - Register new user
- `POST /login` - Authenticate and receive JWT token

**Users:**
- `GET /users` - Get all users (public)

**Posts:**
- `POST /posts` - Create new post (authenticated)
- `GET /posts` - Get all approved posts
- `GET /posts/{id}` - Get single post details
- `PUT /posts/{id}` - Update own post (authenticated)
- `DELETE /posts/{id}` - Delete own post (authenticated)

**Admin:**
- `GET /admin/posts/pending` - Get posts awaiting approval
- `GET /admin/posts/approved` - Get approved posts
- `GET /admin/posts/rejected` - Get rejected posts
- `PUT /admin/posts/{id}/approve` - Approve a post
- `PUT /admin/posts/{id}/reject` - Reject a post

---

## Frontend File Structure

```
Frontend/src/
├── main.tsx                # Application entry point
├── App.tsx                 # Root component with routing
├── components/
│   ├── Home.tsx           # Landing page
│   ├── Navbar.tsx         # Navigation bar
│   ├── Login.tsx          # Login form
│   ├── Signup.tsx         # Registration form
│   ├── PostList.tsx       # Display all posts
│   ├── PostDetail.tsx     # Single post view
│   ├── CreatePost.tsx     # New post form
│   ├── EditPost.tsx       # Edit post form
│   ├── AdminDashboard.tsx # Admin moderation panel
│   └── ProtectedRoute.tsx # Route authentication wrapper
├── context/
│   └── AuthContext.tsx    # Global authentication state
├── services/
│   └── api.ts             # Axios API client and endpoints
├── types/
│   └── index.ts           # TypeScript type definitions
├── styles/
│   ├── App.css            # Global styles
│   ├── Home.css           # Landing page styles
│   ├── Navbar.css         # Navigation styles
│   ├── Auth.css           # Login/Signup styles
│   ├── Posts.css          # Post-related styles
│   ├── Admin.css          # Admin dashboard styles
│   └── index.css          # Base styles and variables
└── components_test/
    ├── setup.ts           # Test environment setup
    ├── test-utils.tsx     # Custom render with providers
    ├── mocks.ts           # Mock dependencies
    ├── Home.test.tsx      # Home component tests
    ├── Navbar.test.tsx    # Navbar component tests
    └── README.md          # Test documentation
```

### Frontend Functionality

#### **Authentication & Authorization**
- **AuthContext**: Global state management for user authentication
  - Login/logout functionality
  - JWT token storage in localStorage
  - User role and profile management
  - Automatic token inclusion in API requests

#### **Routing & Navigation**
- **Public Routes**: Home, Login, Signup, Post List, Post Detail
- **Protected Routes**: Create Post, Edit Post (require authentication)
- **Admin Routes**: Admin Dashboard (require admin role)
- **Dynamic Navigation**: Navbar updates based on auth state

#### **User Features**
- View all approved posts
- Create new posts (requires login)
- Edit own posts
- Delete own posts
- View post details
- Track post status (pending/approved/rejected)

#### **Admin Features**
- View pending posts awaiting approval
- Approve or reject posts
- View approved and rejected posts
- Statistics dashboard with counts
- Tab-based interface for different post statuses

#### **Responsive Design**
- Mobile-first approach
- Breakpoints: 768px (tablet), 480px (mobile)
- Collapsible mobile navigation
- Optimized layouts for all screen sizes
- Touch-friendly buttons and forms

---

## API Architecture

### Request/Response Flow
1. **Client Request** → Frontend makes HTTP request via Axios
2. **JWT Authentication** → Token validated in backend middleware
3. **Route Handler** → FastAPI endpoint processes request
4. **Database Operation** → SQLAlchemy ORM interacts with SQLite
5. **Response** → JSON data sent back to frontend
6. **State Update** → React components update UI

### Authentication Flow
1. User submits credentials via Login component
2. Backend validates and generates JWT token
3. Token stored in localStorage
4. AuthContext provides token to all child components
5. Axios interceptor adds token to all API requests
6. Backend validates token for protected routes

### Post Approval Workflow
1. User creates post → Status: "pending"
2. Post not visible in public feed
3. Admin views post in pending section
4. Admin approves/rejects post
5. Status changes to "approved" or "rejected"
6. Approved posts visible to all users

---

## Testing

### Backend Tests (36 tests)
- **Authentication**: Signup, login, token validation
- **Users**: User retrieval endpoints
- **Posts**: CRUD operations, authorization
- **Admin**: Approval workflow, access control
- **Models**: Database relationships and constraints
- **Integration**: Complete user workflows

**Run Backend Tests:**
```bash
cd Backend
python -m pytest tests/ -v
```

### Frontend Tests (14 tests)
- **Home Component**: Landing page content, navigation links
- **Navbar Component**: Authentication states, role-based rendering

**Run Frontend Tests:**
```bash
cd Frontend
npm test
```

---

## Installation & Setup

### Prerequisites
- Python 3.13+
- Node.js 18+
- npm or yarn

### Backend Setup
```bash
cd Backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
uvicorn main:app --reload
```
Backend runs on: `http://localhost:8000`

### Frontend Setup
```bash
cd Frontend
npm install
npm run dev
```
Frontend runs on: `http://localhost:5173`

---

## Environment Configuration

### Backend
- Database: SQLite (blog.db)
- JWT Secret: Configure in `utils.py`
- CORS: Configured in `main.py`

### Frontend
- API Base URL: Configure in `services/api.ts`
- Default: `http://localhost:8000`

---

## System Architecture & Flow Diagrams

For detailed system architecture diagrams and workflows, see [FLOWCHARTS.md](./FLOWCHARTS.md).

The flowcharts document includes:
- High-Level Architecture (3-tier system)
- Authentication Flow (signup, login, JWT)
- Post Creation & Approval Workflow
- Complete User Journey
- Database Relationship Diagram
- Component Hierarchy
- API Request Flow with Middleware

---

## Future Enhancements

- [ ] Comment system on posts
- [ ] User profile pages
- [ ] Post categories and tags
- [ ] Search and filter functionality
- [ ] Rich text editor for posts
- [ ] Email notifications
- [ ] Password reset functionality
- [ ] OAuth social login
- [ ] Post analytics and views
- [ ] Dark mode theme

---

## License

This project is developed as an individual learning project.

---

## Contact

For questions or feedback about this project, please reach out through the repository.
