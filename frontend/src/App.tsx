import { Link, Route, Routes } from "react-router-dom";
import Dashboard from "./pages/Dashboard";
import Employees from "./pages/Employees";
import EmployeeDetail from "./pages/EmployeeDetail";

export default function App() {
  return (
    <div className="min-h-screen">
      <nav className="border-b bg-white px-6 py-4 shadow-sm">
        <div className="mx-auto flex max-w-7xl items-center gap-6">
          <span className="text-lg font-semibold text-slate-800">
            ACME Salary Management
          </span>
          <Link className="text-sm text-blue-600 hover:underline" to="/">
            Dashboard
          </Link>
          <Link className="text-sm text-blue-600 hover:underline" to="/employees">
            Employees
          </Link>
        </div>
      </nav>
      <main className="mx-auto max-w-7xl p-6">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/employees" element={<Employees />} />
          <Route path="/employees/:id" element={<EmployeeDetail />} />
        </Routes>
      </main>
    </div>
  );
}
