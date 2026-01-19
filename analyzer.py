from collections import defaultdict

class ServerLogAnalyzer:
    def __init__(self):
        self.errors = []

    def parse_line(self, line, line_num):
        try:
            if "ERROR" in line or "MALFORMED" in line:
                raise ValueError("Corrupted log line")

            parts = line.split('"')
            status_code = int(parts[-1].split()[0])

            return status_code

        except Exception as e:
            self.errors.append({
                "line": line_num,
                "error": str(e)
            })
            return None

    def analyze(self, file):
        results = defaultdict(int)

        for line_num, line in enumerate(file, 1):
            try:
                line = line.decode("utf-8").strip()
                status = self.parse_line(line, line_num)

                if status:
                    results["total_requests"] += 1
                    results[f"status_{status}"] += 1

            except Exception as e:
                self.errors.append({
                    "line": line_num,
                    "error": str(e)
                })

        return dict(results), self.errors
