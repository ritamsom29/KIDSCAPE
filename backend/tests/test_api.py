import sys
from pathlib import Path

from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.main import app  # noqa: E402


def run_all_tests() -> None:
    with TestClient(app) as client:
        # 1. Health & Storage Status
        r = client.get("/api/health")
        assert r.status_code == 200, r.text
        assert r.json()["status"] == "ok"

        r = client.get("/api/storage/status")
        assert r.status_code == 200, r.text

        # 2. Unauthenticated users CANNOT fetch comics, pages, or PDFs; Demo login is disabled
        assert client.post("/api/auth/demo", json={"role": "child"}).status_code == 403
        assert client.get("/api/comics").status_code == 401
        assert client.get("/api/comics/little-explorer").status_code == 401
        assert client.get("/api/comics/little-explorer/pages").status_code == 401
        assert client.get("/api/comics/little-explorer/download").status_code == 401

        # 3. Sign in with Child account email & password
        r = client.post(
            "/api/auth/login",
            json={"email": "leo.reader@kidscape.app", "password": "kidscape123"},
        )
        assert r.status_code == 200, r.text
        child_headers = {"Authorization": f"Bearer {r.json()['access_token']}"}

        # Comics list, filter, sort, search (authenticated)
        r = client.get("/api/comics", headers=child_headers)
        assert r.status_code == 200, r.text
        comics = r.json()
        assert len(comics) >= 5, f"Expected at least 5 comics, got {len(comics)}"

        r = client.get("/api/comics?category=Adventure", headers=child_headers)
        assert r.status_code == 200
        assert any(c["slug"] == "little-explorer" for c in r.json())

        r = client.get("/api/comics?q=Tenali", headers=child_headers)
        assert r.status_code == 200
        assert len(r.json()) >= 1

        # Categories & Characters
        r = client.get("/api/comics/categories")
        assert r.status_code == 200
        assert len(r.json()) >= 8

        r = client.get("/api/characters")
        assert r.status_code == 200
        assert len(r.json()) >= 6

        # 4. Comic Details, Pages (18 pages), PDF Download (authenticated)
        r = client.get("/api/comics/little-explorer", headers=child_headers)
        assert r.status_code == 200
        detail = r.json()
        assert detail["page_count"] == 18
        assert len(detail["characters"]) >= 3

        r = client.get("/api/comics/little-explorer/pages", headers=child_headers)
        assert r.status_code == 200
        pages = r.json()
        assert len(pages) == 18
        assert pages[0]["page_number"] == 1

        r = client.get("/api/comics/little-explorer/download", headers=child_headers)
        assert r.status_code == 200
        assert r.headers["content-type"] == "application/pdf"
        assert len(r.content) > 10000

        # 5. Child library + RBAC parent block
        r = client.get("/api/library/summary", headers=child_headers)
        assert r.status_code == 200, r.text
        summary = r.json()
        assert len(summary["currently_reading"]) >= 1

        # Child must be blocked from Parent Dashboard
        r = client.get("/api/parent/overview", headers=child_headers)
        assert r.status_code == 403, f"Expected 403 for child, got {r.status_code}"

        # 6. Progress update, bookmark toggle, favourite toggle
        r = client.post(
            "/api/progress",
            headers=child_headers,
            json={"comic_id": detail["id"], "current_page": 9, "completed": False},
        )
        assert r.status_code == 200, r.text
        assert r.json()["progress"]["current_page"] == 9

        r = client.post(
            "/api/bookmarks",
            headers=child_headers,
            json={"comic_id": detail["id"], "page_number": 9, "note": "Bridge Puzzle"},
        )
        assert r.status_code == 200, r.text

        # 7. Parent login & overview + settings update
        r = client.post(
            "/api/auth/login",
            json={"email": "parent@kidscape.app", "password": "parent123"},
        )
        assert r.status_code == 200, r.text
        parent_headers = {"Authorization": f"Bearer {r.json()['access_token']}"}

        r = client.get("/api/parent/overview", headers=parent_headers)
        assert r.status_code == 200, r.text
        overview = r.json()
        assert overview["stats"]["total_catalog_comics"] >= 5

        r = client.patch(
            "/api/parent/settings",
            headers=parent_headers,
            json={"daily_goal_minutes": 30},
        )
        assert r.status_code == 200, r.text
        assert r.json()["daily_goal_minutes"] == 30

        # 8. Static WebP image check
        r = client.get("/storage/kidscape-library/comics/little-explorer/cover.webp")
        assert r.status_code == 200
        r = client.get("/storage/kidscape-library/comics/little-explorer/pages/page-02.webp")
        assert r.status_code == 200

        # 9. Admin-Only Categories, Image-Only Comic Upload, Comic Edit & Delete
        import io
        from PIL import Image
        buf1 = io.BytesIO()
        Image.new("RGB", (600, 800), "#FDE68A").save(buf1, format="PNG")
        buf2 = io.BytesIO()
        Image.new("RGB", (600, 800), "#F27D42").save(buf2, format="PNG")
        buf3 = io.BytesIO()
        Image.new("RGB", (600, 800), "#5BA8E6").save(buf3, format="PNG")

        # Child AND Parent must be blocked (403) from Admin upload/category creation
        for hdrs in (child_headers, parent_headers):
            r = client.post(
                "/api/comics/categories",
                headers=hdrs,
                json={"name": "Blocked Genre"},
            )
            assert r.status_code == 403
            r = client.post(
                "/api/comics/upload",
                headers=hdrs,
                data={"title": "Blocked Upload", "description": "Should fail", "category": "Indian Mythology"},
                files=[("pages", ("p1.png", buf1.getvalue(), "image/png"))],
            )
            assert r.status_code == 403

        # Admin email/password login
        r = client.post(
            "/api/auth/login",
            json={"email": "admin@kidscape.app", "password": "admin123"},
        )
        assert r.status_code == 200, r.text
        admin_headers = {"Authorization": f"Bearer {r.json()['access_token']}"}

        # Admin creates a new category
        r = client.post(
            "/api/comics/categories",
            headers=admin_headers,
            json={"name": "Panchatantra Tales", "description": "Classic Indian fables", "color": "#FDE68A"},
        )
        assert r.status_code == 201, r.text
        new_cat = r.json()

        # Admin uploads image-only comic into Indian Mythology
        r = client.post(
            "/api/comics/upload",
            headers=admin_headers,
            data={
                "title": "Test Indian Mythology Story",
                "description": "Uploaded directly using image files only.",
                "category": "Indian Mythology",
                "age_group": "6-11",
            },
            files=[
                ("pages", ("page-01.png", buf1.getvalue(), "image/png")),
                ("pages", ("page-02.png", buf2.getvalue(), "image/png")),
            ],
        )
        assert r.status_code == 201, r.text
        uploaded = r.json()
        assert uploaded["page_count"] == 2

        # Admin edits the comic afterwards: rename, move to new category, append page 3
        r = client.patch(
            f"/api/comics/{uploaded['slug']}",
            headers=admin_headers,
            data={
                "title": "Edited Panchatantra Story",
                "category": "Panchatantra Tales",
                "page_mode": "append",
            },
            files=[("pages", ("page-03.png", buf3.getvalue(), "image/png"))],
        )
        assert r.status_code == 200, r.text
        edited = r.json()
        assert edited["title"] == "Edited Panchatantra Story"
        assert edited["category"] == "Panchatantra Tales"
        assert edited["page_count"] == 3

        r = client.get(f"/api/comics/{edited['slug']}/download", headers=admin_headers)
        assert r.status_code == 200
        assert r.headers["content-type"] == "application/pdf"

        # Test Home Page ordering (put edited comic first, verify order, then delete test comic)
        current_ids = [c["id"] for c in client.get("/api/comics?sort=popular", headers=admin_headers).json()]
        reordered_ids = [edited["id"]] + [cid for cid in current_ids if cid != edited["id"]]
        r = client.post(
            "/api/comics/reorder",
            headers=admin_headers,
            json={"ordered_ids": reordered_ids},
        )
        assert r.status_code == 200, r.text
        after_order = client.get("/api/comics?sort=popular", headers=admin_headers).json()
        assert after_order[0]["id"] == edited["id"]

        # Cleanup test comic & category
        r = client.delete(f"/api/comics/{edited['slug']}", headers=admin_headers)
        assert r.status_code == 200, r.text
        r = client.delete(f"/api/comics/categories/{new_cat['id']}", headers=admin_headers)
        assert r.status_code == 200, r.text

        # 10. Full Auth Flow: Register, Duplicate 409, Login, Wrong Password 401, /me, Role Checks
        import uuid
        from app.database.session import SessionLocal
        from app.models.user import User

        test_child_email = f"child_{uuid.uuid4().hex[:8]}@example.com"
        test_parent_email = f"parent_{uuid.uuid4().hex[:8]}@example.com"

        # Register child
        r = client.post(
            "/api/auth/register",
            json={
                "name": "Test Kid",
                "email": test_child_email,
                "password": "secret123",
                "role": "child",
            },
        )
        assert r.status_code == 201, r.text
        assert r.json()["user"]["role"] == "child"

        # Duplicate email rejected (409)
        r = client.post(
            "/api/auth/register",
            json={
                "name": "Test Kid",
                "email": test_child_email,
                "password": "secret123",
                "role": "child",
            },
        )
        assert r.status_code == 409

        # Wrong password rejected (401)
        r = client.post(
            "/api/auth/login",
            json={"email": test_child_email, "password": "wrongpassword"},
        )
        assert r.status_code == 401

        # Valid child login + /me
        r = client.post(
            "/api/auth/login",
            json={"email": test_child_email, "password": "secret123"},
        )
        assert r.status_code == 200, r.text
        reg_child_headers = {"Authorization": f"Bearer {r.json()['access_token']}"}
        r = client.get("/api/auth/me", headers=reg_child_headers)
        assert r.status_code == 200 and r.json()["email"] == test_child_email

        # Register & login parent
        r = client.post(
            "/api/auth/register",
            json={
                "name": "Test Parent",
                "email": test_parent_email,
                "password": "secret123",
                "role": "parent",
            },
        )
        assert r.status_code == 201, r.text
        reg_parent_headers = {"Authorization": f"Bearer {r.json()['access_token']}"}
        assert client.get("/api/parent/overview", headers=reg_parent_headers).status_code == 200

        # Admin email/password login + /parent access
        r = client.post(
            "/api/auth/login",
            json={"email": "admin@kidscape.app", "password": "admin123"},
        )
        assert r.status_code == 200, r.text
        email_admin_headers = {"Authorization": f"Bearer {r.json()['access_token']}"}
        assert client.get("/api/parent/overview", headers=email_admin_headers).status_code == 200

        # Clean up temporary test users
        db = SessionLocal()
        try:
            db.query(User).filter(User.email.in_([test_child_email, test_parent_email])).delete(
                synchronize_session=False
            )
            db.commit()
        finally:
            db.close()

    print("ALL KIDSCAPE BACKEND API TESTS PASSED!")


if __name__ == "__main__":
    run_all_tests()
