import { useEffect, useImperativeHandle, useRef, forwardRef } from "react";
import { PageFlip } from "page-flip";
import { resolveAssetUrl } from "../../services/api";

/**
 * Interactive 3D Comic Book powered by StPageFlip (page-flip).
 * - Desktop (>=760px container): Realistic two-page open comic book spread.
 * - Mobile (<760px container): Automatic single-page portrait mode with touch swipe.
 * - Performance: Lazy-loads page images and preloads nearby spreads.
 */
const PageFlipBook = forwardRef(function PageFlipBook(
  {
    pages = [],
    initialPage = 1,
    zoom = 1,
    onPageChange,
    onOrientationChange,
  },
  ref
) {
  const containerRef = useRef(null);
  const flipInstanceRef = useRef(null);
  const pageImgRefs = useRef([]);
  const onPageChangeRef = useRef(onPageChange);
  const onOrientationRef = useRef(onOrientationChange);

  useEffect(() => {
    onPageChangeRef.current = onPageChange;
    onOrientationRef.current = onOrientationChange;
  }, [onPageChange, onOrientationChange]);

  const hydrateNearbyPages = (centerIndex) => {
    const start = Math.max(0, centerIndex - 2);
    const end = Math.min(pages.length - 1, centerIndex + 4);
    for (let i = start; i <= end; i++) {
      const img = pageImgRefs.current[i];
      if (img && img.dataset.src && !img.getAttribute("src")) {
        img.src = img.dataset.src;
      }
    }
  };

  useImperativeHandle(ref, () => ({
    flipNext: () => {
      try {
        flipInstanceRef.current?.flipNext("top");
      } catch {
        // ignore if already at last page
      }
    },
    flipPrev: () => {
      try {
        flipInstanceRef.current?.flipPrev("top");
      } catch {
        // ignore if already at first page
      }
    },
    turnToPage: (oneBasedPage) => {
      const idx = Math.max(0, Math.min(pages.length - 1, oneBasedPage - 1));
      hydrateNearbyPages(idx);
      try {
        flipInstanceRef.current?.flip(idx, "top");
      } catch {
        flipInstanceRef.current?.turnToPage(idx);
      }
    },
  }));

  useEffect(() => {
    const container = containerRef.current;
    if (!container || pages.length === 0) return;

    container.innerHTML = "";
    pageImgRefs.current = [];

    const host = document.createElement("div");
    host.className = "w-full mx-auto";
    container.appendChild(host);

    const startIdx = Math.max(0, Math.min(pages.length - 1, initialPage - 1));

    const pageNodes = pages.map((page, idx) => {
      const wrapper = document.createElement("div");
      const isHard = idx === 0 || idx === pages.length - 1;
      wrapper.dataset.density = isHard ? "hard" : "soft";
      wrapper.className =
        "comic-page-surface paper-grain relative w-full h-full bg-[#FFFDF8] select-none overflow-hidden";

      // Subtle inner spine gradient
      const spine = document.createElement("div");
      spine.className =
        "pointer-events-none absolute inset-y-0 left-0 w-6 bg-gradient-to-r from-[#18243E]/10 to-transparent z-10";
      wrapper.appendChild(spine);

      // Warm skeleton placeholder while image loads
      const placeholder = document.createElement("div");
      placeholder.className =
        "absolute inset-0 flex flex-col items-center justify-center bg-[#FAF4E8] text-[#7B68AE] text-xs font-semibold";
      placeholder.innerHTML = `<span>Loading Page ${page.page_number}...</span>`;
      wrapper.appendChild(placeholder);

      const img = document.createElement("img");
      img.alt = page.panel_caption || `Comic page ${page.page_number}`;
      img.draggable = false;
      img.className =
        "relative z-[1] w-full h-full object-contain bg-[#FFFDF8] transition-opacity duration-300 opacity-0";
      const resolved = resolveAssetUrl(page.image_url);
      img.dataset.src = resolved;

      // Load initial nearby pages immediately; defer distant pages
      if (Math.abs(idx - startIdx) <= 3 || idx === 0) {
        img.src = resolved;
      }

      img.onload = () => {
        img.classList.remove("opacity-0");
        img.classList.add("opacity-100");
        placeholder.style.display = "none";
      };

      pageImgRefs.current[idx] = img;
      wrapper.appendChild(img);

      // Page corner number tag (subtle print feel)
      if (idx > 0) {
        const badge = document.createElement("span");
        badge.className =
          "pointer-events-none absolute bottom-2.5 right-3 z-20 px-2 py-0.5 rounded-full bg-white/85 text-[10px] font-bold text-[#18243E] shadow-sm border border-[#EDE4D3]";
        badge.textContent = String(page.page_number);
        wrapper.appendChild(badge);
      }

      return wrapper;
    });

    const pageFlip = new PageFlip(host, {
      width: 465,
      height: 620,
      size: "stretch",
      minWidth: 320,
      maxWidth: 620,
      minHeight: 426,
      maxHeight: 826,
      maxShadowOpacity: 0.48,
      drawShadow: true,
      showCover: true,
      mobileScrollSupport: true,
      usePortrait: true,
      flippingTime: 650,
      startPage: startIdx,
      swipeDistance: 25,
      showPageCorners: true,
    });

    pageFlip.on("flip", (e) => {
      const idx = typeof e.data === "number" ? e.data : 0;
      hydrateNearbyPages(idx);
      onPageChangeRef.current?.(idx + 1);
    });

    pageFlip.on("changeOrientation", (e) => {
      onOrientationRef.current?.(e.data);
    });

    pageFlip.on("init", (e) => {
      onOrientationRef.current?.(e.data?.mode || "landscape");
    });

    pageFlip.loadFromHTML(pageNodes);
    flipInstanceRef.current = pageFlip;

    return () => {
      try {
        pageFlip.destroy();
      } catch {
        // ignore cleanup error
      }
      flipInstanceRef.current = null;
      if (container) container.innerHTML = "";
    };
  }, [pages]);

  return (
    <div className="w-full overflow-auto flex items-center justify-center py-2">
      <div
        style={{
          transform: `scale(${zoom})`,
          transformOrigin: "center top",
          transition: "transform 200ms ease",
        }}
        className="w-full max-w-[1160px] mx-auto px-2 sm:px-6"
      >
        <div
          ref={containerRef}
          className="w-full min-h-[440px] sm:min-h-[580px] flex items-center justify-center"
        />
      </div>
    </div>
  );
});

export default PageFlipBook;
