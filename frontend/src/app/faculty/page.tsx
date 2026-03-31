"use client";

import { useState, useEffect, useRef } from "react";
import { useRouter } from "next/navigation";
import { apiFetch, apiUpload } from "@/lib/api";
import ChatInterface from "@/components/ChatInterface";

interface Stats {
  class_strength: number;
  avg_cgpa: number;
  defaulter_count: number;
}

export default function FacultyDashboard() {
  const router = useRouter();
  const [stats, setStats] = useState<Stats | null>(null);
  const [userName, setUserName] = useState("Faculty");
  const [uploading, setUploading] = useState(false);
  const [uploadMsg, setUploadMsg] = useState("");
  const fileInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const user = JSON.parse(localStorage.getItem("user") || "{}");
    if (!user.id) {
      router.push("/");
      return;
    }
    const name = user.email?.split("@")[0]?.replace(".", " ") || "Faculty";
    setUserName(name.charAt(0).toUpperCase() + name.slice(1));

    apiFetch("/dashboard/stats")
      .then((res) => res.json())
      .then((data) => setStats(data.stats))
      .catch(console.error);
  }, [router]);

  const handleUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setUploading(true);
    setUploadMsg("");
    const formData = new FormData();
    formData.append("file", file);
    formData.append("title", file.name.replace(".pdf", ""));
    formData.append("category", "general");
    formData.append("target_audience", "all");
    try {
      const res = await apiUpload("/documents/upload", formData);
      const data = await res.json();
      setUploadMsg(data.message || "Uploaded!");
    } catch {
      setUploadMsg("Upload failed.");
    } finally {
      setUploading(false);
    }
  };

  const suggestedQueries = [
    "Who has attendance below 75%?",
    "Average CGPA in my department?",
    "List students with backlogs",
    "Students eligible for TCS?",
    "What are my details?",
  ];

  return (
    <div style={{ display: "flex", height: "100vh", overflow: "hidden" }}>
      {/* Sidebar */}
      <aside
        style={{
          width: "260px",
          minWidth: "260px",
          borderRight: "1px solid var(--border-color)",
          background: "var(--bg-secondary)",
          display: "flex",
          flexDirection: "column",
        }}
      >
        {/* Header */}
        <div style={{ padding: "16px 16px 12px", borderBottom: "1px solid var(--border-color)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "8px", marginBottom: "4px" }}>
            <span style={{ fontWeight: 600, fontSize: "15px", color: "var(--text-primary)" }}>
              GeoMind
            </span>
            <span
              style={{
                padding: "1px 6px",
                background: "var(--bg-primary)",
                borderRadius: "4px",
                fontSize: "10px",
                fontWeight: 500,
                color: "var(--text-muted)",
                border: "1px solid var(--border-color)",
              }}
            >
              Faculty
            </span>
          </div>
          <p style={{ fontSize: "12px", color: "var(--text-muted)" }}>{userName}</p>
        </div>

        {/* Stats */}
        <div style={{ padding: "12px", flex: 1, overflowY: "auto" }}>
          <p
            style={{
              fontSize: "11px",
              fontWeight: 500,
              color: "var(--text-muted)",
              textTransform: "uppercase",
              letterSpacing: "0.5px",
              marginBottom: "8px",
              padding: "0 4px",
            }}
          >
            Department Overview
          </p>

          <div style={{ display: "flex", flexDirection: "column", gap: "6px" }}>
            <SidebarStat label="Class Strength" value={String(stats?.class_strength ?? "—")} />
            <SidebarStat label="Avg CGPA" value={stats?.avg_cgpa?.toFixed(2) || "—"} />
            <SidebarStat
              label="Attendance Defaulters"
              value={String(stats?.defaulter_count ?? 0)}
              warning={(stats?.defaulter_count ?? 0) > 0}
            />
          </div>

          {/* Upload section */}
          <div style={{ marginTop: "16px" }}>
            <p
              style={{
                fontSize: "11px",
                fontWeight: 500,
                color: "var(--text-muted)",
                textTransform: "uppercase",
                letterSpacing: "0.5px",
                marginBottom: "8px",
                padding: "0 4px",
              }}
            >
              Documents
            </p>
            <input
              ref={fileInputRef}
              type="file"
              accept=".pdf"
              onChange={handleUpload}
              style={{ display: "none" }}
            />
            <button
              onClick={() => fileInputRef.current?.click()}
              disabled={uploading}
              style={{
                width: "100%",
                padding: "8px 12px",
                background: "var(--bg-primary)",
                border: "1px solid var(--border-color)",
                borderRadius: "6px",
                color: "var(--text-secondary)",
                cursor: uploading ? "not-allowed" : "pointer",
                fontSize: "12px",
                textAlign: "left",
                opacity: uploading ? 0.5 : 1,
              }}
            >
              {uploading ? "Uploading..." : "📄 Upload PDF notice"}
            </button>
            {uploadMsg && (
              <p style={{ fontSize: "11px", color: "var(--text-muted)", marginTop: "4px", padding: "0 4px" }}>
                {uploadMsg}
              </p>
            )}
          </div>
        </div>

        {/* Logout */}
        <div style={{ padding: "12px", borderTop: "1px solid var(--border-color)" }}>
          <button
            onClick={() => {
              localStorage.clear();
              router.push("/");
            }}
            style={{
              width: "100%",
              padding: "8px",
              background: "transparent",
              border: "1px solid var(--border-color)",
              borderRadius: "6px",
              color: "var(--text-secondary)",
              cursor: "pointer",
              fontSize: "13px",
            }}
          >
            Log out
          </button>
        </div>
      </aside>

      {/* Main Chat */}
      <main
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          overflow: "hidden",
          background: "var(--bg-primary)",
        }}
      >
        <ChatInterface suggestedQueries={suggestedQueries} fullHeight />
      </main>
    </div>
  );
}

function SidebarStat({
  label,
  value,
  warning = false,
}: {
  label: string;
  value: string;
  warning?: boolean;
}) {
  return (
    <div
      style={{
        padding: "10px 12px",
        background: "var(--bg-primary)",
        border: "1px solid var(--border-color)",
        borderRadius: "6px",
      }}
    >
      <p style={{ fontSize: "11px", color: "var(--text-muted)", marginBottom: "2px" }}>{label}</p>
      <p
        style={{
          fontSize: "16px",
          fontWeight: 600,
          color: warning ? "#dc2626" : "var(--text-primary)",
        }}
      >
        {value}
      </p>
    </div>
  );
}
