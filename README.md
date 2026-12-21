# URBAN_PULSE
## Citizen Complaint Intelligence & Resolution Analytics

URBAN_PULSE is a data analytics project focused on analysing NYC 311 service requests.

### Project Objectives
- Analyse citizen complaint patterns.
- Identify high-volume complaint categories.
- Study agency and borough-wise workloads.
- Analyse complaint trends by month, weekday and hour.
- Evaluate complaint resolution time and closure rates.
- Identify resolution-time outliers.
- Explore geographical complaint patterns.

### Technologies Used
- Python
- Pandas
- MySQL-compatible TiDB Cloud
- SQL
- Streamlit
- Data Visualization

### Project Structure
- `src/` – Data extraction, cleaning and analysis scripts.
- `dashboard/` – Streamlit dashboard and analysis pages.
- `sql/` – Database schema and SQL analysis queries.
- `reports/` – Analysis outputs, reports and charts.

### Dashboard
https://urbanpulse-crujwwmdifbjp8ts82lbju.streamlit.app/

### GitHub Repository
https://github.com/miracline-hub/urban_pulse

### Dataset
The project analyses NYC 311 service request data.
The cleaned dataset contains approximately 100,000 records.
Raw and cleaned datasets are not included in this public repository.

### Database
The project uses TiDB Cloud with a MySQL-compatible database.
Database connection credentials are stored securely in Streamlit secrets.

### Installation
Clone the repository:

```bash
git clone https://github.com/miracline-hub/urban_pulse.git
cd urban_pulse
pip install -r requirements.txt
streamlit run dashboard/app.py
```

### Security
Do not upload database passwords, API keys, or secrets to GitHub.
