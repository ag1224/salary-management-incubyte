import { describe, expect, it } from "vitest";
import { buildEmployeeQueryParams, formatCurrency } from "./utils";

describe("formatCurrency", () => {
  it("formats USD", () => {
    expect(formatCurrency(120000, "USD")).toContain("$");
  });

  it("formats GBP", () => {
    expect(formatCurrency(70000, "GBP")).toMatch(/£|GBP/);
  });

  it("formats INR", () => {
    expect(formatCurrency(1500000, "INR")).toBeTruthy();
  });
});

describe("buildEmployeeQueryParams", () => {
  it("builds query string from filters", () => {
    const qs = buildEmployeeQueryParams({
      page: 2,
      search: "alice",
      country: "US",
      department: "Engineering",
      min_salary: "50000",
      max_salary: "100000",
    });
    expect(qs).toContain("page=2");
    expect(qs).toContain("search=alice");
    expect(qs).toContain("country=US");
    expect(qs).toContain("department=Engineering");
    expect(qs).toContain("min_salary=50000");
    expect(qs).toContain("max_salary=100000");
  });
});
