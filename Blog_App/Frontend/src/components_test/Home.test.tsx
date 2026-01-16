import { describe, it, expect } from 'vitest';
import { render, screen } from './test-utils';
import Home from '../components/Home';

describe('Home Component', () => {
  it('renders welcome heading', () => {
    render(<Home />);
    
    expect(screen.getByRole('heading', { name: /welcome to blog app/i })).toBeInTheDocument();
  });

  it('renders hero subtitle', () => {
    render(<Home />);
    
    expect(screen.getByText(/share your thoughts, connect with others/i)).toBeInTheDocument();
  });

  it('renders Browse Posts button with correct link', () => {
    render(<Home />);
    
    const browseLink = screen.getByRole('link', { name: /browse posts/i });
    expect(browseLink).toHaveAttribute('href', '/posts');
  });

  it('renders Get Started button with correct link', () => {
    render(<Home />);
    
    const getStartedLink = screen.getByRole('link', { name: /get started/i });
    expect(getStartedLink).toHaveAttribute('href', '/signup');
  });

  it('renders all feature cards', () => {
    render(<Home />);
    
    expect(screen.getByRole('heading', { name: /create posts/i })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: /engage/i })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: /moderated/i })).toBeInTheDocument();
  });

  it('displays feature descriptions', () => {
    render(<Home />);
    
    expect(screen.getByText(/share your ideas and stories/i)).toBeInTheDocument();
    expect(screen.getByText(/read and discover content/i)).toBeInTheDocument();
    expect(screen.getByText(/admin-approved content/i)).toBeInTheDocument();
  });
});
