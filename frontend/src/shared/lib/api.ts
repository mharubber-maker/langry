import { ApiEnvelope } from "@/shared/types/api";

function trimTrailingSlash(value: string) {
  return value.endsWith("/") ? value.slice(0, -1) : value;
}

export function resolveApiBaseUrl() {
  if (typeof window === "undefined") {
    return trimTrailingSlash(
      process.env.INTERNAL_API_BASE_URL ||
        process.env.NEXT_PUBLIC_API_BASE_URL ||
        "http://localhost:8000/api/v1",
    );
  }

  return trimTrailingSlash(
    process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1",
  );
}

export async function fetchApi<T>(path: string, fallback: T): Promise<T> {
  try {
    const apiToken =
      typeof window === "undefined"
        ? process.env.INTERNAL_API_TOKEN || process.env.NEXT_PUBLIC_API_TOKEN
        : process.env.NEXT_PUBLIC_API_TOKEN;

    const headers: HeadersInit = {
      "Content-Type": "application/json",
    };
    if (apiToken) {
      headers.Authorization = `Bearer ${apiToken}`;
      headers["x-user-id"] = "ui-user";
      headers["x-roles"] = "admin";
    }

    const response = await fetch(`${resolveApiBaseUrl()}${path}`, {
      cache: "no-store",
      headers,
    });

    if (!response.ok) {
      return fallback;
    }

    const payload = (await response.json()) as ApiEnvelope<T> | T;
    if (typeof payload === "object" && payload !== null && "data" in payload) {
      return (payload as ApiEnvelope<T>).data;
    }

    return payload as T;
  } catch {
    return fallback;
  }
}
