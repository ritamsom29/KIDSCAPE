import Navbar from "../components/Navbar";
import Footer from "../components/Footer";
import Toast from "../components/Toast";

export default function MainLayout({ children }) {
  return (
    <div className="min-h-screen flex flex-col bg-cream text-navy">
      <Navbar />
      <main className="flex-1">{children}</main>
      <Footer />
      <Toast />
    </div>
  );
}
