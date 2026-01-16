import React from 'react';
import { Link } from 'react-router-dom';
import '../styles/Home.css';

const Home: React.FC = () => {
  return (
    <div className="home-container">
      <div className="hero-section">
        <h1>Welcome to Blog App</h1>
        <p className="hero-subtitle">
          Share your thoughts, connect with others, and explore amazing content
        </p>
        <div className="hero-buttons">
          <Link to="/posts" className="btn-primary">
            Browse Posts
          </Link>
          <Link to="/signup" className="btn-secondary">
            Get Started
          </Link>
        </div>
      </div>
      <div className="features-section">
        <div className="feature-card">
          <h3>Create Posts</h3>
          <p>Share your ideas and stories with the community</p>
        </div>
        <div className="feature-card">
          <h3>Engage</h3>
          <p>Read and discover content from other authors</p>
        </div>
        <div className="feature-card">
          <h3>Moderated</h3>
          <p>Admin-approved content ensures quality discussions</p>
        </div>
      </div>
    </div>
  );
};

export default Home;
