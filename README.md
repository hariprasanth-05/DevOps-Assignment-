
# Q2

## 1. To show Docker version and system information

```bash
docker version
docker info
```
<img width="935" height="676" alt="image" src="https://github.com/user-attachments/assets/a024a5bf-34c5-4bcd-b43a-fc6a985ee3c8" />

## 2. To run nginx container on host port 8081

```bash
docker run -d --name web-test -p 8081:80 nginx
```
## Opened http://localhost:8081 in the browser./
<img width="941" height="545" alt="image" src="https://github.com/user-attachments/assets/b6c30a1f-4f71-41d7-8f88-285b072add83" />

## 3. To list running containers, viewing logs and IP address

```bash
docker logs web-test
docker exec -it web-test bash
docker inspect web-test | grep IPAddress
```
<img width="950" height="956" alt="image" src="https://github.com/user-attachments/assets/e1cdbdc5-8a4f-4a55-898c-6e618eb8d1d1" />

## 4. To stop, start, restart, remove container

```bash
docker stop web-test
docker start web-test
docker restart web-test
docker rm web-test
docker ps -a    # list all containers, running and stopped
```

<img width="958" height="102" alt="image" src="https://github.com/user-attachments/assets/e47c56cc-f09f-49bb-b446-e074e20743c5" />
<img width="955" height="750" alt="image" src="https://github.com/user-attachments/assets/e90d3b78-255b-4077-9f46-eb8a9aee0c6e" />

**Image:** a read-only template that contains the app and its files.\
**Container:** a running or stopped copy created from an image.

# Q3

## 1. To pull python:3.12-slim and nginx:alpine

```bash
docker pull python:3.12-slim
docker pull nginx:alpine
```

## 2. To pull python:3.12 and compare its size with the slim image

```bash
docker pull python:3.12
docker images
docker images python
```
<img width="956" height="601" alt="image" src="https://github.com/user-attachments/assets/4361fd69-f0c8-449a-a904-2de2dc46f87c" />

## 3. To show the digest of an image and pull it again by digest

```bash
docker images --digests nginx
docker pull nginx@sha256:25a0ee122bb000ec1286aa01f6dd34c8e01fb1a2c730e723398c513093cdc2c8
```
<img width="957" height="967" alt="image" src="https://github.com/user-attachments/assets/5088eb56-87f7-4be3-a197-f2e67317bb21" />

## 4. Explain why using the latest tag in production is risky
- `latest` is a tag, and a tag can be moved to a new image later.So The same command can give a different image on another day, so a deployment can change without notice.
- A digest identifies one exact image and never changes.



# Q4

