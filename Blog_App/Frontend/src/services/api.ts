import axios from 'axios';
import { UserCreate, UserLogin, PostCreate, AuthResponse, Post, User } from '../types';

const API_BASE_URL = 'http://localhost:8001';

const api = axios.create({
  baseURL: API_BASE_URL,
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authAPI = {
  signup: async (userData: UserCreate): Promise<User> => {
    const response = await api.post('/signup/', userData);
    return response.data;
  },

  login: async (credentials: UserLogin): Promise<AuthResponse> => {
    const formData = new FormData();
    formData.append('username', credentials.username);
    formData.append('password', credentials.password);
    const response = await api.post('/login/', formData);
    return response.data;
  },
};

export const postsAPI = {
  getAllPosts: async (): Promise<Post[]> => {
    const response = await api.get('/posts/');
    return response.data;
  },

  getPostById: async (postId: number): Promise<Post> => {
    const response = await api.get(`/posts/${postId}`);
    return response.data;
  },

  createPost: async (postData: PostCreate): Promise<Post> => {
    const response = await api.post('/posts/', postData);
    return response.data;
  },

  updatePost: async (postId: number, postData: PostCreate): Promise<Post> => {
    const response = await api.put(`/posts/${postId}`, postData);
    return response.data;
  },

  deletePost: async (postId: number): Promise<void> => {
    await api.delete(`/posts/${postId}`);
  },
};

export const usersAPI = {
  getAllUsers: async (): Promise<User[]> => {
    const response = await api.get('/users/');
    return response.data;
  },
};

export const adminAPI = {
  getPendingPosts: async (): Promise<Post[]> => {
    const response = await api.get('/admin/posts/pending');
    return response.data;
  },

  getApprovedPosts: async (): Promise<Post[]> => {
    const response = await api.get('/admin/posts/approved');
    return response.data;
  },

  getRejectedPosts: async (): Promise<Post[]> => {
    const response = await api.get('/admin/posts/rejected');
    return response.data;
  },

  approvePost: async (postId: number): Promise<void> => {
    await api.post(`/admin/posts/${postId}/approve`);
  },

  rejectPost: async (postId: number): Promise<void> => {
    await api.post(`/admin/posts/${postId}/reject`);
  },

  getPostDetails: async (postId: number): Promise<Post> => {
    const response = await api.get(`/admin/posts/${postId}`);
    return response.data;
  },
};

export default api;
