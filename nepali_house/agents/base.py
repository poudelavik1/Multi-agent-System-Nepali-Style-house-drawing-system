from ..model import Building


class Agent:
    name = "agent"

    def run(self, b: Building) -> None:
        raise NotImplementedError

    def say(self, b: Building, msg: str):
        b.log.append(f"[{self.name}] {msg}")

    def issue(self, b: Building, severity, msg, fix_hint=""):
        b.add_issue(self.name, severity, msg, fix_hint)
        self.say(b, f"{severity.upper()}: {msg}")
