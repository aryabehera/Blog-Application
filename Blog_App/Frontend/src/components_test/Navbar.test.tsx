import { describe, it, expect } from 'vitest';
import { render, screen } from './test-utils';
import Navbar from '../components/Navbar';

describe('Navbar Component', () => {
  it('renders navbar with logo', () => {
    render(<Navbar />);
    
    expect(screen.getByText(/blog app/i)).toBeInTheDocument();
  });

  it('renders Posts link', () => {
    render(<Navbar />);
    
    const postsLink = screen.getByRole('link', { name: /^posts$/i });
    expect(postsLink).toHaveAttribute('href', '/posts');
  });

  it('renders Login and Sign Up links when not authenticated', () => {
    render(<Navbar />);
    
    expect(screen.getByRole('link', { name: /login/i })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /sign up/i })).toBeInTheDocument();
  });

  it('shows Create Post link when authenticated', () => {
    localStorage.setItem('token', 'mock-token');
    localStorage.setItem('user', JSON.stringify({ id: 1, username: 'testuser', role: 'user' }));
    
    render(<Navbar />);
    
    expect(screen.getByRole('link', { name: /create post/i })).toBeInTheDocument();
  });

  it('shows Admin Dashboard link when user is admin', () => {
    localStorage.setItem('token', 'mock-token');
    localStorage.setItem('user', JSON.stringify({ id: 2, username: 'admin', role: 'admin' }));
    
    render(<Navbar />);
    
    expect(screen.getByRole('link', { name: /admin dashboard/i })).toBeInTheDocument();
  });

  it('shows username when authenticated', () => {
    localStorage.setItem('token', 'mock-token');
    localStorage.setItem('user', JSON.stringify({ id: 1, username: 'testuser', role: 'user' }));
    
    render(<Navbar />);
    
    expect(screen.getByText(/hello, testuser/i)).toBeInTheDocument();
  });

  it('shows Logout button when authenticated', () => {
    localStorage.setItem('token', 'mock-token');
    localStorage.setItem('user', JSON.stringify({ id: 1, username: 'testuser', role: 'user' }));
    
    render(<Navbar />);
    
    expect(screen.getByRole('button', { name: /logout/i })).toBeInTheDocument();
  });

  it('does not show Admin Dashboard link for regular users', () => {
    localStorage.setItem('token', 'mock-token');
    localStorage.setItem('user', JSON.stringify({ id: 1, username: 'testuser', role: 'user' }));
    
    render(<Navbar />);
    
    expect(screen.queryByRole('link', { name: /admin dashboard/i })).not.toBeInTheDocument();
  });
});
