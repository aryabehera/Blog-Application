# Blog App Frontend

A modern, responsive React + TypeScript frontend for the Blog App with full CRUD functionality.

## Features

- **User Authentication**: Sign up and login with JWT tokens
- **Post Management**: Create, read, update, and delete posts
- **Admin Dashboard**: Approve/reject posts with pending, approved, and rejected views
- **Role-Based Access**: Different interfaces for users and admins
- **Responsive Design**: Beautiful gradient UI that works on all devices

## Tech Stack

- React 18
- TypeScript
- Vite (Build tool)
- React Router (Navigation)
- Axios (API calls)

## Setup Instructions

1. Navigate to the Frontend directory:
   ```
   cd Frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Start the development server:
   ```
   npm run dev
   ```

4. The app will be available at `http://localhost:3000`

## API Configuration

The frontend is configured to connect to the backend at `http://localhost:8000`. If your backend runs on a different port, update the `API_BASE_URL` in `src/services/api.ts`.

## Available Routes

- `/` - Home page with welcome message
- `/login` - User login
- `/signup` - User registration
- `/posts` - View all posts
- `/posts/:id` - View single post details
- `/posts/create` - Create new post (authenticated users)
- `/posts/edit/:id` - Edit existing post (post author only)
- `/admin` - Admin dashboard (admin users only)

## User Roles

- **User**: Can create, edit, and delete their own posts
- **Admin**: Can approve/reject posts and access admin dashboard

## Build for Production

```
npm run build
```

The production build will be in the `dist` folder.