## 1. To write a Dockerfile for the app using python:3.12-slim

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
RUN useradd --create-home appuser && mkdir -p /data && chown appuser:appuser /data
USER appuser
EXPOSE 5000
CMD ["python", "app.py"]
```

## 2. Copy and install requirements before copying the code
Dependencies are installed before `app.py` is copied.

## 3. Add a .dockerignore file

```text
.git
.gitignore
__pycache__/
*.pyc
.env
README.md
```

## 4. Build hello-app:v1, run on port 5000 and test with curl

```bash
docker build -t hello-app:v1 -f docker/Dockerfile app/
docker run -d --name hello-v1 -p 5000:5000 hello-app:v1
curl http://localhost:5000
docker rm -f hello-v1
```
<img width="932" height="1081" alt="image" src="https://github.com/user-attachments/assets/e14ee0aa-adfd-4663-9a2c-c6eb2f254883" />

## 5. Build hello-app:v2 and show which layers came from cache

```bash
docker build -t hello-app:v2 -f docker/Dockerfile app/
docker history hello-app:v2
```
<img width="945" height="363" alt="image" src="https://github.com/user-attachments/assets/91166495-afbe-48e6-88d3-27aa7bfcfbcb" />

## 6. Tag and push the image to Docker Hub

```bash
docker login
docker tag hello-app:v2 hxriprxsxnth/hello-app:v2
docker push hxriprxsxnth/hello-app:v2
```

Docker Hub link: https://hub.docker.com/r/hxriprxsxnth/hello-app


<img width="957" height="572" alt="image" src="https://github.com/user-attachments/assets/3c8a4324-e431-40af-a3a1-bb48b0dd5989" />

# Q5

## 1. Create a named volume hello-data

```bash
docker volume create hello-data
```
<img width="943" height="40" alt="image" src="https://github.com/user-attachments/assets/895d7d81-e054-4cfc-a7d6-67442b341e78" />

## 2. Run the app with the volume mounted at /data and call it five times

```bash
docker run -d --name hello-vol -p 5000:5000 -v hello-data:/data hello-app:v2
curl http://localhost:5000
curl http://localhost:5000
curl http://localhost:5000
curl http://localhost:5000
curl http://localhost:5000
docker exec hello-vol cat /data/visits.txt
```
<img width="952" height="297" alt="image" src="https://github.com/user-attachments/assets/ab91a49d-39c5-406c-84ff-9d501d559252" />

## 3. Remove the container and start a new one with the same volume

```bash
docker rm -f hello-vol
docker run -d --name hello-vol2 -p 5000:5000 -v hello-data:/data hello-app:v2
curl http://localhost:5000
docker rm -f hello-vol2
```
<img width="958" height="175" alt="image" src="https://github.com/user-attachments/assets/c1f91740-7f46-4cc8-9808-84c4a7d65610" />

## 4. Bind mount of the project folder

```bash
echo "Line from the host" > bind-test.txt
docker rm -f bind-test
docker run -d --name bind-test -v "$HOME/hello-devops:/work" python:3.12-slim sleep infinity
docker exec bind-test cat /work/bind-test.txt
echo "Edited on host" >> bind-test.txt
docker exec bind-test cat /work/bind-test.txt
docker rm -f bind-test
rm bind-test.txt
```
<img width="952" height="237" alt="image" src="https://github.com/user-attachments/assets/9f13fe7b-50d7-4d26-828f-81a18698440f" />

## 5. Show the volume details

```bash
docker volume inspect hello-data
```
<img width="956" height="266" alt="image" src="https://github.com/user-attachments/assets/69327052-c050-40fb-92a9-fa9143343b44" />

## Comparison: named volumes and bind mounts

Named volumes are created and managed by Docker, and you refer to them by name. A bind mount links a folder from your computer into the container, so changes on either side show up on the other side.


# Q6

## 1. Create a bridge network hello-net

```bash
docker network create hello-net
```

## 2. Run the app on hello-net as web1 with no published port

```bash
docker run -d --name web1 --network hello-net hello-app:v2
```

## 3. Run web2 on the same network and call http://web1:5000 with urllib

```bash
docker run -d --name web2 --network hello-net hello-app:v2
docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
```
<img width="958" height="193" alt="image" src="https://github.com/user-attachments/assets/7bf132a4-3fed-496b-b4c6-3a6c9135aa25" />


## 4. Run two containers on the default bridge and call by name

```bash
docker run -d --name solo1 hello-app:v2
docker run -d --name solo2 hello-app:v2
docker exec solo2 python -c "import urllib.request; print(urllib.request.urlopen('http://solo1:5000').read().decode())"
```
<img width="957" height="96" alt="image" src="https://github.com/user-attachments/assets/3e088f99-5d21-488e-9e77-fc1f3444f655" />

<img width="947" height="970" alt="image" src="https://github.com/user-attachments/assets/904b9e97-ce59-4c01-b43d-43a314515cff" />

Why name does not resolve?

The name doesn't resolve on the default bridge because Docker's built-in DNS only works on user-created networks like hello-net.

## 5. Inspect hello-net and identify each container's IP address

```bash
docker network inspect hello-net
```
- web2: 172.19.0.3/16
- web1: 172.19.0.2/16

<img width="942" height="1063" alt="image" src="https://github.com/user-attachments/assets/9e31596a-db50-4827-ae0e-0d276175138e" />




