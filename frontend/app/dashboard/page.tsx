"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, User, Call, DashboardMetrics } from "@/lib/api";
import Link from "next/link";

export default function DashboardPage() {
  const router = useRouter();
  const [user, setUser] = useState<User | null>(null);
  const [metrics, setMetrics] = useState<DashboardMetrics | null>(null);
  const [calls, setCalls] = useState<Call[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      try {
        const currentUser = await api.getCurrentUser();
        setUser(currentUser);

        const [metricsData, callsData] = await Promise.all([
          api.getDashboardMetrics().catch(() => null),
          api.getMyCalls().catch(() => []),
        ]);

        setMetrics(metricsData);
        setCalls(callsData);
      } catch (err) {
        router.push("/login");
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, [router]);

  function handleLogout() {
    api.setToken(null);
    router.push("/login");
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  if (!user) {
    return null;
  }

  const roleColors: Record<string, string> = {
    Agent: "bg-green-100 text-green-800",
    Manager: "bg-blue-100 text-blue-800",
    CXO: "bg-purple-100 text-purple-800",
    Admin: "bg-red-100 text-red-800",
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <h1 className="text-xl font-bold text-gray-900">Audit AI</h1>
              <span className={`ml-4 px-3 py-1 rounded-full text-xs font-medium ${roleColors[user.role]}`}>
                {user.role}
              </span>
            </div>
            <div className="flex items-center gap-4">
              <span className="text-sm text-gray-600">{user.email}</span>
              <button
                onClick={handleLogout}
                className="text-sm text-red-600 hover:text-red-700"
              >
                Logout
              </button>
            </div>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-2">
            {user.role === "Agent" && "Agent Dashboard"}
            {user.role === "Manager" && "Manager Dashboard"}
            {user.role === "CXO" && "Executive Dashboard"}
            {user.role === "Admin" && "Admin Dashboard"}
          </h2>
          <p className="text-gray-600">Welcome back, {user.email}</p>
        </div>

        {metrics && (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
            <div className="bg-white p-6 rounded-lg shadow">
              <div className="text-sm text-gray-600 mb-1">Total Calls</div>
              <div className="text-3xl font-bold text-gray-900">{metrics.total_calls}</div>
            </div>
            <div className="bg-white p-6 rounded-lg shadow">
              <div className="text-sm text-gray-600 mb-1">Completed</div>
              <div className="text-3xl font-bold text-green-600">{metrics.completed_calls}</div>
            </div>
            <div className="bg-white p-6 rounded-lg shadow">
              <div className="text-sm text-gray-600 mb-1">Average Score</div>
              <div className="text-3xl font-bold text-blue-600">
                {metrics.average_score?.toFixed(1) || "N/A"}
              </div>
            </div>
            <div className="bg-white p-6 rounded-lg shadow">
              <div className="text-sm text-gray-600 mb-1">Calls Today</div>
              <div className="text-3xl font-bold text-purple-600">{metrics.calls_today}</div>
            </div>
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2">
            <div className="bg-white rounded-lg shadow">
              <div className="p-6 border-b">
                <h3 className="text-lg font-semibold text-gray-900">Recent Calls</h3>
              </div>
              <div className="p-6">
                {calls.length === 0 ? (
                  <p className="text-gray-500 text-center py-8">No calls yet. Upload your first call!</p>
                ) : (
                  <div className="space-y-4">
                    {calls.map((call) => (
                      <Link
                        key={call.call_id}
                        href={`/calls/${call.call_id}`}
                        className="block p-4 border rounded-lg hover:bg-gray-50 transition-colors"
                      >
                        <div className="flex justify-between items-center">
                          <div>
                            <div className="font-medium text-gray-900">Call #{call.call_id}</div>
                            <div className="text-sm text-gray-500">
                              {call.processed_at
                                ? new Date(call.processed_at).toLocaleString()
                                : "Not processed"}
                            </div>
                          </div>
                          <span
                            className={`px-3 py-1 rounded-full text-xs font-medium ${
                              call.status === "completed"
                                ? "bg-green-100 text-green-800"
                                : call.status === "processing"
                                ? "bg-yellow-100 text-yellow-800"
                                : call.status === "failed"
                                ? "bg-red-100 text-red-800"
                                : "bg-gray-100 text-gray-800"
                            }`}
                          >
                            {call.status}
                          </span>
                        </div>
                      </Link>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>

          <div>
            <div className="bg-white rounded-lg shadow">
              <div className="p-6 border-b">
                <h3 className="text-lg font-semibold text-gray-900">Quick Actions</h3>
              </div>
              <div className="p-6 space-y-4">
                <Link
                  href="/upload"
                  className="block w-full bg-blue-600 text-white text-center py-3 px-4 rounded-lg font-medium hover:bg-blue-700 transition-colors"
                >
                  Upload Call
                </Link>
                <Link
                  href="/calls"
                  className="block w-full bg-gray-100 text-gray-900 text-center py-3 px-4 rounded-lg font-medium hover:bg-gray-200 transition-colors"
                >
                  View All Calls
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
