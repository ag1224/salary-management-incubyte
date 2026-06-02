import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "@/api/client";
import { buildEmployeeQueryParams, formatCurrency } from "@/lib/utils";

const COUNTRIES = ["US", "UK", "IN", "DE", "AU"];
const DEPARTMENTS = [
  "Engineering",
  "Sales",
  "Marketing",
  "HR",
  "Finance",
  "Operations",
];

export default function Employees() {
  const [page, setPage] = useState(1);
  const [search, setSearch] = useState("");
  const [debouncedSearch, setDebouncedSearch] = useState("");
  const [country, setCountry] = useState("");
  const [department, setDepartment] = useState("");
  const [editingId, setEditingId] = useState<number | null>(null);
  const [editSalary, setEditSalary] = useState("");
  const queryClient = useQueryClient();

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedSearch(search), 300);
    return () => clearTimeout(timer);
  }, [search]);

  const queryParams = buildEmployeeQueryParams({
    page,
    page_size: 50,
    search: debouncedSearch || undefined,
    country: country || undefined,
    department: department || undefined,
  });

  const { data, isLoading } = useQuery({
    queryKey: ["employees", queryParams],
    queryFn: () => api.listEmployees(queryParams),
  });

  const updateMutation = useMutation({
    mutationFn: ({ id, salary }: { id: number; salary: string }) =>
      api.updateEmployee(id, { salary }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["employees"] });
      setEditingId(null);
    },
  });

  const totalPages = data ? Math.ceil(data.total / data.page_size) : 1;

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Employees</h1>
      <div className="flex flex-wrap gap-3">
        <input
          className="rounded border px-3 py-2 text-sm"
          placeholder="Search by name..."
          value={search}
          onChange={(e) => {
            setSearch(e.target.value);
            setPage(1);
          }}
        />
        <select
          className="rounded border px-3 py-2 text-sm"
          value={country}
          onChange={(e) => {
            setCountry(e.target.value);
            setPage(1);
          }}
        >
          <option value="">All countries</option>
          {COUNTRIES.map((c) => (
            <option key={c} value={c}>
              {c}
            </option>
          ))}
        </select>
        <select
          className="rounded border px-3 py-2 text-sm"
          value={department}
          onChange={(e) => {
            setDepartment(e.target.value);
            setPage(1);
          }}
        >
          <option value="">All departments</option>
          {DEPARTMENTS.map((d) => (
            <option key={d} value={d}>
              {d}
            </option>
          ))}
        </select>
      </div>
      {isLoading ? (
        <p>Loading...</p>
      ) : (
        <div className="overflow-x-auto rounded-lg border bg-white shadow-sm">
          <table className="min-w-full text-sm">
            <thead className="bg-slate-100 text-left">
              <tr>
                <th className="px-4 py-3">Name</th>
                <th className="px-4 py-3">Country</th>
                <th className="px-4 py-3">Department</th>
                <th className="px-4 py-3">Salary</th>
                <th className="px-4 py-3">Actions</th>
              </tr>
            </thead>
            <tbody>
              {data?.items.map((emp) => (
                <tr key={emp.id} className="border-t">
                  <td className="px-4 py-3">
                    <Link
                      className="text-blue-600 hover:underline"
                      to={`/employees/${emp.id}`}
                    >
                      {emp.full_name}
                    </Link>
                  </td>
                  <td className="px-4 py-3">{emp.country}</td>
                  <td className="px-4 py-3">{emp.department}</td>
                  <td className="px-4 py-3">
                    {editingId === emp.id ? (
                      <input
                        className="w-28 rounded border px-2 py-1"
                        value={editSalary}
                        onChange={(e) => setEditSalary(e.target.value)}
                      />
                    ) : (
                      formatCurrency(emp.salary, emp.currency)
                    )}
                  </td>
                  <td className="px-4 py-3">
                    {editingId === emp.id ? (
                      <button
                        className="text-blue-600 hover:underline"
                        onClick={() =>
                          updateMutation.mutate({
                            id: emp.id,
                            salary: editSalary,
                          })
                        }
                      >
                        Save
                      </button>
                    ) : (
                      <button
                        className="text-blue-600 hover:underline"
                        onClick={() => {
                          setEditingId(emp.id);
                          setEditSalary(emp.salary);
                        }}
                      >
                        Edit salary
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      <div className="flex items-center gap-4">
        <button
          className="rounded border px-3 py-1 disabled:opacity-50"
          disabled={page <= 1}
          onClick={() => setPage((p) => p - 1)}
        >
          Previous
        </button>
        <span>
          Page {page} of {totalPages} ({data?.total ?? 0} total)
        </span>
        <button
          className="rounded border px-3 py-1 disabled:opacity-50"
          disabled={page >= totalPages}
          onClick={() => setPage((p) => p + 1)}
        >
          Next
        </button>
      </div>
    </div>
  );
}
