import { useQuery } from "@tanstack/react-query";
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { api } from "@/api/client";
import { Card, CardTitle, CardValue } from "@/components/ui/card";
import { formatCurrency } from "@/lib/utils";

export default function Dashboard() {
  const { data: summary, isLoading } = useQuery({
    queryKey: ["analytics-summary"],
    queryFn: api.getSummary,
  });
  const { data: byCountry } = useQuery({
    queryKey: ["analytics-country"],
    queryFn: api.getByCountry,
  });
  const { data: byDepartment } = useQuery({
    queryKey: ["analytics-department"],
    queryFn: api.getByDepartment,
  });

  if (isLoading) return <p>Loading dashboard...</p>;

  const countryChart = (byCountry ?? []).map((c) => ({
    name: c.country,
    avg: parseFloat(c.avg_salary),
    headcount: c.headcount,
  }));
  const deptChart = (byDepartment ?? []).map((d) => ({
    name: d.department,
    avg: parseFloat(d.avg_salary),
  }));

  return (
    <div className="space-y-8">
      <h1 className="text-2xl font-bold">Pay Insights Dashboard</h1>
      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardTitle>Total Payroll</CardTitle>
          <CardValue>
            {summary
              ? formatCurrency(summary.total_payroll, "USD")
              : "—"}
          </CardValue>
        </Card>
        <Card>
          <CardTitle>Average Salary</CardTitle>
          <CardValue>
            {summary ? formatCurrency(summary.avg_salary, "USD") : "—"}
          </CardValue>
        </Card>
        <Card>
          <CardTitle>Headcount</CardTitle>
          <CardValue>{summary?.headcount ?? 0}</CardValue>
        </Card>
      </div>
      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <h2 className="mb-4 font-semibold">Avg Salary by Country</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={countryChart}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="avg" fill="#3b82f6" />
            </BarChart>
          </ResponsiveContainer>
        </Card>
        <Card>
          <h2 className="mb-4 font-semibold">Avg Salary by Department</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={deptChart}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="avg" fill="#10b981" />
            </BarChart>
          </ResponsiveContainer>
        </Card>
      </div>
    </div>
  );
}
