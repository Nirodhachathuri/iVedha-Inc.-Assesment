import json
import socket
import subprocess
import shutil
from datetime import datetime


class ServiceMonitor:
    def __init__(self, application_name, services):
        self.application_name = application_name
        self.services = services
        self.host_name = socket.gethostname()
        self.timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")

    def check_service(self, service_name):
        """Check service status using systemctl or ps as fallback."""
        try:
            if shutil.which("systemctl"):  # Linux systems
                result = subprocess.run(
                    ["systemctl", "is-active", service_name],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
                status = result.stdout.strip()
                return "UP" if status == "active" else "DOWN"

            else:  # macOS or systems without systemctl
                result = subprocess.run(
                    ["ps", "aux"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
                if service_name.lower() in result.stdout.lower():
                    return "UP"
                else:
                    return "DOWN"

        except Exception as e:
            print(f"❌ Error checking {service_name}: {e}")
            return "DOWN"

    def generate_payload(self, service_name, status, app_status):
        """Create JSON payload for a service."""
        return {
            "application_name": self.application_name,
            "application_status": app_status,
            "service_name": service_name,
            "service_status": status,
            "host_name": self.host_name,
            "@timestamp": self.timestamp
        }

    def save_to_file(self, payload):
        """Save payload to a timestamped JSON file."""
        filename = f"{payload['service_name']}-status-{self.timestamp}.json"
        with open(filename, "w") as f:
            json.dump(payload, f, indent=4)
        print(f"✅ Status file created: {filename}")

    def monitor_services(self):
        """Main monitoring process."""
        app_status = "UP"
        results = []

        for service in self.services:
            status = self.check_service(service)
            if status == "DOWN":
                app_status = "DOWN"

            payload = self.generate_payload(service, status, app_status)
            self.save_to_file(payload)
            results.append(payload)

        return results


if __name__ == "__main__":
    monitor = ServiceMonitor("rbcapp1", ["httpd", "rabbitmq-server", "postgresql"])
    monitor.monitor_services()
