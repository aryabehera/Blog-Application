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


## ER Diagram :

<?plantuml 1.2026.1beta2?><svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" contentStyleType="text/css" data-diagram-type="CLASS" height="354px" preserveAspectRatio="none" style="width:455px;height:354px;background:#FFFFFF;" version="1.1" viewBox="0 0 455 354" width="455px" zoomAndPan="magnify"><defs/><g><!--class Users--><g class="entity" data-qualified-name="Users" data-source-line="14" id="ent0002"><rect fill="#FFFFFF" height="140.0781" rx="2.5" ry="2.5" style="stroke:#000000;stroke-width:0.5;" width="280.8984" x="80.37" y="7"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="37.8301" x="201.9042" y="24.9951">users</text><line style="stroke:#000000;stroke-width:0.5;" x1="81.37" x2="360.2684" y1="33.2969" y2="33.2969"/><g data-visibility-modifier="PUBLIC_FIELD"><ellipse cx="91.37" cy="46.9453" fill="none" rx="3" ry="3" style="stroke:#038048;stroke-width:1;"/></g><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="115.958" x="100.37" y="50.292">id : Integer &#171;PK&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="254.8984" x="100.37" y="66.5889">username : String &#171;UNIQUE, INDEX&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="223.2686" x="100.37" y="82.8857">email : String &#171;UNIQUE, INDEX&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="122.1104" x="100.37" y="99.1826">password : String</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="222.8037" x="100.37" y="115.4795">role : String  ' "user" or "admin"</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="132.3574" x="100.37" y="131.7764">is_admin : Boolean</text><line style="stroke:#000000;stroke-width:0.5;" x1="81.37" x2="360.2684" y1="139.0781" y2="139.0781"/></g><!--class Posts--><g class="entity" data-qualified-name="Posts" data-source-line="23" id="ent0003"><rect fill="#FFFFFF" height="140.0781" rx="2.5" ry="2.5" style="stroke:#000000;stroke-width:0.5;" width="388.4141" x="26.61" y="207.08"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="37.5293" x="202.0524" y="225.0751">posts</text><line style="stroke:#000000;stroke-width:0.5;" x1="27.61" x2="414.0241" y1="233.3769" y2="233.3769"/><g data-visibility-modifier="PUBLIC_FIELD"><ellipse cx="37.61" cy="247.0253" fill="none" rx="3" ry="3" style="stroke:#038048;stroke-width:1;"/></g><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="115.958" x="46.61" y="250.372">id : Integer &#171;PK&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="148.1689" x="46.61" y="266.6689">title : String &#171;INDEX&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="108.999" x="46.61" y="282.9657">content : String</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="263.6348" x="46.61" y="299.2626">user_id : Integer &lt;&lt;FK -&gt; users.id&gt;&gt;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="362.4141" x="46.61" y="315.5595">status : String  ' "pending" | "approved" | "rejected"</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="358.0117" x="46.61" y="331.8564">admin_id : Integer &lt;&lt;FK -&gt; users.id, NULLABLE&gt;&gt;</text><line style="stroke:#000000;stroke-width:0.5;" x1="27.61" x2="414.0241" y1="339.1581" y2="339.1581"/></g><!--link Users to Posts--><g class="link" data-entity-1="ent0002" data-entity-2="ent0003" data-link-type="association" data-source-line="34" id="lnk4"><path codeLine="34" d="M174,147.3 C174,166.56 174,187.43 174,206.69" fill="none" id="Users-Posts" style="stroke:#181818;stroke-width:1;"/><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="42.8403" x="68.6421" y="158.0669">author</text><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="166.1245" x="7" y="173.1997">(users.id = posts.user_id)</text><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="8.271" x="161.0108" y="167.028">1</text><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="23.0356" x="145.2612" y="196.0923">0..*</text></g><!--link Users to Posts--><g class="link" data-entity-1="ent0002" data-entity-2="ent0003" data-link-type="association" data-source-line="37" id="lnk5"><path codeLine="37" d="M267.63,147.3 C267.63,166.56 267.63,187.43 267.63,206.69" fill="none" id="Users-Posts-1" style="stroke:#181818;stroke-width:1;"/><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="70.0464" x="322.858" y="158.0669">moderates</text><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="178.5024" x="268.63" y="173.1997">(users.id = posts.admin_id)</text><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="23.0356" x="248.1077" y="167.028">0..*</text><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="24.8066" x="247.0966" y="196.0923">0..1</text></g><?plantuml-src XL9TRnCn47o_Nx6wF2G7IKYbjW_bY9Il4r6Zg50YU42gpDqgP-ApJxRJ4W7_dRLz8PSAbRVrxknuPZLT60m6S6yFWiijz5HjkP9C9AuTbRn0oBdE1KPcnsNDDAk0a6WFDOBIjbIjGIwOCV0p0fYoVBVLQY-BcH9Am-UIMtHzfGlKeJSL18f-j_QDHOtAKpkIsNEMJfPbL_DhFseHTRBHz78q8gge2-zHrAZRL5P1nVGEBFicq4H1PBmtg4qCpC36LP2cqFlKxyol5vTPbi1ux2My1bx03IobnIsnfkdTxNXCVRSjMOKqkxVQNIvDD-lbXysY3ylrVF75ex1YNBmCgKdC4tdvYwAULg953DqWDgPpGyoAYikOGDmy-9g0KqKBJ3h_ZRbQ6HlCtRdgQ2xB5bUpsN_DMMx5cREJt5mHMDgsMgVjuHbHTWk3iP-O8I_yfh7CxisvhHfbGNKClyXONMlrY8L_QFoEkQK7BNgNBt_GX_LcjPfCLmlwogV0PVeZ2kR2R4fU6n_dBapy3lJOdfAh4tZIb4j3-P07y4Tx2_Y8EZoWf0FY3vPRSG0b4SBM6qSHXTJ45p4nGpmQ3b_5pR5l6jnNsJiAX7U1VTWSAt4Q9p9u2v8gTe1AKQQPnNCzB2zFSfWb5DLUZj_koRqGBjh9KLCGqyYwECawqfj_AJkUEVa3?></g></svg>