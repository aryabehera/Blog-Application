import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import '../styles/Navbar.css';

const Navbar: React.FC = () => {
  const { isAuthenticated, user, logout, isAdmin } = useAuth();

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-logo">
          Blog App
        </Link>
        <ul className="navbar-menu">
          <li><Link to="/posts">Posts</Link></li>
          {isAuthenticated ? (
            <>
              <li><Link to="/posts/create">Create Post</Link></li>
              {isAdmin && <li><Link to="/admin">Admin Dashboard</Link></li>}
              <li className="navbar-user">
                <span>Hello, {user?.username}</span>
              </li>
              <li>
                <button onClick={logout} className="btn-logout">
                  Logout
                </button>
              </li>
            </>
          ) : (
            <>
              <li><Link to="/login">Login</Link></li>
              <li><Link to="/signup">Sign Up</Link></li>
            </>
          )}
        </ul>
      </div>
    </nav>
  );
};

export default Navbar;
