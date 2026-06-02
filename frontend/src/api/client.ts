const API_BASE = import.meta.env.VITE_API_URL ?? "";

export interface Employee {
  id: number;
  full_name: string;
  email: string;
  country: string;
  department: string;
  job_title: string;
  salary: string;
  currency: string;
  created_at: string;
  updated_at: string;
}

export interface EmployeeList {
  items: Employee[];
  total: number;
  page: number;
  page_size: number;
}

export interface AnalyticsSummary {
  total_payroll: string;
  avg_salary: string;
  median_salary: string;
  min_salary: string;
  max_salary: string;
  headcount: number;
}

export interface CountryAnalytics {
  country: string;
  avg_salary: string;
  headcount: number;
}

export interface DepartmentAnalytics {
  department: string;
  avg_salary: string;
}

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...options?.headers },
    ...options,
  });
  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail ?? response.statusText);
  }
  if (response.status === 204) return undefined as T;
  return response.json();
}

export const api = {
  getSummary: () => request<AnalyticsSummary>("/api/analytics/summary"),
  getByCountry: () => request<CountryAnalytics[]>("/api/analytics/by-country"),
  getByDepartment: () =>
    request<DepartmentAnalytics[]>("/api/analytics/by-department"),
  listEmployees: (params: string) =>
    request<EmployeeList>(`/api/employees?${params}`),
  getEmployee: (id: number) => request<Employee>(`/api/employees/${id}`),
  createEmployee: (data: Omit<Employee, "id" | "created_at" | "updated_at">) =>
    request<Employee>("/api/employees", {
      method: "POST",
      body: JSON.stringify(data),
    }),
  updateEmployee: (id: number, data: Partial<Employee>) =>
    request<Employee>(`/api/employees/${id}`, {
      method: "PUT",
      body: JSON.stringify(data),
    }),
  deleteEmployee: (id: number) =>
    request<void>(`/api/employees/${id}`, { method: "DELETE" }),
};
