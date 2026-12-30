import Link from "next/link";
import { loadAllContent } from "@/lib/content";
import { Illumination, CrossDivider } from "@/components/decorations";

export default function BrowsePage() {
  const books = loadAllContent();

  return (
    <div>
      <div style={{ textAlign: "center", margin: "1.5rem 0 2rem" }}>
        <Illumination size={70} letter="M" />
        <h2 className="h2" style={{ fontSize: "24px", marginTop: "1rem" }}>
          Browse
        </h2>
      </div>

      <CrossDivider />

      {books.map((book) => (
        <Link key={book.id} href={`/browse/${book.id}`} className="card-link">
          <div className="card">
            <div style={{ display: "flex", alignItems: "flex-start", gap: "1rem" }}>
              <Illumination size={44} letter={book.id === 0 ? "P" : String(book.id)} />
              <div>
                <h3 className="card-title">{book.title}</h3>
                <p className="card-meta">
                  {book.id === 0
                    ? "To all the churches of Christ"
                    : `${book.chapters.length} chapters available`}
                </p>
              </div>
            </div>
          </div>
        </Link>
      ))}
    </div>
  );
}
