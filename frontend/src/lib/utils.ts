import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatCurrency(amount: string | number, currency: string): string {
  const value = typeof amount === "string" ? parseFloat(amount) : amount;
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency,
    maximumFractionDigits: 0,
  }).format(value);
}

export function buildEmployeeQueryParams(filters: {
  page?: number;
  page_size?: number;
  search?: string;
  country?: string;
  department?: string;
  min_salary?: string;
  max_salary?: string;
}): string {
  const params = new URLSearchParams();
  if (filters.page) params.set("page", String(filters.page));
  if (filters.page_size) params.set("page_size", String(filters.page_size));
  if (filters.search) params.set("search", filters.search);
  if (filters.country) params.set("country", filters.country);
  if (filters.department) params.set("department", filters.department);
  if (filters.min_salary) params.set("min_salary", filters.min_salary);
  if (filters.max_salary) params.set("max_salary", filters.max_salary);
  return params.toString();
}
