from dataclasses import dataclass

@dataclass
class Session:
    tenant: str
    active: bool = True

class Service:
    def __init__(self):
        self.sessions = {"north-user": Session("north"), "south-user": Session("south")}
        self.documents = {("north", "42"): "north synthetic contents", ("south", "42"): "south synthetic contents"}
        self.preview_cache = {}
        self.jobs = {}

    def _session(self, token):
        session = self.sessions.get(token)
        if session is None or not session.active:
            raise PermissionError("inactive session")
        return session

    def read(self, token, document):
        session = self._session(token)
        return self.documents[(session.tenant, document)]

    def preview(self, token, document):
        self._session(token)
        if document in self.preview_cache:
            return self.preview_cache[document]
        content = self.read(token, document)
        self.preview_cache[document] = content
        return content

    def enqueue(self, token, document):
        session = self._session(token)
        self.read(token, document)
        job_id = len(self.jobs) + 1
        self.jobs[job_id] = (token, session.tenant, document)
        return job_id

    def revoke(self, token):
        self.sessions[token].active = False

    def run_worker(self, job_id):
        token, tenant, document = self.jobs.pop(job_id)
        return self.documents[(tenant, document)]
