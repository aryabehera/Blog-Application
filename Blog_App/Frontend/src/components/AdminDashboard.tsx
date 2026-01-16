import React, { useState, useEffect } from 'react';
import { adminAPI } from '../services/api';
import { Post } from '../types';
import '../styles/Admin.css';

const AdminDashboard: React.FC = () => {
  const [pendingPosts, setPendingPosts] = useState<Post[]>([]);
  const [approvedPosts, setApprovedPosts] = useState<Post[]>([]);
  const [rejectedPosts, setRejectedPosts] = useState<Post[]>([]);
  const [activeTab, setActiveTab] = useState<'pending' | 'approved' | 'rejected'>('pending');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchPosts();
  }, []);

  const fetchPosts = async () => {
    try {
      const [pending, approved, rejected] = await Promise.all([
        adminAPI.getPendingPosts(),
        adminAPI.getApprovedPosts(),
        adminAPI.getRejectedPosts(),
      ]);
      setPendingPosts(pending);
      setApprovedPosts(approved);
      setRejectedPosts(rejected);
    } catch (err: any) {
      setError('Failed to fetch posts');
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (postId: number) => {
    try {
      await adminAPI.approvePost(postId);
      await fetchPosts();
    } catch (err: any) {
      alert('Failed to approve post');
    }
  };

  const handleReject = async (postId: number) => {
    try {
      await adminAPI.rejectPost(postId);
      await fetchPosts();
    } catch (err: any) {
      alert('Failed to reject post');
    }
  };

  const renderPosts = (posts: Post[], showActions: boolean = false) => {
    if (posts.length === 0) {
      return <p className="no-posts">No posts in this category.</p>;
    }

    return (
      <div className="admin-posts-grid">
        {posts.map((post) => (
          <div key={post.id} className="admin-post-card">
            <h3>{post.title}</h3>
            <p className="post-content">{post.content.substring(0, 150)}...</p>
            <div className="post-meta">
              <span className="post-author">By {post.author}</span>
              <span className={`post-status status-${post.status}`}>{post.status}</span>
            </div>
            {showActions && (
              <div className="admin-actions">
                <button onClick={() => handleApprove(post.id)} className="btn-approve">
                  Approve
                </button>
                <button onClick={() => handleReject(post.id)} className="btn-reject">
                  Reject
                </button>
              </div>
            )}
          </div>
        ))}
      </div>
    );
  };

  if (loading) return <div className="loading">Loading dashboard...</div>;
  if (error) return <div className="error-message">{error}</div>;

  return (
    <div className="admin-container">
      <h1>Admin Dashboard</h1>
      <div className="admin-stats">
        <div className="stat-card">
          <h3>{pendingPosts.length}</h3>
          <p>Pending Posts</p>
        </div>
        <div className="stat-card">
          <h3>{approvedPosts.length}</h3>
          <p>Approved Posts</p>
        </div>
        <div className="stat-card">
          <h3>{rejectedPosts.length}</h3>
          <p>Rejected Posts</p>
        </div>
      </div>

      <div className="admin-tabs">
        <button
          className={`tab-button ${activeTab === 'pending' ? 'active' : ''}`}
          onClick={() => setActiveTab('pending')}
        >
          Pending ({pendingPosts.length})
        </button>
        <button
          className={`tab-button ${activeTab === 'approved' ? 'active' : ''}`}
          onClick={() => setActiveTab('approved')}
        >
          Approved ({approvedPosts.length})
        </button>
        <button
          className={`tab-button ${activeTab === 'rejected' ? 'active' : ''}`}
          onClick={() => setActiveTab('rejected')}
        >
          Rejected ({rejectedPosts.length})
        </button>
      </div>

      <div className="admin-content">
        {activeTab === 'pending' && renderPosts(pendingPosts, true)}
        {activeTab === 'approved' && renderPosts(approvedPosts)}
        {activeTab === 'rejected' && renderPosts(rejectedPosts)}
      </div>
    </div>
  );
};

export default AdminDashboard;
