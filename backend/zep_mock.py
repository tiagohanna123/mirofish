"""
Mock local do Zep Cloud para MiroFish
Armazena grafos em JSON local, imita a API do zep_cloud.client.Zep
"""

import json
import os
import uuid
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "zep_mock_data")
os.makedirs(DATA_DIR, exist_ok=True)


class EntityNode:
    def __init__(
        self,
        uuid="",
        name="",
        entity_type="Person",
        summary="",
        properties=None,
        created_at="",
        labels=None,
        attributes=None,
    ):
        self.uuid = uuid
        self.uuid_ = uuid
        self.name = name
        self.entity_type = entity_type
        self.summary = summary
        self.properties = properties or {}
        self.labels = labels or []
        self.created_at = created_at
        self.attributes = attributes or {}

    def to_dict(self):
        return {
            "uuid": self.uuid,
            "name": self.name,
            "entity_type": self.entity_type,
            "summary": self.summary,
        }


class EntityEdge:
    def __init__(
        self,
        uuid="",
        source_node_uuid="",
        target_node_uuid="",
        edge_type="RELATED_TO",
        properties=None,
        name="",
        fact="",
    ):
        self.uuid = uuid
        self.uuid_ = uuid
        self.source_node_uuid = source_node_uuid
        self.target_node_uuid = target_node_uuid
        self.edge_type = edge_type
        self.properties = properties or {}
        self.name = name
        self.fact = fact
        self.attributes = properties or {}


class EntityEdgeSourceTarget:
    def __init__(self, source="", target=""):
        self.source = source
        self.target = target


class EpisodeData:
    def __init__(self, uuid="", content="", data="", type="text"):
        self.uuid = uuid or data
        self.content = content or data
        self.uuid_ = self.uuid
        self.type = type
        self.processed = True

    def to_dict(self):
        return {"uuid": self.uuid, "processed": self.processed}


class GraphNodeOps:
    def __init__(self, graph_ref=None):
        self.graph_ref = graph_ref

    def get(self, uuid_=None, **kwargs):
        return EntityNode(uuid=uuid_ or "", name="mock", entity_type="Person")

    def get_entity_edges(self, node_uuid=None, **kwargs):
        return []

    def get_by_graph_id(self, graph_id, limit=100, uuid_cursor=None, **kwargs):
        """Read nodes from local JSON storage"""
        g = self.graph_ref.client._load_graph(graph_id) if self.graph_ref else None
        if not g:
            return []
        nodes_data = g.get("nodes", [])
        if uuid_cursor:
            try:
                idx = next(i for i, n in enumerate(nodes_data) if n.get("uuid") == uuid_cursor)
                nodes_data = nodes_data[idx + 1 :]
            except StopIteration:
                return []
        batch = nodes_data[:limit]
        return [
            EntityNode(
                uuid=n.get("uuid", ""),
                name=n.get("name", ""),
                entity_type=n.get("entity_type", "Person"),
                summary=n.get("summary", ""),
                labels=n.get("labels", [n.get("entity_type", "Person")]),
                attributes={"full_name": n.get("name", ""), "specialty": n.get("entity_type", "")},
            )
            for n in batch
        ]


class GraphEpisodeOps:
    @staticmethod
    def get(uuid_=None, **kwargs):
        ed = EpisodeData(uuid=uuid_, content="processed")
        ed.processed = True
        return ed


class GraphEdgeOps:
    def __init__(self, graph_ref=None):
        self.graph_ref = graph_ref

    def get_by_graph_id(self, graph_id, limit=100, uuid_cursor=None, **kwargs):
        """Read edges from local JSON storage"""
        g = self.graph_ref.client._load_graph(graph_id) if self.graph_ref else None
        if not g:
            return []
        edges_data = g.get("edges", [])
        if uuid_cursor:
            try:
                idx = next(i for i, e in enumerate(edges_data) if e.get("uuid") == uuid_cursor)
                edges_data = edges_data[idx + 1 :]
            except StopIteration:
                return []
        batch = edges_data[:limit]
        result = []
        for e in batch:
            edge = EntityEdge(
                uuid=e.get("uuid", ""),
                source_node_uuid=e.get("source_node_uuid", ""),
                target_node_uuid=e.get("target_node_uuid", ""),
                edge_type=e.get("edge_type", "RELATED_TO"),
            )
            edge.uuid_ = edge.uuid
            result.append(edge)
        return result


class _Graph:
    def __init__(self, client):
        self.client = client
        self.node = GraphNodeOps(graph_ref=self)
        self.episode = GraphEpisodeOps()
        self.edge = GraphEdgeOps(graph_ref=self)

    def create(self, name="Graph", **kwargs):
        graph_id = f"mirofish_{uuid.uuid4().hex[:16]}"
        g = {
            "graph_id": graph_id,
            "name": name,
            "created_at": datetime.now().isoformat(),
            "nodes": [],
            "edges": [],
            "ontology": None,
            "episodes": {},
        }
        self.client._save_graph(graph_id, g)
        self.client.current_graph_id = graph_id
        return graph_id

    def set_ontology(self, graph_id, ontology):
        g = self.client._load_graph(graph_id)
        if g:
            g["ontology"] = ontology
            self.client._save_graph(graph_id, g)

    def add_batch(self, graph_id, episodes, **kwargs):
        g = self.client._load_graph(graph_id)
        if not g:
            return []
        results = []
        for ep in episodes:
            ep_uuid = f"ep_{uuid.uuid4().hex[:12]}"
            g["episodes"][ep_uuid] = {
                "uuid": ep_uuid,
                "content": getattr(ep, "content", str(ep)),
                "created_at": datetime.now().isoformat(),
                "processed": True,
            }
            results.append(EpisodeData(uuid=ep_uuid, content=""))
        self.client._save_graph(graph_id, g)
        return results

    def search(self, graph_id, query, **kwargs):
        return type("SearchResult", (), {"results": [], "total_count": 0})()

    def delete(self, graph_id):
        path = self.client._graph_path(graph_id)
        if os.path.exists(path):
            os.remove(path)


class Zep:
    def __init__(self, api_key=""):
        self.api_key = api_key
        self._graph_instance = _Graph(self)
        self.current_graph_id = None

    @property
    def graph(self):
        return self._graph_instance

    def _graph_path(self, graph_id):
        return os.path.join(DATA_DIR, f"{graph_id}.json")

    def _save_graph(self, graph_id, data):
        with open(self._graph_path(graph_id), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def _load_graph(self, graph_id):
        path = self._graph_path(graph_id)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        return None


# Re-export for imports like: from zep_cloud.external_clients.ontology import ...
class external_clients:
    class ontology:
        EntityModel = type("EntityModel", (), {})
        EntityText = type("EntityText", (), {})
        EdgeModel = type("EdgeModel", (), {})


# Error classes for import compatibility
class InternalServerError(Exception):
    pass


class ApiError(Exception):
    pass


class NotFoundError(Exception):
    pass


class BadRequestError(Exception):
    pass
