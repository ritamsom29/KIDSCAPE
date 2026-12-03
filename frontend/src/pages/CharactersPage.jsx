import { useEffect, useState } from "react";
import { Users } from "lucide-react";
import { api } from "../services/api";
import CharacterCard from "../components/CharacterCard";

export default function CharactersPage() {
  const [characters, setCharacters] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .getCharacters()
      .then(setCharacters)
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-10">
      <div className="space-y-2 max-w-2xl">
        <span className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-muted-purple">
          <Users className="w-3.5 h-3.5" /> Character Gallery
        </span>
        <h1 className="font-display text-3xl sm:text-4xl font-bold text-navy">
          Meet the Heroes of KIDSCAPE
        </h1>
        <p className="text-navy-soft">
          From curious mapmakers and talking forest foxes to starry dreamers and
          sky-blue robots—discover the friends waiting inside every comic book.
        </p>
      </div>

      {loading ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {[1, 2, 3].map((i) => (
            <div
              key={i}
              className="h-96 rounded-3xl bg-white border border-[#EDE4D3] animate-pulse"
            />
          ))}
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {characters.map((ch, idx) => (
            <CharacterCard key={ch.id} character={ch} index={idx} />
          ))}
        </div>
      )}
    </div>
  );
}
