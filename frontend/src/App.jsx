import { BrowserRouter, Route, Routes } from "react-router-dom";
import { AuthProvider } from "./context/AuthContext";
import { LibraryProvider } from "./context/LibraryContext";
import MainLayout from "./layouts/MainLayout";
import HomePage from "./pages/HomePage";
import ExplorePage from "./pages/ExplorePage";
import CategoriesPage from "./pages/CategoriesPage";
import ComicDetailsPage from "./pages/ComicDetailsPage";
import ReaderPage from "./pages/ReaderPage";
import CharactersPage from "./pages/CharactersPage";
import MyLibraryPage from "./pages/MyLibraryPage";
import ParentDashboardPage from "./pages/ParentDashboardPage";
import AdminStudioPage from "./pages/AdminStudioPage";
import AuthPage from "./pages/AuthPage";
import RequireAuth from "./components/RequireAuth";

export default function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <LibraryProvider>
          <Routes>
            {/* Full-viewport 3D Reader route without marketing header/footer */}
            <Route
              path="/read/:comicId"
              element={
                <RequireAuth>
                  <ReaderPage />
                </RequireAuth>
              }
            />

            {/* Standard Site Layout routes */}
            <Route
              path="/"
              element={
                <MainLayout>
                  <HomePage />
                </MainLayout>
              }
            />
            <Route
              path="/explore"
              element={
                <MainLayout>
                  <RequireAuth>
                    <ExplorePage />
                  </RequireAuth>
                </MainLayout>
              }
            />
            <Route
              path="/categories"
              element={
                <MainLayout>
                  <RequireAuth>
                    <CategoriesPage />
                  </RequireAuth>
                </MainLayout>
              }
            />
            <Route
              path="/comics/:comicId"
              element={
                <MainLayout>
                  <RequireAuth>
                    <ComicDetailsPage />
                  </RequireAuth>
                </MainLayout>
              }
            />
            <Route
              path="/characters"
              element={
                <MainLayout>
                  <CharactersPage />
                </MainLayout>
              }
            />
            <Route
              path="/library"
              element={
                <MainLayout>
                  <RequireAuth>
                    <MyLibraryPage />
                  </RequireAuth>
                </MainLayout>
              }
            />
            <Route
              path="/parent"
              element={
                <MainLayout>
                  <ParentDashboardPage />
                </MainLayout>
              }
            />
            <Route
              path="/admin"
              element={
                <MainLayout>
                  <AdminStudioPage />
                </MainLayout>
              }
            />
            <Route
              path="/auth"
              element={
                <MainLayout>
                  <AuthPage />
                </MainLayout>
              }
            />
          </Routes>
        </LibraryProvider>
      </AuthProvider>
    </BrowserRouter>
  );
}
