#Q2\
1.To show docker version and system information
docker version
docker info
2.To run nginx container on host port 8081
docker run -d --name web-test -p 8081:80 nginx
3.To list running containers, viewing longs and IP address
docker logs web-test
docker exec -it web-test bash
docker inspect web-test | grep IPAddress
4.To stop, start, restart, remove container
docker stop web-test
docker start web-test
docker restart web-test
docker rm web-test
docker ps -a -> to list all containers running and stopped containers
Image: a read-only template that contains the app and its files.
Container: a running or stopped copy created from an image.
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

**Image:** a read-only template that contains the app and its files.
**Container:** a running or stopped copy created from an image.
<img width="941" height="545" alt="image" src="https://github.com/user-attachments/assets/b6c30a1f-4f71-41d7-8f88-285b072add83" />
<img width="958" height="102" alt="image" src="https://github.com/user-attachments/assets/e47c56cc-f09f-49bb-b446-e074e20743c5" />
<img width="955" height="505" alt="image" src="https://github.com/user-attachments/assets/595efce4-db1b-4d73-aea2-dea5738b7a6a" />

