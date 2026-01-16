# Blog App - System Architecture & Flow Diagrams

## Table of Contents
1. [High-Level Architecture](#high-level-architecture)
2. [Authentication Flow](#authentication-flow-diagram)
3. [Post Creation & Approval Workflow](#post-creation--approval-workflow)
4. [Complete User Journey](#complete-user-journey-flow)
5. [Database Relationships](#database-relationship-diagram)
6. [Component Hierarchy](#component-hierarchy)
7. [API Request Flow](#api-request-flow-with-middleware)

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                             │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │           React Frontend (TypeScript + Vite)             │  │
│  │  • Components  • Context  • Services  • Routing          │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST API (Axios)
                         │ JSON + JWT Token
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│                      APPLICATION LAYER                           │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              FastAPI Backend (Python)                    │  │
│  │  • Routes  • Authentication  • Authorization  • CORS     │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │ SQLAlchemy ORM
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│                        DATA LAYER                                │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                  SQLite Database                         │  │
│  │         Tables: users, posts                             │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

**Architecture Layers:**
- **Client Layer**: React-based UI with TypeScript for type safety
- **Application Layer**: FastAPI REST API with business logic
- **Data Layer**: SQLite database with SQLAlchemy ORM

---

## Authentication Flow Diagram

```
┌────────────┐                                      ┌──────────────┐
│   User     │                                      │   Backend    │
│  (Client)  │                                      │   (FastAPI)  │
└─────┬──────┘                                      └──────┬───────┘
      │                                                    │
      │  1. POST /signup (username, email, password)      │
      │ ──────────────────────────────────────────────► │
      │                                                    │
      │          2. Hash password with bcrypt             │
      │          3. Store user in database                │
      │          4. Return user data (201 Created)        │
      │ ◄────────────────────────────────────────────── │
      │                                                    │
      │  5. POST /login (username, password)              │
      │ ──────────────────────────────────────────────► │
      │                                                    │
      │          6. Verify credentials                    │
      │          7. Generate JWT token                    │
      │          8. Return {access_token, user}           │
      │ ◄────────────────────────────────────────────── │
      │                                                    │
      │  9. Store token in localStorage                   │
      │  10. Add token to all future requests             │
      │                                                    │
      │  11. Protected API request                        │
      │      Authorization: Bearer <token>                │
      │ ──────────────────────────────────────────────► │
      │                                                    │
      │          12. Validate JWT token                   │
      │          13. Extract user from token              │
      │          14. Execute request                      │
      │          15. Return response                      │
      │ ◄────────────────────────────────────────────── │
      │                                                    │
```

**Key Steps:**
1. **Signup**: User registers → Password hashed → Stored in DB
2. **Login**: Credentials verified → JWT token generated → Token returned
3. **Token Storage**: Stored in browser localStorage
4. **Protected Requests**: Token sent in Authorization header
5. **Token Validation**: Backend validates token before processing requests

---

## Post Creation & Approval Workflow

```
┌─────────┐         ┌──────────┐         ┌─────────┐         ┌──────────┐
│  User   │         │ Frontend │         │ Backend │         │ Database │
└────┬────┘         └────┬─────┘         └────┬────┘         └────┬─────┘
     │                   │                     │                    │
     │ 1. Click          │                     │                    │
     │ "Create Post"     │                     │                    │
     │ ──────────────► │                     │                    │
     │                   │                     │                    │
     │ 2. Fill form      │                     │                    │
     │    (title,        │                     │                    │
     │     content)      │                     │                    │
     │ ──────────────► │                     │                    │
     │                   │                     │                    │
     │ 3. Submit         │                     │                    │
     │ ──────────────► │                     │                    │
     │                   │                     │                    │
     │                   │ 4. POST /posts      │                    │
     │                   │    + JWT token      │                    │
     │                   │ ─────────────────► │                    │
     │                   │                     │                    │
     │                   │                     │ 5. Validate token  │
     │                   │                     │ 6. Extract user_id │
     │                   │                     │                    │
     │                   │                     │ 7. INSERT post     │
     │                   │                     │    status=pending  │
     │                   │                     │ ─────────────────► │
     │                   │                     │                    │
     │                   │                     │ 8. Post saved      │
     │                   │                     │ ◄───────────────── │
     │                   │                     │                    │
     │                   │ 9. Return post data │                    │
     │                   │ ◄─────────────────── │                    │
     │                   │                     │                    │
     │ 10. Show success  │                     │                    │
     │     message       │                     │                    │
     │ ◄────────────── │                     │                    │
     │                   │                     │                    │
     │ [Post is now pending admin approval]   │                    │
     │                                         │                    │
     
     
┌─────────┐         ┌──────────┐         ┌─────────┐         ┌──────────┐
│  Admin  │         │ Frontend │         │ Backend │         │ Database │
└────┬────┘         └────┬─────┘         └────┬────┘         └────┬─────┘
     │                   │                     │                    │
     │ 11. Navigate to   │                     │                    │
     │     /admin        │                     │                    │
     │ ──────────────► │                     │                    │
     │                   │                     │                    │
     │                   │ 12. GET             │                    │
     │                   │     /admin/posts/   │                    │
     │                   │     pending         │                    │
     │                   │ ─────────────────► │                    │
     │                   │                     │                    │
     │                   │                     │ 13. Verify admin   │
     │                   │                     │     role           │
     │                   │                     │                    │
     │                   │                     │ 14. SELECT posts   │
     │                   │                     │     WHERE          │
     │                   │                     │     status=pending │
     │                   │                     │ ─────────────────► │
     │                   │                     │                    │
     │                   │                     │ 15. Return posts   │
     │                   │                     │ ◄───────────────── │
     │                   │                     │                    │
     │                   │ 16. Pending posts   │                    │
     │                   │     list            │                    │
     │                   │ ◄─────────────────── │                    │
     │                   │                     │                    │
     │ 17. View posts    │                     │                    │
     │ ◄────────────── │                     │                    │
     │                   │                     │                    │
     │ 18. Click         │                     │                    │
     │     "Approve"     │                     │                    │
     │ ──────────────► │                     │                    │
     │                   │                     │                    │
     │                   │ 19. POST            │                    │
     │                   │     /admin/posts/   │                    │
     │                   │     {id}/approve    │                    │
     │                   │ ─────────────────► │                    │
     │                   │                     │                    │
     │                   │                     │ 20. UPDATE post    │
     │                   │                     │     SET status=    │
     │                   │                     │     'approved'     │
     │                   │                     │ ─────────────────► │
     │                   │                     │                    │
     │                   │                     │ 21. Updated        │
     │                   │                     │ ◄───────────────── │
     │                   │                     │                    │
     │                   │ 22. Success         │                    │
     │                   │     response        │                    │
     │                   │ ◄─────────────────── │                    │
     │                   │                     │                    │
     │ 23. Show success  │                     │                    │
     │     & refresh     │                     │                    │
     │ ◄────────────── │                     │                    │
     │                   │                     │                    │
     │ [Post now visible in public feed]      │                    │
```

**Post Lifecycle:**
1. **Creation**: User creates post → Status: "pending"
2. **Moderation**: Admin reviews in dashboard
3. **Approval**: Admin approves → Status: "approved" → Visible to all
4. **Rejection**: Admin rejects → Status: "rejected" → Not visible

---

## Complete User Journey Flow

```
                    ┌─────────────────┐
                    │   Landing Page  │
                    │   (Home.tsx)    │
                    └────────┬────────┘
                             │
                    ┌────────▼─────────┐
                    │  User Decision   │
                    └────┬────────┬────┘
                         │        │
            New User ────┘        └──── Existing User
                 │                           │
         ┌───────▼────────┐         ┌───────▼────────┐
         │  Signup Page   │         │   Login Page   │
         │  (Signup.tsx)  │         │   (Login.tsx)  │
         └───────┬────────┘         └───────┬────────┘
                 │                           │
                 │ POST /signup              │ POST /login
                 │                           │
                 └──────────┬────────────────┘
                            │
                  ┌─────────▼──────────┐
                  │  Authenticated     │
                  │  (JWT Token)       │
                  └─────────┬──────────┘
                            │
                  ┌─────────▼──────────┐
                  │   Browse Posts     │
                  │  (PostList.tsx)    │
                  └────┬────────┬──────┘
                       │        │
         View Post ────┘        └──── Create Post
              │                          │
     ┌────────▼────────┐        ┌───────▼────────┐
     │  Post Detail    │        │  Create Post   │
     │(PostDetail.tsx) │        │(CreatePost.tsx)│
     └────┬────────────┘        └───────┬────────┘
          │                              │
   ┌──────▼──────┐              ┌───────▼────────┐
   │ Edit Post   │              │ Post Submitted │
   │(EditPost.tsx)│              │ Status: Pending│
   └──────┬──────┘              └───────┬────────┘
          │                              │
          └──────────┬───────────────────┘
                     │
            ┌────────▼─────────┐
            │ Admin Approval   │
            │ (AdminDashboard) │
            └────────┬─────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
   ┌────▼────┐  ┌───▼────┐  ┌───▼─────┐
   │Approved │  │Pending │  │Rejected │
   └────┬────┘  └───┬────┘  └───┬─────┘
        │           │            │
        └───────────┴────────────┘
                    │
         ┌──────────▼──────────┐
         │  Public Post Feed   │
         │   (Approved Only)   │
         └─────────────────────┘
```

**User Journey Stages:**
1. **Discovery**: User lands on home page
2. **Authentication**: Signup or login
3. **Content Browsing**: View approved posts
4. **Content Creation**: Create new posts (authenticated users)
5. **Content Management**: Edit/delete own posts
6. **Moderation**: Admin approves/rejects (admin users only)
7. **Publication**: Approved posts visible to all

---

## Database Relationship Diagram

```
┌──────────────────────────────┐
│         users                │
├──────────────────────────────┤
│ id (PK)                      │
│ username (UNIQUE)            │
│ email (UNIQUE)               │
│ password (HASHED)            │
│ role (user/admin)            │
│ is_admin (BOOLEAN)           │
└──────────┬───────────────────┘
           │
           │ 1:N (One user has many posts)
           │
           ▼
┌──────────────────────────────┐
│         posts                │
├──────────────────────────────┤
│ id (PK)                      │
│ title                        │
│ content                      │
│ status (pending/approved/    │
│         rejected)            │
│ user_id (FK) ────────────────┤──► Relationship to users.id (Author)
│ admin_id (FK, NULLABLE) ─────┤──► Relationship to users.id (Moderator)
└──────────────────────────────┘
```

**Database Relationships:**
- **One-to-Many**: One User → Many Posts
- **Foreign Keys**: 
  - `posts.user_id` → `users.id` (Post author)
  - `posts.admin_id` → `users.id` (Admin who moderated)
- **Constraints**:
  - Unique username and email
  - Default role: "user"
  - Default post status: "pending"

---

## Component Hierarchy

```
App.tsx (Root)
│
├── AuthProvider (Context Wrapper)
│   └── Router
│       ├── Navbar.tsx
│       │   ├── Logo/Brand
│       │   ├── Navigation Links (dynamic based on auth)
│       │   └── User Menu (Login/Logout)
│       │
│       └── Routes
│           ├── Public Routes
│           │   ├── Home.tsx (Landing)
│           │   ├── Login.tsx
│           │   ├── Signup.tsx
│           │   ├── PostList.tsx (Approved posts)
│           │   └── PostDetail.tsx
│           │
│           ├── Protected Routes (Requires Auth)
│           │   ├── CreatePost.tsx
│           │   └── EditPost.tsx
│           │
│           └── Admin Routes (Requires Admin Role)
│               └── AdminDashboard.tsx
│                   ├── Statistics Cards
│                   ├── Tab Navigation
│                   │   ├── Pending Posts Tab
│                   │   ├── Approved Posts Tab
│                   │   └── Rejected Posts Tab
│                   └── Post Action Buttons
```

**Component Organization:**
- **Context Layer**: AuthProvider manages global authentication state
- **Layout Components**: Navbar (persistent across routes)
- **Route Types**:
  - **Public**: Accessible to all users
  - **Protected**: Requires authentication
  - **Admin**: Requires admin role
- **Feature Components**: Specialized for specific functionality

---

## API Request Flow with Middleware

```
Client Request
     │
     ▼
┌─────────────────────────────────┐
│  Axios Interceptor              │
│  • Adds Authorization header    │
│  • Bearer <JWT Token>           │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  FastAPI CORS Middleware        │
│  • Validates origin             │
│  • Adds CORS headers            │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Route Handler                  │
│  • Matches HTTP method & path   │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Dependency Injection           │
│  • get_db() → Database session  │
│  • get_current_user() → User    │
│  • verify_admin() → Admin check │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  JWT Token Validation           │
│  • Decode token                 │
│  • Verify signature             │
│  • Extract user payload         │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Authorization Check            │
│  • Verify user role             │
│  • Check resource ownership     │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Business Logic Execution       │
│  • Query database               │
│  • Process data                 │
│  • Create/Update/Delete         │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Pydantic Schema Validation     │
│  • Validate response data       │
│  • Serialize to JSON            │
└────────────┬────────────────────┘
             │
             ▼
      JSON Response
```

**Request Processing Pipeline:**
1. **Client Side**: Axios adds JWT token to headers
2. **CORS**: Cross-origin request validation
3. **Routing**: HTTP method and path matching
4. **Dependency Injection**: Database session and user extraction
5. **Authentication**: JWT token validation
6. **Authorization**: Role and ownership verification
7. **Business Logic**: Database operations and processing
8. **Validation**: Response data validation with Pydantic
9. **Response**: JSON data returned to client

---

## Summary

These diagrams illustrate the complete architecture and data flow of the Blog App:

- **Layered Architecture**: Clean separation of client, application, and data layers
- **Authentication Security**: JWT-based token authentication with proper validation
- **Content Moderation**: Admin approval workflow ensures quality control
- **User Experience**: Intuitive journey from landing to content creation
- **Data Integrity**: Well-defined database relationships with constraints
- **Component Organization**: Hierarchical structure with context management
- **Request Security**: Multi-layer validation and authorization pipeline

For implementation details, refer to the main [README.md](./README.md) file.
