export function ComicGridSkeleton({ count = 4 }) {
  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
      {Array.from({ length: count }).map((_, idx) => (
        <div
          key={idx}
          className="bg-white rounded-3xl border border-[#EDE4D3] overflow-hidden animate-pulse"
        >
          <div className="aspect-[3/4] bg-cream-deep" />
          <div className="p-5 space-y-3">
            <div className="h-5 bg-cream-deep rounded-full w-3/4" />
            <div className="h-3.5 bg-cream-deep rounded-full w-full" />
            <div className="h-3.5 bg-cream-deep rounded-full w-2/3" />
          </div>
        </div>
      ))}
    </div>
  );
}
