🌙 Zippto Night Owl – Business Analytics Project

Project Overview

This project analyzes Zippto's midnight delivery service across four Indian cities using 16 weeks of order data. It evaluates customer demand, delivery performance, profitability and the impact of a free-delivery experiment.

Tools & Technologies

- Python
- Pandas and NumPy
- Matplotlib and Plotly
- SciPy and Statsmodels
- Scikit-learn
- Streamlit
- Jupyter Notebook
- Git and GitHub

Project Structure

Zippto_Night_Owl_Project/
├── dataset/
├── notebooks/
├── dashboard/
│   └── app.py
├── outputs/
├── reports/
├── requirements.txt
└── README.md

Key Findings

- 316,981 delivered orders remained after cleaning.
- Night orders represented 16.89% of orders since launch.
- Night contribution margin was negative at ₹22.78 per order.
- Hyderabad had the most negative city-level night contribution margin.
- Free delivery increased night-order frequency by 14.85% per assigned user.
- Free delivery reduced contribution margin per assigned user by ₹12.48.

Analysis Performed

1. Data quality audit and cleaning.
2. Business performance analysis.
3. Contribution margin analysis by city and hour.
4. A/B experiment analysis.
5. Interactive Streamlit dashboard.
6. CFO recommendation memo.
7. Additional customer behaviour and demand forecasting analysis.

Interactive Dashboard

"View Live Dashboard" (https://shahenaj07-zippto-night-owl-analysis-dashboardapp-6jdt61.streamlit.app/)

Reports

See the "reports/" folder for the CFO memo PDF and supporting report.

How to Run Locally

Install dependencies:

pip install -r requirements.txt

Run the dashboard:

streamlit run dashboard/app.py

Conclusion

The analysis indicates that night delivery generates customer demand but faces profitability challenges. Free delivery increases ordering frequency, but its impact on contribution margin suggests that a universal rollout may not be financially sustainable.

This project demonstrates practical applications of data cleaning, statistical analysis, experimentation and business intelligence.