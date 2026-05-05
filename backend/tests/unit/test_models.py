"""Unit tests for app.models module."""

from datetime import datetime


class TestProjectModel:
    """Test Project model dataclass."""

    def test_create_project(self):
        """Project can be created with all required fields."""
        from app.models.project import Project, ProjectStatus

        now = datetime.now().isoformat()
        project = Project(
            project_id="proj_123",
            name="Test Project",
            status=ProjectStatus.CREATED,
            created_at=now,
            updated_at=now,
        )
        assert project.project_id == "proj_123"
        assert project.name == "Test Project"
        assert project.status == ProjectStatus.CREATED

    def test_project_default_files(self):
        """Project has empty files list by default."""
        from app.models.project import Project, ProjectStatus

        now = datetime.now().isoformat()
        project = Project(
            project_id="proj_files",
            name="Files",
            status=ProjectStatus.CREATED,
            created_at=now,
            updated_at=now,
        )
        assert project.files == []

    def test_project_with_ontology(self):
        """Project accepts ontology data."""
        from app.models.project import Project, ProjectStatus

        now = datetime.now().isoformat()
        project = Project(
            project_id="proj_onto",
            name="Onto",
            status=ProjectStatus.CREATED,
            created_at=now,
            updated_at=now,
            ontology={"entity_types": []},
        )
        assert project.ontology == {"entity_types": []}


class TestTaskModel:
    """Test Task model dataclass."""

    def test_create_task(self):
        """Task can be created with all required fields."""
        from app.models.task import Task, TaskStatus

        now = datetime.now()
        task = Task(
            task_id="task_1",
            task_type="graph_build",
            status=TaskStatus.PENDING,
            created_at=now,
            updated_at=now,
        )
        assert task.task_id == "task_1"
        assert task.task_type == "graph_build"
        assert task.status == TaskStatus.PENDING

    def test_task_default_progress(self):
        """Task has default progress of 0."""
        from app.models.task import Task, TaskStatus

        now = datetime.now()
        task = Task(
            task_id="task_2",
            task_type="test",
            status=TaskStatus.PENDING,
            created_at=now,
            updated_at=now,
        )
        assert task.progress == 0

    def test_task_message_default(self):
        """Task has default empty message."""
        from app.models.task import Task, TaskStatus

        now = datetime.now()
        task = Task(
            task_id="task_msg",
            task_type="test",
            status=TaskStatus.PENDING,
            created_at=now,
            updated_at=now,
        )
        assert task.message == ""
