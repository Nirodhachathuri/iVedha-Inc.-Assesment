## Assignment

##### Assumptions

- "rbcapp1" is a critical application depending on `httpd`, `rabbitmq`, and `postgresql`.
- If any of these services are down, `rbcapp1` is considered "DOWN".
- All services run on Linux machines.

------------------------------------------------------------------------------------


This project contains three main tasks:  

**Task 01:** Monitor Linux services (`httpd`, `rabbitmq`, `postgresql`) using Python, create JSON files with status info, and provide REST API endpoints to insert and retrieve data from Elasticsearch.  

**Task 02:** Manage and monitor Linux servers using Ansible, including service verification, disk usage checks, and application health monitoring.  

**Task 03:** Analyze real estate sales data (`Assignment python.csv`) using Python and generate a new CSV with properties sold for **less than the average price per square foot**.  


---------------------------------------------------------------------------------------

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run Elasticsearch
```bash
docker run -d \
  --name elasticsearch \
  -p 9200:9200 \
  -e "discovery.type=single-node" \
  -e "xpack.security.enabled=false" \
  docker.elastic.co/elasticsearch/elasticsearch:8.13.0
```

### Run the Task 01

Run the monitor.py file using 'python monitor.py' command


### Run REST API
```bash
python3 app.py
```

## API Endpoints
| Method | Endpoint | Description |
|--------|-----------|-------------|
| POST | `/add` | Insert service JSON into Elasticsearch |
| GET | `/healthcheck` | Retrieve all services and statuses |
| GET | `/healthcheck/<service_name>` | Retrieve a specific service status |

### Add Data
```bash
curl -X POST http://localhost:5000/add -H "Content-Type: application/json" \
-d '{"service_name":"httpd","service_status":"UP","host_name":"host1"}'
```

### Get All Status
```bash
curl http://localhost:5000/healthcheck
```

### Get Specific Service
```bash
curl http://localhost:5000/healthcheck/httpd
```
------------------------------------------------------------------------------------------------------------

### Run the Task 02

**Ansible**  
   Install via Homebrew:
   ```bash
   brew update
   brew install ansible
   ```

### Verify Service Installation

```bash 
ansible-playbook assignment.yml -i inventory -e "task_action=verify_install"
```

### Check Disk Usage

```bash
ansible-playbook assignment.yml -i inventory -e "task_action=check-disk"    
```

### Check Application Status

```bash 
ansible-playbook assignment.yml -i inventory -e "task_action=check-status"
```

---------------------------------------------------------------------------------------------------

### Run the Task 03

Filters 'Assignment python.csv' to include only properties sold for less than average price per square foot.

### Run Script
```bash
python3 dataProcessing.py
```
