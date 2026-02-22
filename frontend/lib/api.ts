const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

export interface User {
  id: number;
  email: string;
  role: "Agent" | "Manager" | "CXO" | "Admin";
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

export interface Call {
  call_id: number;
  status: string;
  template_id?: number;
  duration_seconds?: number;
  processed_at?: string;
}

export interface EvaluationResult {
  call_id: number;
  overall_score?: number;
  summary?: string;
  compliance_flags?: Record<string, any>;
  full_json_output?: Record<string, any>;
}

export interface ScoringTemplate {
  template_id: number;
  name: string;
  system_prompt: string;
  json_schema: Record<string, any>;
  created_at: string;
}

export interface DashboardMetrics {
  total_calls: number;
  completed_calls: number;
  average_score: number;
  calls_today: number;
  calls_this_week: number;
}

class ApiClient {
  private baseUrl: string;
  private token: string | null = null;

  constructor() {
    this.baseUrl = API_BASE;
    if (typeof window !== "undefined") {
      this.token = localStorage.getItem("auth_token");
    }
  }

  setToken(token: string | null) {
    this.token = token;
    if (typeof window !== "undefined") {
      if (token) {
        localStorage.setItem("auth_token", token);
      } else {
        localStorage.removeItem("auth_token");
      }
    }
  }

  private getToken(): string | null {
    if (this.token) return this.token;
    if (typeof window !== "undefined") {
      const stored = localStorage.getItem("auth_token");
      if (stored) this.token = stored;
      return stored;
    }
    return null;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;
    const headers: HeadersInit = {
      "Content-Type": "application/json",
      ...options.headers,
    };

    const token = this.getToken();
    if (token) {
      headers["Authorization"] = `Bearer ${token}`;
    }

    const response = await fetch(url, {
      ...options,
      headers,
    });

    if (!response.ok) {
      if (response.status === 401) {
        this.setToken(null);
        throw new Error("Unauthorized");
      }
      const error = await response.json().catch(() => ({ detail: "Unknown error" }));
      throw new Error(error.detail || `HTTP ${response.status}`);
    }

    return response.json();
  }

  async login(email: string, password: string): Promise<TokenResponse> {
    const formData = new URLSearchParams();
    formData.append("username", email);
    formData.append("password", password);

    const url = `${this.baseUrl}/api/token`;
    
    try {
      const response = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
        },
        body: formData,
      });

      if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: "Login failed" }));
        throw new Error(error.detail || `Login failed: ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      this.setToken(data.access_token);
      return data;
    } catch (err: any) {
      // Enhanced error handling for network issues
      if (err.message.includes("Failed to fetch") || err.name === "TypeError") {
        throw new Error(
          `Cannot connect to backend at ${this.baseUrl}. ` +
          `Please make sure the backend is running. ` +
          `Check: http://localhost:8000/docs`
        );
      }
      throw err;
    }
  }

  async getCurrentUser(): Promise<User> {
    return this.request<User>("/api/users/me");
  }

  async uploadCall(file: File, templateId: number): Promise<Call> {
    const formData = new FormData();
    formData.append("file", file);
    formData.append("template_id", templateId.toString());

    const url = `${this.baseUrl}/api/upload?template_id=${templateId}`;
    const headers: HeadersInit = {};
    const token = this.getToken();
    if (token) {
      headers["Authorization"] = `Bearer ${token}`;
    }

    const response = await fetch(url, {
      method: "POST",
      headers,
      body: formData,
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: "Upload failed" }));
      throw new Error(error.detail || "Upload failed");
    }

    return response.json();
  }

  async getCall(callId: number): Promise<Call> {
    return this.request<Call>(`/api/calls/${callId}`);
  }

  async getCallResults(callId: number): Promise<EvaluationResult | null> {
    return this.request<EvaluationResult | null>(`/api/calls/${callId}/results`);
  }

  async getTemplates(): Promise<ScoringTemplate[]> {
    return this.request<ScoringTemplate[]>("/api/templates");
  }

  async getDashboardMetrics(): Promise<DashboardMetrics> {
    return this.request<DashboardMetrics>("/api/dashboard/metrics");
  }

  async getMyCalls(): Promise<Call[]> {
    return this.request<Call[]>("/api/calls/my");
  }
}

export const api = new ApiClient();
