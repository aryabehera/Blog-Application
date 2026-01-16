import React, { useState, useEffect } from 'react';
import { postsAPI } from '../services/api';
import { Post } from '../types';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import '../styles/Posts.css';

const PostList: React.FC = () => {
  const [posts, setPosts] = useState<Post[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const navigate = useNavigate();
  const { isAuthenticated } = useAuth();

  useEffect(() => {
    fetchPosts();
  }, []);

  const fetchPosts = async () => {
    try {
      const data = await postsAPI.getAllPosts();
      setPosts(data);
    } catch (err: any) {
      setError('Failed to fetch posts');
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="loading">Loading posts...</div>;
  if (error) return <div className="error-message">{error}</div>;

  return (
    <div className="posts-container">
      <div className="posts-header">
        <h1>All Posts</h1>
        {isAuthenticated && (
          <button onClick={() => navigate('/posts/create')} className="btn-primary">
            Create New Post
          </button>
        )}
      </div>
      <div className="posts-grid">
        {posts.length === 0 ? (
          <p className="no-posts">No posts available yet.</p>
        ) : (
          posts.map((post) => (
            <div key={post.id} className="post-card">
              <h3>{post.title}</h3>
              <p className="post-content">{post.content.substring(0, 150)}...</p>
              <div className="post-meta">
                <span className="post-author">By {post.author}</span>
                <span className={`post-status status-${post.status}`}>{post.status}</span>
              </div>
              <button onClick={() => navigate(`/posts/${post.id}`)} className="btn-secondary">
                Read More
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default PostList;
