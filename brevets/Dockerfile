FROM python:3.9-slim
#MAINTAINER Caeleb Renner
RUN apt-get update && apt-get install -y python3-pip python3-dev build-essential
WORKDIR /app
COPY . /app
RUN pip install -r requirements.txt
ENTRYPOINT ["python"]
CMD ["flask_brevets.py"]
