from flask import Flask, request, jsonify
from elasticsearch import Elasticsearch
import logging

class ElasticServiceAPI:
    def __init__(self):
        self.app = Flask(__name__)
        self.es = Elasticsearch(
            "http://localhost:9200",
            verify_certs=False,  
            request_timeout=5
        )
        
        self.index = "service_status"
        self._register_routes()

    def _register_routes(self):
        self.app.add_url_rule("/add", view_func=self.add_data, methods=["POST"])
        self.app.add_url_rule("/healthcheck", view_func=self.get_all_status, methods=["GET"])
        self.app.add_url_rule("/healthcheck/<service_name>", view_func=self.get_service_status, methods=["GET"])

    def add_data(self):
        """POST /add - Accepts JSON payload and writes to Elasticsearch"""
        try:
            if not request.is_json:
                return jsonify({"error": "Invalid JSON payload"}), 400
            
            data = request.get_json()

            # Index data in Elasticsearch
            self.es.index(index=self.index, document=data)
            return jsonify({"message": "Data inserted into Elasticsearch", "data": data}), 201
            
        except Exception as e:
            # This prevents the "Remote end closed connection" error by 
            # catching the crash and returning a proper message.
            print(f"CRITICAL ERROR: {str(e)}")
            return jsonify({"error": "Elasticsearch Connection Failed", "details": str(e)}), 500

    def get_all_status(self):
        """GET /healthcheck - Return all service statuses"""
        try:
            res = self.es.search(index=self.index, query={"match_all": {}})
            services = [hit["_source"] for hit in res["hits"]["hits"]]
            return jsonify(services), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    def get_service_status(self, service_name):
        """GET /healthcheck/<service_name> - Return specific service status"""
        try:
            query = {"match": {"service_name": service_name}}
            res = self.es.search(index=self.index, query=query)
            
            if res["hits"]["hits"]:
                # Logic: Return the most recent record
                latest = res["hits"]["hits"][-1]["_source"]
                return jsonify(latest), 200
            return jsonify({"service_name": service_name, "status": "NOT FOUND"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    api = ElasticServiceAPI()
    print("🚀 Server starting on http://127.0.0.1:5050")
    api.app.run(host="0.0.0.0", port=5050, debug=True)