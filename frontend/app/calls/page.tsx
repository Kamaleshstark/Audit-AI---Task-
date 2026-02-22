"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, Call, User } from "@/lib/api";
import Link from "next/link";

export default function CallsListPage() {
  const router = useRouter();
  const [user, setUser] = useState<User | null>(null);
  const [calls, setCalls] = useState<Call[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      try {
        const currentUser = await api.getCurrentUser();
        setUser(currentUser);
        const callsData = await api.getMyCalls();
        setCalls(callsData);
      } catch (err) {
        router.push("/login");
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, [router]);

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

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <Link href="/dashboard" className="text-xl font-bold text-gray-900">
              Audit AI
            </Link>
            <div className="flex items-center gap-4">
              <Link href="/dashboard" className="text-sm text-gray-600 hover:text-gray-900">
                Dashboard
              </Link>
              <Link href="/upload" className="text-sm text-blue-600 hover:text-blue-700">
                Upload Call
              </Link>
              <span className="text-sm text-gray-600">{user.email}</span>
            </div>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <h1 className="text-2xl font-bold text-gray-900 mb-6">All Calls</h1>

        {calls.length === 0 ? (
          <div className="bg-white rounded-lg shadow p-12 text-center">
            <p className="text-gray-500 mb-4">No calls yet.</p>
            <Link
              href="/upload"
              className="inline-block bg-blue-600 text-white py-2 px-4 rounded-lg font-medium hover:bg-blue-700"
            >
              Upload your first call
            </Link>
          </div>
        ) : (
          <div className="space-y-4">
            {calls.map((call) => (
              <Link
                key={call.call_id}
                href={`/calls/${call.call_id}`}
                className="block bg-white p-6 rounded-lg shadow hover:bg-gray-50 transition-colors"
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
  );
}
