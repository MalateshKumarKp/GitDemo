FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install -r requirements.txt
# For headless Chrome run you would need Chrome & dependencies; omitted here for brevity.
CMD ["pytest", "-q", "--html=reports/report.html"]
