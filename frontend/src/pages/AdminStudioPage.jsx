import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowDown,
  ArrowUp,
  BookOpen,
  ChevronsDown,
  ChevronsUp,
  FolderPlus,
  Lock,
  Pencil,
  ShieldAlert,
  Trash2,
} from "lucide-react";
import { api, resolveAssetUrl } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useLibrary } from "../context/LibraryContext";
import AddComicStudio from "../components/AddComicStudio";

const COLOR_SWATCHES = [
  "#FDE68A",
  "#FFE4D1",
  "#ECE6F9",
  "#E1F1FD",
  "#DCF5E8",
  "#FCE4EC",
];

export default function AdminStudioPage() {
  const { user } = useAuth();
  const { showToast } = useLibrary();

  const [comics, setComics] = useState([]);
  const [categories, setCategories] = useState([]);
  const [editingComic, setEditingComic] = useState(null);
  const [reordering, setReordering] = useState(false);

  const [catName, setCatName] = useState("");
  const [catDesc, setCatDesc] = useState("");
  const [catColor, setCatColor] = useState("#FDE68A");
  const [creatingCat, setCreatingCat] = useState(false);

  const loadAll = () => {
    Promise.all([api.getComics({ sort: "popular" }), api.getCategories()])
      .then(([comicList, catList]) => {
        setComics(comicList);
        setCategories(catList);
      })
      .catch(() => {});
  };

  useEffect(() => {
    if (user?.role === "admin") {
      loadAll();
    }
  }, [user]);

  const handleMoveComic = async (index, action) => {
    const next = [...comics];
    const [item] = next.splice(index, 1);
    if (action === "first") next.unshift(item);
    else if (action === "last") next.push(item);
    else if (action === "up" && index > 0) next.splice(index - 1, 0, item);
    else if (action === "down" && index < comics.length - 1) next.splice(index + 1, 0, item);
    else return;

    setComics(next);
    setReordering(true);
    try {
      await api.reorderComics(next.map((c) => c.id));
      showToast(`Home Page order updated! "${item.title}" moved.`, "success");
      loadAll();
    } catch (err) {
      showToast(err.message || "Could not reorder comics", "warning");
      loadAll();
    } finally {
      setReordering(false);
    }
  };

  const handleCreateCategory = async (e) => {
    e.preventDefault();
    if (!catName.trim()) return;
    setCreatingCat(true);
    try {
      const created = await api.createCategory({
        name: catName.trim(),
        description: catDesc.trim(),
        color: catColor,
      });
      showToast(`Category "${created.name}" created!`, "success");
      setCatName("");
      setCatDesc("");
      loadAll();
    } catch (err) {
      showToast(err.message || "Could not create category", "warning");
    } finally {
      setCreatingCat(false);
    }
  };

  const handleDeleteCategory = async (cat) => {
    if (!window.confirm(`Delete category "${cat.name}"?`)) return;
    try {
      await api.deleteCategory(cat.id);
      showToast(`Deleted category "${cat.name}"`, "info");
      loadAll();
    } catch (err) {
      showToast(err.message || "Failed to delete category", "warning");
    }
  };

  const handleDeleteComic = async (comic) => {
    if (!window.confirm(`Delete "${comic.title}" permanently?`)) return;
    try {
      await api.deleteComic(comic.slug);
      showToast(`Deleted "${comic.title}"`, "info");
      if (editingComic?.id === comic.id) setEditingComic(null);
      loadAll();
    } catch (err) {
      showToast(err.message || "Delete failed", "warning");
    }
  };

  if (!user || user.role !== "admin") {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center space-y-6">
        <div className="w-16 h-16 rounded-3xl bg-sun-soft text-warm-orange mx-auto flex items-center justify-center">
          <Lock className="w-8 h-8" />
        </div>
        <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy">
          Admin Studio Access Only
        </h1>
        <p className="text-navy-soft">
          Only the KIDSCAPE Admin account can upload comics, edit existing comics,
          and add or remove categories.
        </p>
        <div className="flex flex-wrap items-center justify-center gap-3">
          <Link
            to="/auth"
            className="px-7 py-3.5 rounded-full bg-navy hover:bg-navy-soft text-white font-bold shadow-card"
          >
            Sign In as Admin
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-12">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-warm-orange">
            <ShieldAlert className="w-4 h-4" /> Admin Publishing Console
          </span>
          <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy mt-1">
            KIDSCAPE Admin Studio
          </h1>
          <p className="text-sm text-navy-soft">
            Add custom categories, upload image-only comics, and edit or manage
            every book in the catalog.
          </p>
        </div>
      </div>

      {/* 1. Categories Manager */}
      <section className="bg-white rounded-4xl border border-[#EDE4D3] shadow-card p-6 sm:p-8 space-y-6">
        <div>
          <h2 className="font-display text-2xl font-bold text-navy flex items-center gap-2">
            <FolderPlus className="w-6 h-6 text-muted-purple" /> Manage Categories
          </h2>
          <p className="text-sm text-navy-soft">
            Add any new genre—it immediately appears in Explore, Categories, and the
            comic upload dropdown.
          </p>
        </div>

        <form
          onSubmit={handleCreateCategory}
          className="grid grid-cols-1 md:grid-cols-12 gap-3 items-end bg-cream rounded-3xl p-4 border border-[#EDE4D3]"
        >
          <div className="md:col-span-4 space-y-1">
            <label className="text-xs font-bold text-navy-soft">
              New Category Name *
            </label>
            <input
              type="text"
              required
              value={catName}
              onChange={(e) => setCatName(e.target.value)}
              placeholder="e.g. Panchatantra Tales"
              className="w-full px-4 py-2.5 rounded-2xl bg-white border border-[#E5DAC4] text-sm font-semibold text-navy"
            />
          </div>
          <div className="md:col-span-4 space-y-1">
            <label className="text-xs font-bold text-navy-soft">
              Short Description
            </label>
            <input
              type="text"
              value={catDesc}
              onChange={(e) => setCatDesc(e.target.value)}
              placeholder="Wise animal fables & timeless lessons..."
              className="w-full px-4 py-2.5 rounded-2xl bg-white border border-[#E5DAC4] text-sm text-navy"
            />
          </div>
          <div className="md:col-span-2 space-y-1">
            <label className="text-xs font-bold text-navy-soft block">
              Badge Colour
            </label>
            <div className="flex items-center gap-1.5 py-1.5">
              {COLOR_SWATCHES.map((col) => (
                <button
                  key={col}
                  type="button"
                  onClick={() => setCatColor(col)}
                  className={`w-6 h-6 rounded-full border-2 ${
                    catColor === col ? "border-navy scale-110" : "border-white"
                  }`}
                  style={{ backgroundColor: col }}
                />
              ))}
            </div>
          </div>
          <div className="md:col-span-2">
            <button
              type="submit"
              disabled={creatingCat}
              className="w-full py-2.5 px-4 rounded-full bg-navy hover:bg-navy-soft text-white font-bold text-xs transition-colors"
            >
              {creatingCat ? "Adding..." : "+ Add Category"}
            </button>
          </div>
        </form>

        <div className="flex flex-wrap gap-2.5">
          {categories.map((cat) => (
            <div
              key={cat.slug}
              className="inline-flex items-center gap-2 px-3.5 py-2 rounded-full border border-[#E5DAC4] text-xs font-bold text-navy"
              style={{ backgroundColor: cat.color }}
            >
              <span>{cat.name}</span>
              <span className="px-1.5 py-0.5 rounded-full bg-white/80 text-[10px]">
                {cat.comic_count}
              </span>
              {cat.id && (
                <button
                  type="button"
                  onClick={() => handleDeleteCategory(cat)}
                  className="text-navy/60 hover:text-red-700"
                  title="Delete category"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
          ))}
        </div>
      </section>

      {/* 2. Add or Edit Comic Studio */}
      <div id="comic-editor">
        <AddComicStudio
          categories={categories}
          editingComic={editingComic}
          onCancelEdit={() => setEditingComic(null)}
          onSaved={() => {
            setEditingComic(null);
            loadAll();
          }}
        />
      </div>

      {/* 3. Manage Existing Comics & Home Page Order */}
      <section className="bg-white rounded-4xl border border-[#EDE4D3] shadow-card p-6 sm:p-8 space-y-5">
        <div>
          <h2 className="font-display text-2xl font-bold text-navy">
            Home Page Order & Published Comics ({comics.length})
          </h2>
          <p className="text-sm text-navy-soft">
            Use <strong>First</strong>, <strong>↑</strong>, <strong>↓</strong>, or{" "}
            <strong>Last</strong> to put your best comics first and others at the
            end of the Home Page.
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {comics.map((c, idx) => (
            <div
              key={c.id}
              className="p-4 rounded-3xl bg-cream border border-[#EDE4D3] flex items-center gap-3.5"
            >
              <div className="flex flex-col items-center gap-1 shrink-0">
                <span className="w-7 h-7 rounded-full bg-navy text-white text-xs font-bold flex items-center justify-center">
                  #{idx + 1}
                </span>
                <div className="flex flex-col gap-0.5">
                  <button
                    type="button"
                    disabled={idx === 0 || reordering}
                    onClick={() => handleMoveComic(idx, "first")}
                    className="p-1 rounded bg-white border border-[#E5DAC4] text-navy disabled:opacity-30 hover:bg-soft-yellow"
                    title="Put First on Home Page"
                  >
                    <ChevronsUp className="w-3.5 h-3.5" />
                  </button>
                  <button
                    type="button"
                    disabled={idx === 0 || reordering}
                    onClick={() => handleMoveComic(idx, "up")}
                    className="p-1 rounded bg-white border border-[#E5DAC4] text-navy disabled:opacity-30 hover:bg-soft-yellow"
                    title="Move Up"
                  >
                    <ArrowUp className="w-3.5 h-3.5" />
                  </button>
                  <button
                    type="button"
                    disabled={idx === comics.length - 1 || reordering}
                    onClick={() => handleMoveComic(idx, "down")}
                    className="p-1 rounded bg-white border border-[#E5DAC4] text-navy disabled:opacity-30 hover:bg-soft-yellow"
                    title="Move Down"
                  >
                    <ArrowDown className="w-3.5 h-3.5" />
                  </button>
                  <button
                    type="button"
                    disabled={idx === comics.length - 1 || reordering}
                    onClick={() => handleMoveComic(idx, "last")}
                    className="p-1 rounded bg-white border border-[#E5DAC4] text-navy disabled:opacity-30 hover:bg-soft-yellow"
                    title="Put Last on Home Page"
                  >
                    <ChevronsDown className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>

              <img
                src={resolveAssetUrl(c.cover_url)}
                alt={c.title}
                className="w-16 h-22 rounded-xl object-cover shrink-0 border border-[#E5DAC4]"
              />
              <div className="flex-1 min-w-0 space-y-1">
                <div className="flex flex-wrap items-center gap-1.5">
                  <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-soft-lavender text-muted-purple">
                    {c.category}
                  </span>
                  {c.is_trending && (
                    <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-sun-soft text-warm-orange">
                      Trending
                    </span>
                  )}
                </div>
                <h3 className="font-display text-lg font-bold text-navy truncate">
                  {c.title}
                </h3>
                <p className="text-xs text-ink-muted font-semibold">
                  {c.page_count} pages · Ages {c.age_group}
                </p>
              </div>
              <div className="flex flex-col gap-1.5 shrink-0">
                <a
                  href="#comic-editor"
                  onClick={() => setEditingComic(c)}
                  className="inline-flex items-center justify-center gap-1 px-3 py-1.5 rounded-full bg-navy text-white text-xs font-bold hover:bg-navy-soft"
                >
                  <Pencil className="w-3 h-3" /> Edit
                </a>
                <Link
                  to={`/read/${c.slug}`}
                  className="inline-flex items-center justify-center gap-1 px-3 py-1.5 rounded-full bg-white border border-[#E5DAC4] text-navy text-xs font-bold"
                >
                  <BookOpen className="w-3 h-3" /> Read
                </Link>
                <button
                  type="button"
                  onClick={() => handleDeleteComic(c)}
                  className="inline-flex items-center justify-center gap-1 px-3 py-1.5 rounded-full bg-red-50 text-red-700 text-xs font-bold hover:bg-red-100"
                >
                  <Trash2 className="w-3 h-3" /> Delete
                </button>
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
