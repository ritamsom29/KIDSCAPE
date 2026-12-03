import { useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  CheckCircle2,
  ImagePlus,
  Pencil,
  Sparkles,
  Trash2,
  UploadCloud,
  X,
} from "lucide-react";
import { api } from "../services/api";
import { useLibrary } from "../context/LibraryContext";

const AGE_GROUPS = ["5-9", "6-10", "7-11", "7-13", "8-13"];

export default function AddComicStudio({
  categories = [],
  editingComic = null,
  onCancelEdit,
  onSaved,
}) {
  const { showToast } = useLibrary();

  const categoryNames = useMemo(() => {
    const names = categories.map((c) => c.name);
    return names.length > 0
      ? names
      : ["Indian Mythology", "Adventure", "Fantasy", "Mystery", "Animals"];
  }, [categories]);

  const [title, setTitle] = useState("");
  const [subtitle, setSubtitle] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState("Indian Mythology");
  const [ageGroup, setAgeGroup] = useState("7-13");
  const [isTrending, setIsTrending] = useState(true);
  const [popularityScore, setPopularityScore] = useState(120);
  const [pageMode, setPageMode] = useState("append");
  const [narrationText, setNarrationText] = useState("");

  const [coverFile, setCoverFile] = useState(null);
  const [pageFiles, setPageFiles] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");
  const [savedComic, setSavedComic] = useState(null);

  useEffect(() => {
    if (editingComic) {
      setTitle(editingComic.title || "");
      setSubtitle(editingComic.subtitle || "");
      setDescription(editingComic.description || "");
      setCategory(editingComic.category || categoryNames[0]);
      setAgeGroup(editingComic.age_group || "7-13");
      setIsTrending(Boolean(editingComic.is_trending));
      setPopularityScore(editingComic.popularity_score ?? 100);
      setPageMode("append");
      setNarrationText("");
      setCoverFile(null);
      setPageFiles([]);
      setError("");
      setSavedComic(null);
    } else {
      setTitle("");
      setSubtitle("");
      setDescription("");
      setCategory(
        categoryNames.includes("Indian Mythology")
          ? "Indian Mythology"
          : categoryNames[0]
      );
      setAgeGroup("7-13");
      setIsTrending(true);
      setPopularityScore(120);
      setNarrationText("");
      setCoverFile(null);
      setPageFiles([]);
      setError("");
    }
  }, [editingComic]);

  const pagePreviews = useMemo(
    () =>
      pageFiles.map((file) => ({
        file,
        url: URL.createObjectURL(file),
      })),
    [pageFiles]
  );

  const handleSelectPages = (e) => {
    const picked = Array.from(e.target.files || []);
    if (!picked.length) return;
    const sorted = [...picked].sort((a, b) =>
      a.name.localeCompare(b.name, undefined, { numeric: true, sensitivity: "base" })
    );
    setPageFiles((prev) => [...prev, ...sorted]);
    setError("");
  };

  const movePage = (index, delta) => {
    const target = index + delta;
    if (target < 0 || target >= pageFiles.length) return;
    const next = [...pageFiles];
    const [moved] = next.splice(index, 1);
    next.splice(target, 0, moved);
    setPageFiles(next);
  };

  const removePage = (index) => {
    setPageFiles((prev) => prev.filter((_, i) => i !== index));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSavedComic(null);

    if (!editingComic && pageFiles.length === 0) {
      setError("Please select at least 1 comic page image.");
      return;
    }

    setUploading(true);
    try {
      const formData = new FormData();
      formData.append("title", title.trim());
      formData.append("subtitle", subtitle.trim());
      formData.append("description", description.trim());
      formData.append("category", category);
      formData.append("age_group", ageGroup);
      formData.append("is_trending", String(isTrending));
      formData.append("popularity_score", String(Number(popularityScore) || 95));
      if (narrationText.trim()) {
        formData.append("narration_texts", narrationText.trim());
      }
      if (coverFile) {
        formData.append("cover", coverFile);
      }
      if (editingComic) {
        formData.append("page_mode", pageMode);
      }
      pageFiles.forEach((f) => {
        formData.append("pages", f);
      });

      const comic = editingComic
        ? await api.updateComic(editingComic.id, formData)
        : await api.uploadComic(formData);

      setSavedComic(comic);
      showToast(
        editingComic
          ? `Updated "${comic.title}"!`
          : `Published "${comic.title}" (${comic.page_count} pages + PDF)!`,
        "success"
      );
      if (!editingComic) {
        setTitle("");
        setSubtitle("");
        setDescription("");
        setNarrationText("");
        setCoverFile(null);
        setPageFiles([]);
      }
      onSaved?.(comic);
    } catch (err) {
      setError(err.message || "Could not save comic.");
    } finally {
      setUploading(false);
    }
  };

  return (
    <section className="bg-white rounded-4xl border border-[#EDE4D3] shadow-book p-6 sm:p-8 space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div>
          <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider px-3 py-1 rounded-full bg-sun-soft text-warm-orange">
            {editingComic ? (
              <>
                <Pencil className="w-3.5 h-3.5" /> Editing Comic
              </>
            ) : (
              <>
                <Sparkles className="w-3.5 h-3.5" /> Admin Comic Studio
              </>
            )}
          </span>
          <h2 className="font-display text-2xl sm:text-3xl font-bold text-navy mt-2">
            {editingComic
              ? `Edit "${editingComic.title}"`
              : "Add a New Comic From Images"}
          </h2>
          <p className="text-sm text-navy-soft">
            {editingComic
              ? "Update story details, swap the cover, or append/replace comic pages—PDFs rebuild automatically."
              : "Upload PNG, JPG, or WebP comic page images—KIDSCAPE optimizes to WebP and compiles a downloadable PDF automatically."}
          </p>
        </div>

        {editingComic && (
          <button
            type="button"
            onClick={onCancelEdit}
            className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full bg-cream-deep text-navy text-xs font-bold self-start"
          >
            <X className="w-4 h-4" /> Cancel Edit
          </button>
        )}
      </div>

      {savedComic && (
        <div className="rounded-3xl bg-[#DCF5E8] border border-emerald-200 p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="flex items-start gap-3">
            <CheckCircle2 className="w-6 h-6 text-emerald-700 shrink-0 mt-0.5" />
            <div>
              <h3 className="font-display text-lg font-bold text-navy">
                "{savedComic.title}" saved in {savedComic.category}!
              </h3>
              <p className="text-xs font-semibold text-emerald-900">
                {savedComic.page_count} WebP pages + downloadable PDF ready.
              </p>
            </div>
          </div>
          <div className="flex flex-wrap gap-2 shrink-0">
            <Link
              to={`/read/${savedComic.slug}`}
              className="px-4 py-2 rounded-full bg-warm-orange text-white text-xs font-bold inline-flex items-center gap-1.5"
            >
              <BookOpen className="w-3.5 h-3.5" /> Open 3D Reader
            </Link>
            <Link
              to={`/comics/${savedComic.slug}`}
              className="px-4 py-2 rounded-full bg-white text-navy text-xs font-bold border border-emerald-300"
            >
              View Details
            </Link>
          </div>
        </div>
      )}

      {error && (
        <div className="p-4 rounded-2xl bg-red-50 border border-red-200 text-sm font-semibold text-red-700">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
          <div className="space-y-1.5">
            <label className="text-xs font-bold uppercase tracking-wider text-navy-soft">
              Comic Title *
            </label>
            <input
              type="text"
              required
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="e.g. Little Hanuman & The Sun"
              className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-semibold text-navy"
            />
          </div>

          <div className="space-y-1.5">
            <label className="text-xs font-bold uppercase tracking-wider text-navy-soft">
              Subtitle (Optional)
            </label>
            <input
              type="text"
              value={subtitle}
              onChange={(e) => setSubtitle(e.target.value)}
              placeholder="e.g. A Joyful Tale of Courage & Curiosity"
              className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-medium text-navy"
            />
          </div>

          <div className="space-y-1.5">
            <label className="text-xs font-bold uppercase tracking-wider text-navy-soft">
              Category *
            </label>
            <select
              value={category}
              onChange={(e) => setCategory(e.target.value)}
              className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-bold text-navy"
            >
              {categoryNames.map((cat) => (
                <option key={cat} value={cat}>
                  {cat}
                </option>
              ))}
            </select>
          </div>

          <div className="space-y-1.5">
            <label className="text-xs font-bold uppercase tracking-wider text-navy-soft">
              Recommended Age Group
            </label>
            <select
              value={ageGroup}
              onChange={(e) => setAgeGroup(e.target.value)}
              className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-bold text-navy"
            >
              {AGE_GROUPS.map((ag) => (
                <option key={ag} value={ag}>
                  Ages {ag}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="space-y-1.5">
          <label className="text-xs font-bold uppercase tracking-wider text-navy-soft">
            Story Description *
          </label>
          <textarea
            required
            rows={3}
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Write a short child-friendly summary of the comic..."
            className="w-full px-4 py-3 rounded-2xl bg-cream border border-[#E5DAC4] text-sm font-medium text-navy"
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
          <div className="p-4 rounded-3xl bg-cream border-2 border-dashed border-[#D8CBB3] space-y-2">
            <label className="text-xs font-bold uppercase tracking-wider text-navy-soft block">
              {editingComic
                ? "Replace Cover Image (Optional)"
                : "Cover Image (Optional — uses Page 1 if empty)"}
            </label>
            <input
              type="file"
              accept="image/*"
              onChange={(e) => setCoverFile(e.target.files?.[0] || null)}
              className="block w-full text-xs text-navy-soft file:mr-3 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-xs file:font-bold file:bg-soft-lavender file:text-muted-purple hover:file:bg-lavender-mid cursor-pointer"
            />
            {coverFile && (
              <p className="text-xs font-semibold text-emerald-700">
                Selected cover: {coverFile.name}
              </p>
            )}
          </div>

          <div className="p-4 rounded-3xl bg-sky-soft/60 border-2 border-dashed border-sky-accent/50 space-y-2">
            <label className="text-xs font-bold uppercase tracking-wider text-navy flex items-center gap-1.5">
              <ImagePlus className="w-4 h-4 text-warm-orange" />
              {editingComic
                ? "Add or Replace Page Images (Optional)"
                : "Comic Page Images * (PNG, JPG, WebP)"}
            </label>
            <input
              type="file"
              multiple
              accept="image/*"
              onChange={handleSelectPages}
              className="block w-full text-xs text-navy-soft file:mr-3 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-xs file:font-bold file:bg-warm-orange file:text-white hover:file:bg-orange-hover cursor-pointer"
            />
            {editingComic && (
              <div className="flex items-center gap-4 pt-1 text-xs font-semibold text-navy">
                <label className="inline-flex items-center gap-1.5 cursor-pointer">
                  <input
                    type="radio"
                    name="pageMode"
                    checked={pageMode === "append"}
                    onChange={() => setPageMode("append")}
                  />
                  Append after Page {editingComic.page_count}
                </label>
                <label className="inline-flex items-center gap-1.5 cursor-pointer">
                  <input
                    type="radio"
                    name="pageMode"
                    checked={pageMode === "replace"}
                    onChange={() => setPageMode("replace")}
                  />
                  Replace all pages
                </label>
              </div>
            )}
          </div>
        </div>

        {pagePreviews.length > 0 && (
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <p className="text-xs font-bold uppercase tracking-wider text-navy">
                Page Order Preview ({pagePreviews.length}{" "}
                {pagePreviews.length === 1 ? "page" : "pages"})
              </p>
              <button
                type="button"
                onClick={() => setPageFiles([])}
                className="text-xs font-bold text-red-600 hover:underline"
              >
                Clear All Pages
              </button>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-4 md:grid-cols-6 gap-3">
              {pagePreviews.map((item, idx) => (
                <div
                  key={`${item.file.name}-${idx}`}
                  className="bg-cream rounded-2xl border border-[#E5DAC4] p-2 space-y-2"
                >
                  <div className="relative aspect-[3/4] rounded-xl overflow-hidden bg-white">
                    <img
                      src={item.url}
                      alt={`Page ${idx + 1}`}
                      className="w-full h-full object-cover"
                    />
                    <span className="absolute top-1.5 left-1.5 px-2 py-0.5 rounded-full bg-navy/90 text-white text-[10px] font-bold">
                      P{idx + 1}
                    </span>
                  </div>
                  <div className="flex items-center justify-between gap-1">
                    <button
                      type="button"
                      disabled={idx === 0}
                      onClick={() => movePage(idx, -1)}
                      className="p-1 rounded-lg bg-white border border-[#E5DAC4] disabled:opacity-35"
                    >
                      <ArrowLeft className="w-3 h-3" />
                    </button>
                    <button
                      type="button"
                      onClick={() => removePage(idx)}
                      className="p-1 rounded-lg text-red-600 hover:bg-red-50"
                    >
                      <Trash2 className="w-3 h-3" />
                    </button>
                    <button
                      type="button"
                      disabled={idx === pagePreviews.length - 1}
                      onClick={() => movePage(idx, 1)}
                      className="p-1 rounded-lg bg-white border border-[#E5DAC4] disabled:opacity-35"
                    >
                      <ArrowRight className="w-3 h-3" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        <details className="rounded-2xl bg-cream border border-[#EDE4D3] p-4">
          <summary className="text-xs font-bold text-muted-purple cursor-pointer">
            Optional: Add or Update Read-Aloud Narration Text (one line per page)
          </summary>
          <textarea
            rows={4}
            value={narrationText}
            onChange={(e) => setNarrationText(e.target.value)}
            placeholder={"Line 1: Narration for Page 1\nLine 2: Narration for Page 2..."}
            className="mt-3 w-full px-4 py-3 rounded-2xl bg-white border border-[#E5DAC4] text-xs font-medium text-navy"
          />
        </details>

        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="flex flex-wrap items-center gap-5">
            <label className="inline-flex items-center gap-2 text-sm font-semibold text-navy cursor-pointer">
              <input
                type="checkbox"
                checked={isTrending}
                onChange={(e) => setIsTrending(e.target.checked)}
                className="w-4 h-4 accent-warm-orange"
              />
              Feature in Trending Comics
            </label>

            <label className="inline-flex items-center gap-2 text-xs font-bold text-navy-soft">
              Home Priority:
              <input
                type="number"
                value={popularityScore}
                onChange={(e) => setPopularityScore(e.target.value)}
                className="w-20 px-2.5 py-1.5 rounded-xl bg-cream border border-[#E5DAC4] text-sm font-bold text-navy"
                title="Higher numbers appear first on Home Page; lower numbers appear last"
              />
            </label>
          </div>

          <button
            type="submit"
            disabled={uploading}
            className="inline-flex items-center gap-2 px-7 py-3.5 rounded-full bg-warm-orange hover:bg-orange-hover text-white font-bold text-sm shadow-pill transition-colors disabled:opacity-50"
          >
            <UploadCloud className="w-5 h-5" />
            {uploading
              ? "Saving & Building PDF..."
              : editingComic
              ? "Save Comic Changes"
              : "Publish Comic to KIDSCAPE"}
          </button>
        </div>
      </form>
    </section>
  );
}
