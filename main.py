
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

from agents.research_agent import research_topic
from agents.strategist_agent import create_content_strategy
from agents.writer_agent import write_content
from agents.reviewer_agent import review_content
from database.database import create_table, save_content


class CreatorFlowServer(BaseHTTPRequestHandler):

    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        content_length = int(self.headers.get("Content-Length", 0))

        if content_length <= 0:
            raise ValueError("Empty request")

        data = json.loads(
            self.rfile.read(content_length).decode("utf-8")
        )

        if not isinstance(data, dict):
            raise ValueError("Invalid JSON object")

        return data

    def do_GET(self):
        self._send_json(200, {
            "project": "CreatorFlow AI",
            "status": "running",
            "agents": [
                "Research Agent",
                "Content Strategist Agent",
                "Content Writer Agent",
                "Quality Reviewer Agent"
            ]
        })

    def do_POST(self):

        try:
            data = self._read_json()

            # 1. RESEARCH AGENT
            if self.path in ["/", "/research"]:

                topic = data.get("Content Topic")
                platform = data.get("Platform")

                if not all(
                    isinstance(v, str) and v.strip()
                    for v in [topic, platform]
                ):
                    self._send_json(400, {
                        "status": "error",
                        "message": "Content Topic and Platform are required."
                    })
                    return

                result = research_topic(
                    topic.strip(), platform.strip()
                )

                self._send_json(200, {
                    "status": "success",
                    "agent": "Research Agent",
                    "research": result
                })
                return

            # 2. STRATEGIST AGENT
            if self.path == "/strategist":

                research = data.get("Research")
                topic = data.get("Content Topic")
                platform = data.get("Platform")

                if not all(
                    isinstance(v, str) and v.strip()
                    for v in [research, topic, platform]
                ):
                    self._send_json(400, {
                        "status": "error",
                        "message": "Research, Content Topic and Platform are required."
                    })
                    return

                result = create_content_strategy(
                    research.strip(),
                    topic.strip(),
                    platform.strip()
                )

                self._send_json(200, {
                    "status": "success",
                    "agent": "Content Strategist Agent",
                    "strategy": result
                })
                return

            # 3. WRITER AGENT
            if self.path == "/writer":

                strategy = data.get("Strategy")
                topic = data.get("Content Topic")
                platform = data.get("Platform")

                if not all(
                    isinstance(v, str) and v.strip()
                    for v in [strategy, topic, platform]
                ):
                    self._send_json(400, {
                        "status": "error",
                        "message": "Strategy, Content Topic and Platform are required."
                    })
                    return

                result = write_content(
                    strategy.strip(),
                    topic.strip(),
                    platform.strip()
                )

                self._send_json(200, {
                    "status": "success",
                    "agent": "Content Writer Agent",
                    "content": result
                })
                return

            # 4. QUALITY REVIEWER AGENT
            if self.path == "/review":

                content = data.get("Content")
                topic = data.get("Content Topic")
                platform = data.get("Platform")

                if not all(
                    isinstance(v, str) and v.strip()
                    for v in [content, topic, platform]
                ):
                    self._send_json(400, {
                        "status": "error",
                        "message": "Content, Content Topic and Platform are required."
                    })
                    return

                result = review_content(
                    content.strip(),
                    topic.strip(),
                    platform.strip()
                )

                self._send_json(200, {
                    "status": "success",
                    "agent": "Quality Reviewer Agent",
                    "review": result
                })
                return

            # 5. SAVE APPROVED CONTENT TO SQLITE
            if self.path == "/save":

                topic = data.get("Content Topic")
                platform = data.get("Platform")
                research = data.get("Research")
                strategy = data.get("Strategy")
                content = data.get("Content")
                review = data.get("Review")
                approval_status = data.get("Approval Status")

                if not all(
                    isinstance(v, str) and v.strip()
                    for v in [
                        topic, platform, research,
                        strategy, content, review,
                        approval_status
                    ]
                ):
                    self._send_json(400, {
                        "status": "error",
                        "message": "All fields are required."
                    })
                    return

                if approval_status.strip().lower() != "approve":
                    self._send_json(400, {
                        "status": "error",
                        "message": "Only approved content can be saved."
                    })
                    return

                save_content(
                    topic.strip(),
                    platform.strip(),
                    research.strip(),
                    strategy.strip(),
                    content.strip(),
                    review.strip(),
                    approval_status.strip()
                )

                self._send_json(200, {
                    "status": "success",
                    "message": "Content saved successfully.",
                    "approval_status": approval_status
                })
                return

            # 6. UNKNOWN ENDPOINT
            self._send_json(404, {
                "status": "error",
                "message": "Endpoint not found."
            })
            return

        except Exception as e:
            print("SERVER ERROR:", repr(e))

            self._send_json(500, {
                "status": "error",
                "message": "Agent execution failed. Check the Python terminal."
            })


# CREATE DATABASE TABLE
create_table()

# START SERVER
server = HTTPServer(
    ("0.0.0.0", 8010),
    CreatorFlowServer
)

print("CreatorFlow AI server running on port 8010")

server.serve_forever()
