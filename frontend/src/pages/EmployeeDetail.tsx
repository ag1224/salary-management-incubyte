import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { FormEvent, useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { api } from "@/api/client";

export default function EmployeeDetail() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const employeeId = Number(id);

  const { data, isLoading } = useQuery({
    queryKey: ["employee", employeeId],
    queryFn: () => api.getEmployee(employeeId),
    enabled: !Number.isNaN(employeeId),
  });

  const [form, setForm] = useState({
    full_name: "",
    email: "",
    country: "",
    department: "",
    job_title: "",
    salary: "",
    currency: "",
  });

  useEffect(() => {
    if (data) {
      setForm({
        full_name: data.full_name,
        email: data.email,
        country: data.country,
        department: data.department,
        job_title: data.job_title,
        salary: data.salary,
        currency: data.currency,
      });
    }
  }, [data]);

  const updateMutation = useMutation({
    mutationFn: () => api.updateEmployee(employeeId, form),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["employee", employeeId] });
      queryClient.invalidateQueries({ queryKey: ["employees"] });
    },
  });

  const deleteMutation = useMutation({
    mutationFn: () => api.deleteEmployee(employeeId),
    onSuccess: () => navigate("/employees"),
  });

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    updateMutation.mutate();
  };

  if (isLoading) return <p>Loading...</p>;
  if (!data) return <p>Employee not found</p>;

  return (
    <div className="max-w-xl space-y-6">
      <h1 className="text-2xl font-bold">Employee Detail</h1>
      <form onSubmit={handleSubmit} className="space-y-4 rounded-lg border bg-white p-6">
        {(
          [
            ["full_name", "Full Name"],
            ["email", "Email"],
            ["country", "Country"],
            ["department", "Department"],
            ["job_title", "Job Title"],
            ["salary", "Salary"],
            ["currency", "Currency"],
          ] as const
        ).map(([key, label]) => (
          <div key={key}>
            <label className="mb-1 block text-sm font-medium">{label}</label>
            <input
              className="w-full rounded border px-3 py-2"
              value={form[key]}
              onChange={(e) => setForm({ ...form, [key]: e.target.value })}
            />
          </div>
        ))}
        <div className="flex gap-3">
          <button
            type="submit"
            className="rounded bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
          >
            Save
          </button>
          <button
            type="button"
            className="rounded border border-red-300 px-4 py-2 text-red-600"
            onClick={() => {
              if (confirm("Delete this employee?")) deleteMutation.mutate();
            }}
          >
            Delete
          </button>
        </div>
        {updateMutation.isError && (
          <p className="text-sm text-red-600">{String(updateMutation.error)}</p>
        )}
      </form>
    </div>
  );
}
