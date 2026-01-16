import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { postsAPI } from '../services/api';
import { Post } from '../types';
import { useAuth } from '../context/AuthContext';
import '../styles/Posts.css';

const PostDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [post, setPost] = useState<Post | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const navigate = useNavigate();
  const { user } = useAuth();

  useEffect(() => {
    if (id) {
      fetchPost(parseInt(id));
    }
  }, [id]);

  const fetchPost = async (postId: number) => {
    try {
      const data = await postsAPI.getPostById(postId);
      setPost(data);
    } catch (err: any) {
      setError('Failed to fetch post');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async () => {
    if (post && window.confirm('Are you sure you want to delete this post?')) {
      try {
        await postsAPI.deletePost(post.id);
        navigate('/posts');
      } catch (err: any) {
        alert('Failed to delete post');
      }
    }
  };

  const handleEdit = () => {
    navigate(`/posts/edit/${post?.id}`);
  };

  if (loading) return <div className="loading">Loading post...</div>;
  if (error) return <div className="error-message">{error}</div>;
  if (!post) return <div className="error-message">Post not found</div>;

  const isAuthor = user?.username === post.author;

  return (
    <div className="post-detail-container">
      <div className="post-detail-card">
        <h1>{post.title}</h1>
        <div className="post-meta">
          <span className="post-author">By {post.author}</span>
          <span className={`post-status status-${post.status}`}>{post.status}</span>
        </div>
        <div className="post-content-full">{post.content}</div>
        <div className="post-actions">
          <button onClick={() => navigate('/posts')} className="btn-secondary">
            Back to Posts
          </button>
          {isAuthor && (
            <>
              <button onClick={handleEdit} className="btn-primary">
                Edit
              </button>
              <button onClick={handleDelete} className="btn-danger">
                Delete
              </button>
            </>
          )}
        </div>
      </div>
    </div>
  );
};

export default PostDetail;
