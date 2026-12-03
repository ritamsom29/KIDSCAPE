const API_BASE = (import.meta.env.VITE_API_BASE_URL || "").replace(/\/$/, "");

export function resolveAssetUrl(url) {
  if (!url) return "";
  if (url.startsWith("http://") || url.startsWith("https://")) return url;
  return `${API_BASE}${url}`;
}

async function request(path, options = {}) {
  const token = localStorage.getItem("kidscape_token");
  const headers = {
    "Content-Type": "application/json",
    ...(options.headers || {}),
  };
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }

  const res = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
  });

  if (!res.ok) {
    let message = `Request failed (${res.status})`;
    try {
      const data = await res.json();
      if (data?.detail) message = data.detail;
    } catch {
      // ignore non-json errors
    }
    const error = new Error(message);
    error.status = res.status;
    throw error;
  }

  if (res.status === 204) return null;
  return res.json();
}

export const api = {
  // Auth
  login: (email, password) =>
    request("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),
  register: (payload) =>
    request("/api/auth/register", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  getMe: () => request("/api/auth/me"),

  // Comics & Characters
  getComics: (params = {}) => {
    const qs = new URLSearchParams();
    Object.entries(params).forEach(([k, v]) => {
      if (v !== undefined && v !== null && v !== "" && v !== "All") {
        qs.set(k, String(v));
      }
    });
    const suffix = qs.toString() ? `?${qs.toString()}` : "";
    return request(`/api/comics${suffix}`);
  },
  getCategories: () => request("/api/comics/categories"),
  getComicDetail: (comicId) => request(`/api/comics/${comicId}`),
  getComicPages: (comicId) => request(`/api/comics/${comicId}/pages`),
  getDownloadUrl: (comicId) => `${API_BASE}/api/comics/${comicId}/download`,
  downloadComicPdf: async (comicId, slug) => {
    const token = localStorage.getItem("kidscape_token");
    const res = await fetch(`${API_BASE}/api/comics/${comicId}/download`, {
      headers: token ? { Authorization: `Bearer ${token}` } : {},
    });
    if (!res.ok) {
      throw new Error("Please sign in to download this PDF.");
    }
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `${slug || comicId}-kidscape.pdf`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
  },

  getCharacters: () => request("/api/characters"),
  getCharacterDetail: (charId) => request(`/api/characters/${charId}`),

  // Library, Progress, Bookmarks, Favourites, Achievements
  getLibrarySummary: () => request("/api/library/summary"),
  getProgress: () => request("/api/progress"),
  saveProgress: (payload) =>
    request("/api/progress", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  getFavourites: () => request("/api/favourites"),
  toggleFavourite: (comicId) =>
    request("/api/favourites", {
      method: "POST",
      body: JSON.stringify({ comic_id: comicId }),
    }),
  getBookmarks: () => request("/api/bookmarks"),
  toggleBookmark: (payload) =>
    request("/api/bookmarks", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  deleteBookmark: (bookmarkId) =>
    request(`/api/bookmarks/${bookmarkId}`, { method: "DELETE" }),
  getAchievements: () => request("/api/achievements"),

  // Parent & Storage
  getParentOverview: () => request("/api/parent/overview"),
  updateParentSettings: (payload) =>
    request("/api/parent/settings", {
      method: "PATCH",
      body: JSON.stringify(payload),
    }),
  getStorageStatus: () => request("/api/storage/status"),
  uploadComic: async (formData) => {
    const token = localStorage.getItem("kidscape_token");
    const headers = token ? { Authorization: `Bearer ${token}` } : {};
    const res = await fetch(`${API_BASE}/api/comics/upload`, {
      method: "POST",
      headers,
      body: formData,
    });
    if (!res.ok) {
      let message = `Upload failed (${res.status})`;
      try {
        const data = await res.json();
        if (data?.detail) message = data.detail;
      } catch {
        // ignore
      }
      throw new Error(message);
    }
    return res.json();
  },
  updateComic: async (comicId, formData) => {
    const token = localStorage.getItem("kidscape_token");
    const headers = token ? { Authorization: `Bearer ${token}` } : {};
    const res = await fetch(`${API_BASE}/api/comics/${comicId}`, {
      method: "PATCH",
      headers,
      body: formData,
    });
    if (!res.ok) {
      let message = `Update failed (${res.status})`;
      try {
        const data = await res.json();
        if (data?.detail) message = data.detail;
      } catch {
        // ignore
      }
      throw new Error(message);
    }
    return res.json();
  },
  deleteComic: (comicId) =>
    request(`/api/comics/${comicId}`, { method: "DELETE" }),
  createCategory: (payload) =>
    request("/api/comics/categories", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
  deleteCategory: (categoryId) =>
    request(`/api/comics/categories/${categoryId}`, { method: "DELETE" }),
  reorderComics: (orderedIds) =>
    request("/api/comics/reorder", {
      method: "POST",
      body: JSON.stringify({ ordered_ids: orderedIds }),
    }),
};
