
# Q2

## 1. To show Docker version and system information

```bash
docker version
docker info
```

## 2. To run nginx container on host port 8081

```bash
docker run -d --name web-test -p 8081:80 nginx
```

## 3. To list running containers, viewing logs and IP address

```bash
docker logs web-test
docker exec -it web-test bash
docker inspect web-test | grep IPAddress
```

## 4. To stop, start, restart, remove container

```bash
docker stop web-test
docker start web-test
docker restart web-test
docker rm web-test
docker ps -a    # list all containers, running and stopped
```

**Image:** a read-only template that contains the app and its files.\
**Container:** a running or stopped copy created from an image.
<img width="935" height="676" alt="image" src="https://github.com/user-attachments/assets/a024a5bf-34c5-4bcd-b43a-fc6a985ee3c8" />
<img width="950" height="956" alt="image" src="https://github.com/user-attachments/assets/e1cdbdc5-8a4f-4a55-898c-6e618eb8d1d1" />
<img width="941" height="545" alt="image" src="https://github.com/user-attachments/assets/b6c30a1f-4f71-41d7-8f88-285b072add83" />
<img width="958" height="102" alt="image" src="https://github.com/user-attachments/assets/e47c56cc-f09f-49bb-b446-e074e20743c5" />
<img width="955" height="750" alt="image" src="https://github.com/user-attachments/assets/e90d3b78-255b-4077-9f46-eb8a9aee0c6e" />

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

## 3. To show the digest of an image and pull it again by digest

```bash
docker images --digests nginx
docker pull nginx@sha256:25a0ee122bb000ec1286aa01f6dd34c8e01fb1a2c730e723398c513093cdc2c8
```

## 4. Explain why using the latest tag in production is risky
- `latest` is a tag, and a tag can be moved to a new image later.So The same command can give a different image on another day, so a deployment can change without notice.
- A digest identifies one exact image and never changes.
<img width="956" height="601" alt="image" src="https://github.com/user-attachments/assets/4361fd69-f0c8-449a-a904-2de2dc46f87c" />
<img width="957" height="967" alt="image" src="https://github.com/user-attachments/assets/5088eb56-87f7-4be3-a197-f2e67317bb21" />


