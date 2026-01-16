export interface User {
  id: number;
  username: string;
  email: string;
  role: string;
  is_admin: boolean;
}

export interface Post {
  id: number;
  title: string;
  content: string;
  author: string;
  status: string;
}

export interface UserCreate {
  username: string;
  email: string;
  password: string;
  role: string;
}

export interface UserLogin {
  username: string;
  password: string;
}

export interface PostCreate {
  title: string;
  content: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: {
    id: number;
    username: string;
    role: string;
  };
}
