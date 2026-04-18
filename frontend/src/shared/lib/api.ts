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

// يُستخدم هذا الدالة من Server Components فقط.
// لا يُرسَل أي API token أو هوية مستخدم من المتصفح (client-side).
export async function fetchApi<T>(path: string, fallback: T): Promise<T> {
  // حماية: لا اتصال بالباكند من المتصفح مباشرة.
  if (typeof window !== "undefined") {
    return fallback;
  }

  try {
    const apiToken = process.env.INTERNAL_API_TOKEN;
    if (!apiToken) {
      console.error("[fetchApi] INTERNAL_API_TOKEN is not set — skipping request");
      return fallback;
    }

    // هوية المستخدم الداخلي المُدار بالكامل server-side عبر متغيرات البيئة
    const userId = process.env.INTERNAL_USER_ID || "system";
    const userRoles = process.env.INTERNAL_USER_ROLES || "ops";

    const response = await fetch(`${resolveApiBaseUrl()}${path}`, {
      cache: "no-store",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${apiToken}`,
        "x-user-id": userId,
        "x-roles": userRoles,
      },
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
