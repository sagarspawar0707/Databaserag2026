#---BaseImage---
FROM python:3.12-slim

#---WorkingDirectory---
WORKDIR /app


#---copy requirements first----
COPY requirements.txt .

#------Run requirements----
RUN pip install --no-cache-dir -r requirements.txt


#------------------Copy Application code -------
COPY . .


#------Expose FastAPi port ----
EXPOSE  8000

#------Run the application ----
CMD ["uvicorn", "app:app", "--host","0.0.0.0", "--port", "8000"]