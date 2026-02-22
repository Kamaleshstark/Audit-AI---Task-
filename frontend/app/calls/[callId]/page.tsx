"use client";

import { useEffect, useState } from "react";
import { useRouter, useParams } from "next/navigation";
import { api, Call, EvaluationResult } from "@/lib/api";
import Link from "next/link";

export default function CallDetailPage() {
  const router = useRouter();
  const params = useParams();
  const callId = parseInt(params.callId as string);

  const [call, setCall] = useState<Call | null>(null);
  const [result, setResult] = useState<EvaluationResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadData() {
      try {
        const [callData, resultData] = await Promise.all([
          api.getCall(callId),
          api.getCallResults(callId).catch(() => null),
        ]);
        setCall(callData);
        setResult(resultData);
      } catch (err: any) {
        if (err?.message === "Unauthorized") {
          router.push("/login");
        } else {
          setError(err.message || "Failed to load call");
        }
      } finally {
        setLoading(false);
      }
    }
    loadData();

    const interval = setInterval(() => {
      if (call?.status !== "completed" && call?.status !== "failed") {
        loadData();
      }
    }, 3000);

    return () => clearInterval(interval);
  }, [callId, call?.status, router]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  if (error || !call) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-red-600">{error || "Call not found"}</div>
      </div>
    );
  }

  const statusColors: Record<string, string> = {
    queued: "bg-gray-100 text-gray-800",
    processing: "bg-yellow-100 text-yellow-800",
    completed: "bg-green-100 text-green-800",
    failed: "bg-red-100 text-red-800",
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <Link href="/dashboard" className="text-xl font-bold text-gray-900">
              Audit AI
            </Link>
            <Link
              href="/dashboard"
              className="text-sm text-gray-600 hover:text-gray-900"
            >
              ← Back to Dashboard
            </Link>
          </div>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-6">
          <h1 className="text-2xl font-bold text-gray-900 mb-2">Call #{call.call_id}</h1>
          <div className="flex items-center gap-4">
            <span
              className={`px-3 py-1 rounded-full text-sm font-medium ${statusColors[call.status] || statusColors.queued}`}
            >
              {call.status}
            </span>
            {call.processed_at && (
              <span className="text-sm text-gray-600">
                Processed: {new Date(call.processed_at).toLocaleString()}
              </span>
            )}
          </div>
        </div>

        {call.status === "processing" && (
          <div className="bg-blue-50 border border-blue-200 text-blue-700 px-4 py-3 rounded-lg mb-6">
            Call is being processed. This page will auto-refresh when complete.
          </div>
        )}

        {result && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="lg:col-span-2">
              <div className="bg-white rounded-lg shadow p-6 mb-6">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">Evaluation Results</h2>
                {result.overall_score !== null && result.overall_score !== undefined && (
                  <div className="mb-6">
                    <div className="text-sm text-gray-600 mb-2">Overall Score</div>
                    <div className="text-5xl font-bold text-blue-600">
                      {result.overall_score.toFixed(1)}
                    </div>
                  </div>
                )}
                {result.summary && (
                  <div className="mb-6">
                    <div className="text-sm font-medium text-gray-700 mb-2">Summary</div>
                    <p className="text-gray-900">{result.summary}</p>
                  </div>
                )}
                {result.compliance_flags && Object.keys(result.compliance_flags).length > 0 && (
                  <div className="mb-6">
                    <div className="text-sm font-medium text-gray-700 mb-2">Compliance Flags</div>
                    <div className="space-y-2">
                      {Object.entries(result.compliance_flags).map(([key, value]) => (
                        <div key={key} className="flex items-center gap-2">
                          <span
                            className={`px-2 py-1 rounded text-xs font-medium ${
                              value ? "bg-green-100 text-green-800" : "bg-red-100 text-red-800"
                            }`}
                          >
                            {key}: {value ? "✓" : "✗"}
                          </span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>

              {result.full_json_output && (
                <div className="bg-white rounded-lg shadow p-6">
                  <h2 className="text-lg font-semibold text-gray-900 mb-4">Full JSON Output</h2>
                  <pre className="bg-gray-50 p-4 rounded-lg overflow-auto text-xs">
                    {JSON.stringify(result.full_json_output, null, 2)}
                  </pre>
                </div>
              )}
            </div>

            <div>
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">Call Details</h3>
                <div className="space-y-4">
                  <div>
                    <div className="text-sm text-gray-600">Call ID</div>
                    <div className="font-medium">{call.call_id}</div>
                  </div>
                  {call.duration_seconds && (
                    <div>
                      <div className="text-sm text-gray-600">Duration</div>
                      <div className="font-medium">
                        {Math.floor(call.duration_seconds / 60)}m {call.duration_seconds % 60}s
                      </div>
                    </div>
                  )}
                  {call.template_id && (
                    <div>
                      <div className="text-sm text-gray-600">Template ID</div>
                      <div className="font-medium">{call.template_id}</div>
                    </div>
                  )}
                </div>
              </div>
            </div>
          </div>
        )}

        {call.status === "completed" && !result && (
          <div className="bg-yellow-50 border border-yellow-200 text-yellow-700 px-4 py-3 rounded-lg">
            Call processing completed, but no results are available yet.
          </div>
        )}
      </div>
    </div>
  );
}
