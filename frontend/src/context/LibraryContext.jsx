import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { api } from "../services/api";
import { useAuth } from "./AuthContext";

const LibraryContext = createContext(null);

export function LibraryProvider({ children }) {
  const { user } = useAuth();
  const [summary, setSummary] = useState({
    currently_reading: [],
    completed_comics: [],
    favourites: [],
    bookmarks: [],
    achievements: [],
    history: [],
  });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState(null);

  const showToast = useCallback((message, type = "info") => {
    setToast({ id: Date.now(), message, type });
    setTimeout(() => {
      setToast((prev) => (prev && Date.now() - prev.id >= 3400 ? null : prev));
    }, 3600);
  }, []);

  const refreshLibrary = useCallback(async () => {
    if (!user) {
      setSummary({
        currently_reading: [],
        completed_comics: [],
        favourites: [],
        bookmarks: [],
        achievements: [],
        history: [],
      });
      return;
    }
    setLoading(true);
    try {
      const data = await api.getLibrarySummary();
      setSummary(data);
    } catch {
      // ignore silent refresh failures
    } finally {
      setLoading(false);
    }
  }, [user]);

  useEffect(() => {
    refreshLibrary();
  }, [refreshLibrary]);

  const toggleFavourite = async (comicId) => {
    if (!user) {
      showToast("Sign in to save favourites!", "warning");
      return null;
    }
    const res = await api.toggleFavourite(comicId);
    if (res.new_achievements?.length) {
      showToast(
        `Badge Unlocked: ${res.new_achievements[0].achievement_name}!`,
        "badge"
      );
    } else {
      showToast(
        res.is_favourite ? "Added to your Favourites shelf!" : "Removed from Favourites",
        "success"
      );
    }
    await refreshLibrary();
    return res;
  };

  const saveProgress = async (comicId, currentPage, completed, minutesRead) => {
    if (!user) return null;
    const res = await api.saveProgress({
      comic_id: comicId,
      current_page: currentPage,
      completed,
      minutes_read: minutesRead,
    });
    if (res?.new_achievements?.length) {
      showToast(
        `Badge Unlocked: ${res.new_achievements[0].achievement_name}!`,
        "badge"
      );
    }
    refreshLibrary();
    return res;
  };

  const toggleBookmark = async (comicId, pageNumber, note) => {
    if (!user) {
      showToast("Sign in to bookmark pages!", "warning");
      return null;
    }
    const res = await api.toggleBookmark({
      comic_id: comicId,
      page_number: pageNumber,
      note,
    });
    if (res?.new_achievements?.length) {
      showToast(
        `Badge Unlocked: ${res.new_achievements[0].achievement_name}!`,
        "badge"
      );
    } else {
      showToast(
        res.bookmarked ? `Bookmarked page ${pageNumber}!` : `Removed bookmark on page ${pageNumber}`,
        "success"
      );
    }
    await refreshLibrary();
    return res;
  };

  const isFavourite = (comicId) =>
    summary.favourites.some((c) => c.id === comicId);

  const getProgressForComic = (comicId) =>
    summary.history.find((p) => p.comic_id === comicId) || null;

  return (
    <LibraryContext.Provider
      value={{
        summary,
        loading,
        toast,
        showToast,
        refreshLibrary,
        toggleFavourite,
        saveProgress,
        toggleBookmark,
        isFavourite,
        getProgressForComic,
      }}
    >
      {children}
    </LibraryContext.Provider>
  );
}

export function useLibrary() {
  const ctx = useContext(LibraryContext);
  if (!ctx) throw new Error("useLibrary must be used inside LibraryProvider");
  return ctx;
}
