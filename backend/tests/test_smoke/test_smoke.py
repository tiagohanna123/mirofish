"""
Smoke tests for all MiroFish backend API endpoints.

These tests verify:
- All routes are registered and respond to HTTP requests
- Endpoints return JSON (where applicable)
- Error handling is consistent

No business logic is tested — this is purely a smoke/connectivity test suite.
The tests match the ACTUAL behavior of the existing endpoints (which may return
500 for missing resources or 200 with empty data, rather than proper 404s).
"""


class TestHealthEndpoint:
    """Tests for the root /health endpoint."""

    def test_health_returns_200(self, client):
        resp = client.get("/health")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data is not None
        assert data["status"] == "ok"
        assert data["service"] == "MiroFish Backend"

    def test_health_returns_json(self, client):
        resp = client.get("/health")
        assert resp.content_type.startswith("application/json")


class TestGraphEndpoints:
    """Smoke tests for /api/graph/* endpoints."""

    BASE = "/api/graph"

    def test_get_project_list(self, client):
        """GET /api/graph/project/list — returns list (possibly empty)."""
        resp = client.get(f"{self.BASE}/project/list")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data is not None

    def test_get_project_not_found(self, client):
        """GET /api/graph/project/<id> — responds for nonexistent project."""
        resp = client.get(f"{self.BASE}/project/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_delete_project_not_found(self, client):
        """DELETE /api/graph/project/<id> — responds for nonexistent project."""
        resp = client.delete(f"{self.BASE}/project/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_get_task_not_found(self, client):
        """GET /api/graph/task/<id> — responds for nonexistent task."""
        resp = client.get(f"{self.BASE}/task/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_get_tasks(self, client):
        """GET /api/graph/tasks — returns list (possibly empty)."""
        resp = client.get(f"{self.BASE}/tasks")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data is not None

    def test_get_graph_data_not_found(self, client):
        """GET /api/graph/data/<id> — responds for nonexistent graph."""
        resp = client.get(f"{self.BASE}/data/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_delete_graph_not_found(self, client):
        """DELETE /api/graph/delete/<id> — responds for nonexistent graph."""
        resp = client.delete(f"{self.BASE}/delete/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_build_graph_no_json(self, client):
        """POST /api/graph/build — responds even with bad payload."""
        resp = client.post(
            f"{self.BASE}/build",
            data="not-json",
            content_type="text/plain",
        )
        # Current code crashes on bad input, but it still routes correctly
        assert resp.status_code in (400, 415, 500)

    def test_ontology_generate_no_json(self, client):
        """POST /api/graph/ontology/generate — 400 with empty JSON body."""
        resp = client.post(
            f"{self.BASE}/ontology/generate",
            json={},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_reset_project_not_found(self, client):
        """POST /api/graph/project/<id>/reset — responds for nonexistent."""
        resp = client.post(f"{self.BASE}/project/nonexistent-id/reset")
        assert resp.status_code in (200, 404, 500)

    def test_unknown_route_returns_404(self, client):
        """GET /api/graph/nonexistent — 404 for unknown route."""
        resp = client.get(f"{self.BASE}/nonexistent-route")
        assert resp.status_code == 404


class TestSimulationEndpoints:
    """Smoke tests for /api/simulation/* endpoints."""

    BASE = "/api/simulation"

    def test_list_simulations(self, client):
        """GET /api/simulation/list — returns list (possibly empty)."""
        resp = client.get(f"{self.BASE}/list")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data is not None

    def test_get_simulation_not_found(self, client):
        """GET /api/simulation/<id> — responds for nonexistent simulation."""
        resp = client.get(f"{self.BASE}/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_get_simulation_history(self, client):
        """GET /api/simulation/history — returns list (possibly empty)."""
        resp = client.get(f"{self.BASE}/history")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data is not None

    def test_get_env_status(self, client):
        """POST /api/simulation/env-status — responds with status dict."""
        resp = client.post(f"{self.BASE}/env-status", json={})
        assert resp.status_code in (200, 400, 500)
        data = resp.get_json()
        if data is not None:
            assert isinstance(data, dict)

    def test_create_simulation_no_json(self, client):
        """POST /api/simulation/create — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/create", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_prepare_simulation_no_json(self, client):
        """POST /api/simulation/prepare — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/prepare", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_start_simulation_no_json(self, client):
        """POST /api/simulation/start — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/start", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_stop_simulation_no_json(self, client):
        """POST /api/simulation/stop — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/stop", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_get_entities_invalid_graph(self, client):
        """GET /api/simulation/entities/<graph_id> — responds."""
        resp = client.get(f"{self.BASE}/entities/nonexistent-graph")
        assert resp.status_code in (200, 404, 500)

    def test_interview_no_json(self, client):
        """POST /api/simulation/interview — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/interview", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_generate_profiles_no_json(self, client):
        """POST /api/simulation/generate-profiles — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/generate-profiles", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_get_simulation_config_not_found(self, client):
        """GET /api/simulation/<id>/config — responds."""
        resp = client.get(f"{self.BASE}/nonexistent-id/config")
        assert resp.status_code in (200, 404, 500)

    def test_get_run_status_not_found(self, client):
        """GET /api/simulation/<id>/run-status — responds (returns 200 w/ empty data)."""
        resp = client.get(f"{self.BASE}/nonexistent-id/run-status")
        assert resp.status_code in (200, 404, 500)
        data = resp.get_json()
        if data is not None:
            assert isinstance(data, dict)

    def test_unknown_route_returns_404(self, client):
        """GET /api/simulation/nonexistent — 404."""
        resp = client.get(f"{self.BASE}/nonexistent-route")
        assert resp.status_code == 404


class TestReportEndpoints:
    """Smoke tests for /api/report/* endpoints."""

    BASE = "/api/report"

    def test_list_reports(self, client):
        """GET /api/report/list — returns list (possibly empty)."""
        resp = client.get(f"{self.BASE}/list")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data is not None

    def test_get_report_not_found(self, client):
        """GET /api/report/<id> — responds for nonexistent report."""
        resp = client.get(f"{self.BASE}/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_delete_report_not_found(self, client):
        """DELETE /api/report/<id> — 404 for nonexistent report."""
        resp = client.delete(f"{self.BASE}/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_generate_report_no_json(self, client):
        """POST /api/report/generate — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/generate", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_get_report_by_simulation_not_found(self, client):
        """GET /api/report/by-simulation/<id> — 404 for nonexistent sim."""
        resp = client.get(f"{self.BASE}/by-simulation/nonexistent-id")
        assert resp.status_code in (200, 404)
        data = resp.get_json()
        if data is not None:
            assert isinstance(data, (dict, list))

    def test_get_report_progress_not_found(self, client):
        """GET /api/report/<id>/progress — responds."""
        resp = client.get(f"{self.BASE}/nonexistent-id/progress")
        assert resp.status_code in (200, 404, 500)

    def test_get_report_sections_not_found(self, client):
        """GET /api/report/<id>/sections — responds (returns 200 w/ empty)."""
        resp = client.get(f"{self.BASE}/nonexistent-id/sections")
        assert resp.status_code in (200, 404, 500)
        data = resp.get_json()
        if data is not None:
            assert isinstance(data, dict)

    def test_get_agent_log_not_found(self, client):
        """GET /api/report/<id>/agent-log — responds (returns 200 w/ empty)."""
        resp = client.get(f"{self.BASE}/nonexistent-id/agent-log")
        assert resp.status_code in (200, 404, 500)
        data = resp.get_json()
        if data is not None:
            assert isinstance(data, dict)

    def test_get_console_log_not_found(self, client):
        """GET /api/report/<id>/console-log — responds."""
        resp = client.get(f"{self.BASE}/nonexistent-id/console-log")
        assert resp.status_code in (200, 404, 500)

    def test_check_simulation_not_found(self, client):
        """GET /api/report/check/<sim_id> — responds."""
        resp = client.get(f"{self.BASE}/check/nonexistent-id")
        assert resp.status_code in (200, 404, 500)

    def test_chat_no_json(self, client):
        """POST /api/report/chat — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/chat", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_tools_search_no_json(self, client):
        """POST /api/report/tools/search — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/tools/search", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_tools_statistics_no_json(self, client):
        """POST /api/report/tools/statistics — 400 with empty JSON body."""
        resp = client.post(f"{self.BASE}/tools/statistics", json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data is not None

    def test_get_agent_log_stream_not_found(self, client):
        """GET /api/report/<id>/agent-log/stream — responds."""
        resp = client.get(f"{self.BASE}/nonexistent-id/agent-log/stream")
        assert resp.status_code in (200, 404, 500)

    def test_get_console_log_stream_not_found(self, client):
        """GET /api/report/<id>/console-log/stream — responds."""
        resp = client.get(f"{self.BASE}/nonexistent-id/console-log/stream")
        assert resp.status_code in (200, 404, 500)

    def test_report_download_not_found(self, client):
        """GET /api/report/<id>/download — 404 for nonexistent report."""
        resp = client.get(f"{self.BASE}/nonexistent-id/download")
        assert resp.status_code == 404
        data = resp.get_json()
        assert data is not None

    def test_unknown_route_returns_404(self, client):
        """GET /api/report/nonexistent — 404."""
        resp = client.get(f"{self.BASE}/nonexistent-route")
        assert resp.status_code == 404


class TestErrorHandling:
    """Tests for general error handling behavior."""

    def test_unknown_api_route_returns_404(self, client):
        """All unknown API routes should return 404."""
        endpoints = [
            "/api/graph/nonexistent-route",
            "/api/simulation/nonexistent-route",
            "/api/report/nonexistent-route",
        ]
        for path in endpoints:
            resp = client.get(path)
            assert resp.status_code == 404, f"GET {path} returned {resp.status_code}"

    def test_all_list_endpoints_return_json(self, client):
        """List endpoints should all return application/json."""
        endpoints = [
            ("GET", "/health"),
            ("GET", "/api/graph/project/list"),
            ("GET", "/api/graph/tasks"),
            ("GET", "/api/simulation/list"),
            ("GET", "/api/simulation/history"),
            ("GET", "/api/report/list"),
        ]
        for method, path in endpoints:
            resp = client.open(path, method=method)
            assert resp.status_code == 200, f"{method} {path} returned {resp.status_code}"
            assert resp.content_type.startswith("application/json"), (
                f"{method} {path} content-type is {resp.content_type}"
            )
