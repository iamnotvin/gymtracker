const API_BASE_URL = 'http://localhost:5000/api';

class ApiClient {
  constructor() {
    this.token = localStorage.getItem('access_token');
  }

  setToken(token) {
    this.token = token;
    if (token) {
      localStorage.setItem('access_token', token);
    } else {
      localStorage.removeItem('access_token');
    }
  }

  getHeaders() {
    const headers = {
      'Content-Type': 'application/json',
    };
    
    if (this.token) {
      headers.Authorization = `Bearer ${this.token}`;
    }
    
    return headers;
  }

  async request(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const config = {
      headers: this.getHeaders(),
      ...options,
    };

    try {
      const response = await fetch(url, config);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || `HTTP error! status: ${response.status}`);
      }

      return data;
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  }

  // Authentication endpoints
  async register(userData) {
    return this.request('/auth/register', {
      method: 'POST',
      body: JSON.stringify(userData),
    });
  }

  async login(credentials) {
    return this.request('/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });
  }

  async getProfile() {
    return this.request('/auth/profile');
  }

  async updateProfile(profileData) {
    return this.request('/auth/profile', {
      method: 'PUT',
      body: JSON.stringify(profileData),
    });
  }

  async changePassword(passwordData) {
    return this.request('/auth/change-password', {
      method: 'POST',
      body: JSON.stringify(passwordData),
    });
  }

  // Gym endpoints
  async getGyms() {
    return this.request('/gyms');
  }

  async createGym(gymData) {
    return this.request('/gyms', {
      method: 'POST',
      body: JSON.stringify(gymData),
    });
  }

  async getGym(gymId) {
    return this.request(`/gyms/${gymId}`);
  }

  async updateGym(gymId, gymData) {
    return this.request(`/gyms/${gymId}`, {
      method: 'PUT',
      body: JSON.stringify(gymData),
    });
  }

  async getGymMembers(gymId) {
    return this.request(`/gyms/${gymId}/members`);
  }

  // Membership endpoints
  async getMemberships() {
    return this.request('/memberships');
  }

  async createMembership(membershipData) {
    return this.request('/gyms/1/memberships', {
      method: 'POST',
      body: JSON.stringify(membershipData),
    });
  }

  async updateMembership(membershipId, membershipData) {
    return this.request(`/memberships/${membershipId}`, {
      method: 'PUT',
      body: JSON.stringify(membershipData),
    });
  }

  // Workout endpoints
  async getWorkouts(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const endpoint = queryString ? `/workouts?${queryString}` : '/workouts';
    return this.request(endpoint);
  }

  async createWorkout(workoutData) {
    return this.request('/workouts', {
      method: 'POST',
      body: JSON.stringify(workoutData),
    });
  }

  async getWorkout(workoutId) {
    return this.request(`/workouts/${workoutId}`);
  }

  async updateWorkout(workoutId, workoutData) {
    return this.request(`/workouts/${workoutId}`, {
      method: 'PUT',
      body: JSON.stringify(workoutData),
    });
  }

  async deleteWorkout(workoutId) {
    return this.request(`/workouts/${workoutId}`, {
      method: 'DELETE',
    });
  }

  // Fitness goals endpoints
  async getFitnessGoals() {
    return this.request('/goals');
  }

  async createFitnessGoal(goalData) {
    return this.request('/goals', {
      method: 'POST',
      body: JSON.stringify(goalData),
    });
  }

  async updateFitnessGoal(goalId, goalData) {
    return this.request(`/goals/${goalId}`, {
      method: 'PUT',
      body: JSON.stringify(goalData),
    });
  }

  // Workout stats
  async getWorkoutStats(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const endpoint = queryString ? `/stats?${queryString}` : '/stats';
    return this.request(endpoint);
  }

  // Health check
  async healthCheck() {
    return this.request('/health');
  }
}

export const apiClient = new ApiClient();

