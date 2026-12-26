### DevOps Assignment
Name = Hariprasanth P\
PDA_4_Batch_Name = Hariprasant_231001055

## Q1

## 1.Creating sprint
<img width="1911" height="1027" alt="image" src="https://github.com/user-attachments/assets/400fe194-7cce-4d16-aa4e-aa56ced390a6" />

## 2.Starting Sprint

<img width="1917" height="1035" alt="image" src="https://github.com/user-attachments/assets/ce460218-4345-4325-bcc0-b6ae4dac885b" />

<img width="1917" height="1033" alt="image" src="https://github.com/user-attachments/assets/19a9b5a1-e16b-4926-8ab0-f0f4884160b7" />

## 3. Moving Items from Todo ->
## Inprogress
<img width="1917" height="1013" alt="image" src="https://github.com/user-attachments/assets/f7316c1a-ad71-42b1-aef6-2988b0f9761d" />

## Done
<img width="1917" height="1011" alt="image" src="https://github.com/user-attachments/assets/5fe38c96-75e0-425a-8276-00c5dd7afcad" />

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

# Q7

## 1. Write docker-compose.yml with two services, web1 and web2, both built from the Dockerfile

<img width="920" height="797" alt="image" src="https://github.com/user-attachments/assets/fd46a4b2-c0cf-49b6-abae-5da150b7d088" />

## 2. Shared named volume for /data, a custom network and GREETING from .env

GREETING=Hello from Compose

<img width="957" height="957" alt="image" src="https://github.com/user-attachments/assets/24fdb37f-aede-437c-a839-451deefdb0b7" />

## 3. Start the stack, check status and logs, call both services, then take it down

```bash
docker compose up -d --build
docker compose ps
docker compose logs --tail 20
curl http://localhost:5000
curl http://localhost:5003
docker compose down
docker volume ls
```
<img width="958" height="672" alt="image" src="https://github.com/user-attachments/assets/735d0973-6517-4437-9951-d104b97feac9" />

<img width="955" height="770" alt="image" src="https://github.com/user-attachments/assets/d078904b-6e65-4aa0-87ac-e70f9788a296" />

# Q8

## 1. Start minikube with the Docker driver

```bash
minikube start --driver=docker
```
<img width="948" height="242" alt="image" src="https://github.com/user-attachments/assets/4af9548b-d264-428d-8b50-223f43112aa6" />


## 2. Check the cluster, nodes and system pods

```bash
kubectl cluster-info
kubectl get nodes
kubectl get pods -n kube-system
```

<img width="957" height="382" alt="image" src="https://github.com/user-attachments/assets/b7abb94d-901c-4125-bc0c-79fa23e3e763" />

## 3. Create the capstone namespace and Load hello-app:v2 into minikube

```bash
kubectl create namespace capstone
kubectl config set-context --current --namespace=capstone
minikube image load hello-app:v2
minikube image ls | grep hello-app
```
<img width="956" height="450" alt="image" src="https://github.com/user-attachments/assets/ee2e5cfa-ce6b-4ef3-975b-2cabd3d00860" />

## 4. Roles of the Kubernetes components

- API server: receives all requests to the cluster.
- Scheduler: decides which node each pod runs on.
- etcd: stores all the cluster data.
- kubelet: runs on the node and makes sure the containers are running.
# Q9

## Create the two YAML files
```bash
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hello-app
  namespace: capstone
spec:
  replicas: 2                        # run two copies of the app
  selector:
    matchLabels:
      app: hello-app
  template:
    metadata:
      labels:
        app: hello-app
    spec:
      containers:
      - name: hello-app
        image: hello-app:v2
        imagePullPolicy: IfNotPresent  # use the image already in minikube
        ports:
        - containerPort: 5000
        resources:
          requests:                  # minimum the pod asks for
            cpu: "100m"
            memory: "64Mi"
          limits:                    # maximum the pod can use
            cpu: "250m"
            memory: "128Mi"
        readinessProbe:              # is the app ready for requests?
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 3
          periodSeconds: 5
        livenessProbe:               # is the app still working?
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 10
```

```bash
apiVersion: v1
kind: Service
metadata:
  name: hello-app
  namespace: capstone
spec:
  type: NodePort       # opens a port so I can reach the app
  selector:
    app: hello-app
  ports:
  - port: 5000
    targetPort: 5000
```
## 2. Deploy and open the app
```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl get pods -n capstone
minikube service hello-app -n capstone
```
<img width="953" height="526" alt="image" src="https://github.com/user-attachments/assets/22cde4af-2cad-4413-8cde-f5d86614e183" />

## opened in http://127.0.0.1:43139/

<img width="966" height="518" alt="image" src="https://github.com/user-attachments/assets/f21a957a-aec0-4f91-8890-618f8e01d369" />

## 3. Scale to four replicas and delete one pod
```bash
kubectl scale deployment hello-app --replicas=4 -n capstone
 kubectl delete pod hello-app-dc7bc9cc9-65tzv -n capstone
kubectl get pods -n capstone
```
<img width="951" height="356" alt="image" src="https://github.com/user-attachments/assets/4c7c7380-a8fe-4ae6-926f-8fc742c9a784" />


## 4. Rolling update and rollback
```bash
docker tag hello-app:v2 hello-app:v3
minikube image load hello-app:v3
kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
kubectl rollout history deployment/hello-app -n capstone
kubectl rollout undo deployment/hello-app -n capstone
```
<img width="953" height="932" alt="image" src="https://github.com/user-attachments/assets/359d8e5e-4421-42a0-a5f1-f4776055e5df" />

The update replaced pods gradually, and undo returned to v2.


#Q9

## 1. Deploy the app
```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl get pods -n capstone
```
<img width="913" height="271" alt="image" src="https://github.com/user-attachments/assets/ade8b92c-62ec-4919-9e78-e5df1f837eb4" />

## 2. Open the app in the browser
```bash
minikube service hello-app -n capstone
```
<img width="948" height="300" alt="image" src="https://github.com/user-attachments/assets/82dfc95a-80f8-4c01-befc-956ce0f77b7e" />

<img width="952" height="420" alt="image" src="https://github.com/user-attachments/assets/2eed2f83-4cfa-489b-842f-b5dee1853ce6" />

## 3. Scale to four pods
```bash
kubectl scale deployment hello-app --replicas=4 -n capstone
kubectl get pods -n capstone
kubectl delete pod hello-app-dc7bc9cc9-65tzv -n capstone
kubectl get pods -n capstone
```
<img width="947" height="315" alt="image" src="https://github.com/user-attachments/assets/307bba75-e48a-445f-b947-8a7b05a8418e" />

## 4. Update to v3
```bash
docker tag hello-app:v2 hello-app:v3
minikube image load hello-app:v3
kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl rollout undo deployment/hello-app -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl rollout history deployment/hello-app -n capstone
```
<img width="956" height="928" alt="image" src="https://github.com/user-attachments/assets/840e7cef-6fa3-4b85-ad73-ec2bca89965e" />

# Q10

## 1. Create a PersistentVolumeClaim of 1 Gi

```bash
kubectl apply -f kubernetes/pvc.yaml
kubectl get pv,pvc -n capstone
```
<img width="932" height="193" alt="image" src="https://github.com/user-attachments/assets/b1cba5e4-a9fd-46ac-96c1-7774e81e64ec" />

## 2. Scale the Deployment to one replica and mount the claim at /data

```bash
kubectl apply -f kubernetes/configmap.yaml
kubectl apply -f kubernetes/deployment.yaml
kubectl rollout status deployment/hello-app -n capstone
```
<img width="960" height="55" alt="image" src="https://github.com/user-attachments/assets/d51065f2-419c-454e-88bd-257747089dd3" />

## 3. Call the app, delete the pod and show that the count survives

Terminal 1 

```bash
minikube service hello-app -n capstone --url
```
<img width="942" height="185" alt="image" src="https://github.com/user-attachments/assets/89781f90-c3de-4196-b82d-dd582ee5f648" />


Terminal 2 

```bash
curl http://127.0.0.1:PORT
kubectl delete pod -l app=hello-app -n capstone
kubectl rollout status deployment/hello-app -n capstone
curl http://127.0.0.1:PORT
```

<img width="941" height="448" alt="image" src="https://github.com/user-attachments/assets/0f62941c-61c8-42ec-b1b9-14048effd188" />


## 4. Create a ConfigMap holding a text file and mount it read-only at /config

```bash
kubectl exec deploy/hello-app -n capstone -- cat /config/info.txt
```
<img width="957" height="85" alt="image" src="https://github.com/user-attachments/assets/b7be0d5c-a071-4de7-bb0d-a4233d9ef075" />

## 5. Explain the difference between emptyDir and a PersistentVolumeClaim

- emptyDir is temporary storage that is deleted when the pod is deleted.
- A PersistentVolumeClaim is stored separately from the pod, so a new pod can use the same data.

# Q11

## 1. Create an inventory file targeting localhost with a local connection
```bash
[local]
localhost ansible_connection=local
```

## 2. Write deploy.yml to create a directory, copy the files, build the image and run the container

```bash
- name: Deploy hello app with Docker
  hosts: local
  vars:
    app_dir: "{{ ansible_env.HOME }}/hello-app-deploy"
    image_name: hello-app
    image_tag: v2
    app_port: 5002

  tasks:
    - name: Create the application directory
      file:
        path: "{{ app_dir }}"
        state: directory
        mode: "0755"

    - name: Copy the app files
      copy:
        src: "{{ item }}"
        dest: "{{ app_dir }}/"
        mode: "0644"
      loop:
        - "{{ playbook_dir }}/../app/app.py"
        - "{{ playbook_dir }}/../app/requirements.txt"
        - "{{ playbook_dir }}/../app/.dockerignore"
        - "{{ playbook_dir }}/../docker/Dockerfile"

    - name: Build the image
      community.docker.docker_image:
        name: "{{ image_name }}"
        tag: "{{ image_tag }}"
        source: build
        build:
          path: "{{ app_dir }}"

    - name: Run the container
      community.docker.docker_container:
        name: hello-app-ansible
        image: "{{ image_name }}:{{ image_tag }}"
        state: started
        published_ports:
          - "{{ app_port }}:5000"

    - name: Check that the app returns status 200
      uri:
        url: "http://localhost:{{ app_port }}/"
        status_code: 200
      register: result
      until: result.status == 200
      retries: 10
      delay: 3
```



## 3. Run the playbook twice

```bash
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
curl http://localhost:5002
```
<img width="948" height="926" alt="image" src="https://github.com/user-attachments/assets/c58be834-a3df-4b9b-a5d8-b1e4547745b4" />

##2nd time
<img width="961" height="962" alt="image" src="https://github.com/user-attachments/assets/58e772e6-ab34-4215-be61-5f5237732f32" />

## Q12

## 1.Installed python3-vnv
```bash
sudo apt update
sudo apt install python3-venv psmisc -y
```
<img width="948" height="507" alt="image" src="https://github.com/user-attachments/assets/e8ac05cd-9ea3-44a1-878c-9952c7150d4b" />

<img width="940" height="540" alt="image" src="https://github.com/user-attachments/assets/1445d499-6b85-4f85-891c-b55c57462db4" />

## 2.Written jenkinfile
```bash
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r app/requirements.txt pytest
                '''
            }
        }
        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    cd app
                    pytest test_app.py
                '''
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                    pkill -f "flask --app app run" || true
                    . venv/bin/activate
                    cd app
                    DATA_DIR=$HOME/hello-data JENKINS_NODE_COOKIE=dontKillMe nohup flask --app app run --host 0.0.0.0 --port 5001 > app.log 2>&1 &
                '''
            }
        }
        stage('Verify') {
            steps {
                sh '''
                    sleep 5
                    curl -f http://localhost:5001
                    echo "Build number: $BUILD_NUMBER" > app/version.txt
                '''
                archiveArtifacts artifacts: 'app/app.py, app/requirements.txt, app/version.txt'
            }
        }
    }
}
```
## 3.Ran  First build 

```bash
Started by user Hariprasanth

Obtained jenkins/Jenkinsfile from git https://github.com/hariprasanth-05/DevOps-Assignment-.git
[Pipeline] Start of Pipeline
[Pipeline] node
Running on Jenkins
 in /var/lib/jenkins/workspace/hello-devops
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Declarative: Checkout SCM)
[Pipeline] checkout
Selected Git installation does not exist. Using Default
The recommended git tool is: NONE
No credentials specified
Cloning the remote Git repository
Cloning repository https://github.com/hariprasanth-05/DevOps-Assignment-.git
 > git init /var/lib/jenkins/workspace/hello-devops # timeout=10
Fetching upstream changes from https://github.com/hariprasanth-05/DevOps-Assignment-.git
 > git --version # timeout=10
 > git --version # 'git version 2.53.0'
 > git fetch --tags --force --progress -- https://github.com/hariprasanth-05/DevOps-Assignment-.git +refs/heads/*:refs/remotes/origin/* # timeout=10
 > git config remote.origin.url https://github.com/hariprasanth-05/DevOps-Assignment-.git # timeout=10
 > git config --add remote.origin.fetch +refs/heads/*:refs/remotes/origin/* # timeout=10
Avoid second fetch
 > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
Checking out Revision b15e8833741e42a838d4d2fd52743d697906d61e (refs/remotes/origin/main)
 > git config core.sparsecheckout # timeout=10
 > git checkout -f b15e8833741e42a838d4d2fd52743d697906d61e # timeout=10
Commit message: "Merge branch 'main' of https://github.com/hariprasanth-05/DevOps-Assignment-"
First time build. Skipping changelog.
[Pipeline] }
[Pipeline] // stage
[Pipeline] withEnv
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Checkout)
[Pipeline] checkout
Selected Git installation does not exist. Using Default
The recommended git tool is: NONE
No credentials specified
 > git rev-parse --resolve-git-dir /var/lib/jenkins/workspace/hello-devops/.git # timeout=10
Fetching changes from the remote Git repository
 > git config remote.origin.url https://github.com/hariprasanth-05/DevOps-Assignment-.git # timeout=10
Fetching upstream changes from https://github.com/hariprasanth-05/DevOps-Assignment-.git
 > git --version # timeout=10
 > git --version # 'git version 2.53.0'
 > git fetch --tags --force --progress -- https://github.com/hariprasanth-05/DevOps-Assignment-.git +refs/heads/*:refs/remotes/origin/* # timeout=10
 > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
Checking out Revision b15e8833741e42a838d4d2fd52743d697906d61e (refs/remotes/origin/main)
 > git config core.sparsecheckout # timeout=10
 > git checkout -f b15e8833741e42a838d4d2fd52743d697906d61e # timeout=10
Commit message: "Merge branch 'main' of https://github.com/hariprasanth-05/DevOps-Assignment-"
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Setup)
[Pipeline] sh
+ python3 -m venv venv
+ . venv/bin/activate
+ deactivate nondestructive
+ [ -n  ]
+ [ -n  ]
+ hash -r
+ [ -n  ]
+ unset VIRTUAL_ENV
+ unset VIRTUAL_ENV_PROMPT
+ [ ! nondestructive = nondestructive ]
+ uname
+ export VIRTUAL_ENV=/var/lib/jenkins/workspace/hello-devops/venv
+ _OLD_VIRTUAL_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ PATH=/var/lib/jenkins/workspace/hello-devops/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ export PATH
+ VIRTUAL_ENV_PROMPT=venv
+ export VIRTUAL_ENV_PROMPT
+ [ -n  ]
+ [ -z  ]
+ _OLD_VIRTUAL_PS1=$ 
+ PS1=(venv) $ 
+ export PS1
+ hash -r
+ pip install -r app/requirements.txt pytest
Collecting pytest
  Downloading pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
Collecting flask (from -r app/requirements.txt (line 1))
  Downloading flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
Collecting iniconfig>=2 (from pytest)
  Downloading iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
Collecting packaging>=24 (from pytest)
  Downloading packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
Collecting pluggy<2,>=1.6 (from pytest)
  Downloading pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)
Collecting pygments>=2.15 (from pytest)
  Downloading pygments-2.21.1-py3-none-any.whl.metadata (2.5 kB)
Collecting blinker>=1.9.0 (from flask->-r app/requirements.txt (line 1))
  Downloading blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
Collecting click>=8.1.3 (from flask->-r app/requirements.txt (line 1))
  Downloading click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
Collecting itsdangerous>=2.2.0 (from flask->-r app/requirements.txt (line 1))
  Downloading itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
Collecting jinja2>=3.1.2 (from flask->-r app/requirements.txt (line 1))
  Downloading jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
Collecting markupsafe>=2.1.1 (from flask->-r app/requirements.txt (line 1))
  Downloading markupsafe-3.0.4-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
Collecting werkzeug>=3.1.0 (from flask->-r app/requirements.txt (line 1))
  Downloading werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
Downloading pytest-9.2.0-py3-none-any.whl (411 kB)
Downloading pluggy-1.7.0-py3-none-any.whl (27 kB)
Downloading flask-3.1.3-py3-none-any.whl (103 kB)
Downloading blinker-1.9.0-py3-none-any.whl (8.5 kB)
Downloading click-8.5.1-py3-none-any.whl (126 kB)
Downloading iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
Downloading itsdangerous-2.2.0-py3-none-any.whl (16 kB)
Downloading jinja2-3.1.6-py3-none-any.whl (134 kB)
Downloading markupsafe-3.0.4-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
Downloading packaging-26.4-py3-none-any.whl (140 kB)
Downloading pygments-2.21.1-py3-none-any.whl (1.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.3/1.3 MB 6.0 MB/s eta 0:00:00
Downloading werkzeug-3.1.9-py3-none-any.whl (228 kB)
Installing collected packages: pygments, pluggy, packaging, markupsafe, itsdangerous, iniconfig, click, blinker, werkzeug, pytest, jinja2, flask

Successfully installed blinker-1.9.0 click-8.5.1 flask-3.1.3 iniconfig-2.3.1 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 packaging-26.4 pluggy-1.7.0 pygments-2.21.1 pytest-9.2.0 werkzeug-3.1.9
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Test)
[Pipeline] sh
+ . venv/bin/activate
+ deactivate nondestructive
+ [ -n  ]
+ [ -n  ]
+ hash -r
+ [ -n  ]
+ unset VIRTUAL_ENV
+ unset VIRTUAL_ENV_PROMPT
+ [ ! nondestructive = nondestructive ]
+ uname
+ export VIRTUAL_ENV=/var/lib/jenkins/workspace/hello-devops/venv
+ _OLD_VIRTUAL_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ PATH=/var/lib/jenkins/workspace/hello-devops/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ export PATH
+ VIRTUAL_ENV_PROMPT=venv
+ export VIRTUAL_ENV_PROMPT
+ [ -n  ]
+ [ -z  ]
+ _OLD_VIRTUAL_PS1=$ 
+ PS1=(venv) $ 
+ export PS1
+ hash -r
+ cd app
+ pytest test_app.py
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: /var/lib/jenkins/workspace/hello-devops/app
collected 1 item

test_app.py .                                                            [100%]

============================== 1 passed in 0.06s ===============================
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Deploy)
[Pipeline] sh
+ pkill -f flask --app app run
+ true
+ . venv/bin/activate
+ deactivate nondestructive
+ [ -n  ]
+ [ -n  ]
+ hash -r
+ [ -n  ]
+ unset VIRTUAL_ENV
+ unset VIRTUAL_ENV_PROMPT
+ [ ! nondestructive = nondestructive ]
+ uname
+ export VIRTUAL_ENV=/var/lib/jenkins/workspace/hello-devops/venv
+ _OLD_VIRTUAL_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ PATH=/var/lib/jenkins/workspace/hello-devops/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ export PATH
+ VIRTUAL_ENV_PROMPT=venv
+ export VIRTUAL_ENV_PROMPT
+ [ -n  ]
+ [ -z  ]
+ _OLD_VIRTUAL_PS1=$ 
+ PS1=(venv) $ 
+ export PS1
+ hash -r
+ cd app
+ DATA_DIR=/var/lib/jenkins/hello-data JENKINS_NODE_COOKIE=dontKillMe nohup flask --app app run --host 0.0.0.0 --port 5001
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Verify)
[Pipeline] sh
+ sleep 5
+ curl -f http://localhost:5001
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

  0      0   0      0   0      0      0      0                              0
100     32 100     32   0      0   9235      0                              0
100     32 100     32   0      0   9145      0                              0
100     32 100     32   0      0   9083      0                              0
Hello from Python V2! Visits: 1
+ echo Build number: 1
[Pipeline] archiveArtifacts
Archiving artifacts
[Pipeline] }
[Pipeline] // stage
[Pipeline] }
[Pipeline] // withEnv
[Pipeline] }
[Pipeline] // node
[Pipeline] End of Pipeline
Finished: SUCCESS
```
<img width="1917" height="1041" alt="image" src="https://github.com/user-attachments/assets/b1f873e0-e615-4759-b9c1-d081849ff5ab" />

<img width="1916" height="1038" alt="image" src="https://github.com/user-attachments/assets/847ed28f-728b-4ad4-9f0c-9e6b1900ee7f" />

<img width="1917" height="1032" alt="image" src="https://github.com/user-attachments/assets/dc2f7d79-3109-4455-9984-e5f423d6e01b" />

<img width="1917" height="1037" alt="image" src="https://github.com/user-attachments/assets/4d6568d7-573d-498b-a045-682abfd7b3c7" />

## 4.Ran Second Build
```bash
Started by user Hariprasanth

Obtained jenkins/Jenkinsfile from git https://github.com/hariprasanth-05/DevOps-Assignment-.git
[Pipeline] Start of Pipeline
[Pipeline] node
Running on Jenkins
 in /var/lib/jenkins/workspace/hello-devops
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Declarative: Checkout SCM)
[Pipeline] checkout
Selected Git installation does not exist. Using Default
The recommended git tool is: NONE
No credentials specified
 > git rev-parse --resolve-git-dir /var/lib/jenkins/workspace/hello-devops/.git # timeout=10
Fetching changes from the remote Git repository
 > git config remote.origin.url https://github.com/hariprasanth-05/DevOps-Assignment-.git # timeout=10
Fetching upstream changes from https://github.com/hariprasanth-05/DevOps-Assignment-.git
 > git --version # timeout=10
 > git --version # 'git version 2.53.0'
 > git fetch --tags --force --progress -- https://github.com/hariprasanth-05/DevOps-Assignment-.git +refs/heads/*:refs/remotes/origin/* # timeout=10
 > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
Checking out Revision 8272092a8a9c957b48d47c462bd2678fa165f560 (refs/remotes/origin/main)
 > git config core.sparsecheckout # timeout=10
 > git checkout -f 8272092a8a9c957b48d47c462bd2678fa165f560 # timeout=10
Commit message: "q12 commit"
 > git rev-list --no-walk b15e8833741e42a838d4d2fd52743d697906d61e # timeout=10
[Pipeline] }
[Pipeline] // stage
[Pipeline] withEnv
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Checkout)
[Pipeline] checkout
Selected Git installation does not exist. Using Default
The recommended git tool is: NONE
No credentials specified
 > git rev-parse --resolve-git-dir /var/lib/jenkins/workspace/hello-devops/.git # timeout=10
Fetching changes from the remote Git repository
 > git config remote.origin.url https://github.com/hariprasanth-05/DevOps-Assignment-.git # timeout=10
Fetching upstream changes from https://github.com/hariprasanth-05/DevOps-Assignment-.git
 > git --version # timeout=10
 > git --version # 'git version 2.53.0'
 > git fetch --tags --force --progress -- https://github.com/hariprasanth-05/DevOps-Assignment-.git +refs/heads/*:refs/remotes/origin/* # timeout=10
 > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
Checking out Revision 8272092a8a9c957b48d47c462bd2678fa165f560 (refs/remotes/origin/main)
 > git config core.sparsecheckout # timeout=10
 > git checkout -f 8272092a8a9c957b48d47c462bd2678fa165f560 # timeout=10
Commit message: "q12 commit"
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Setup)
[Pipeline] sh
+ python3 -m venv venv
+ . venv/bin/activate
+ deactivate nondestructive
+ [ -n  ]
+ [ -n  ]
+ hash -r
+ [ -n  ]
+ unset VIRTUAL_ENV
+ unset VIRTUAL_ENV_PROMPT
+ [ ! nondestructive = nondestructive ]
+ uname
+ export VIRTUAL_ENV=/var/lib/jenkins/workspace/hello-devops/venv
+ _OLD_VIRTUAL_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ PATH=/var/lib/jenkins/workspace/hello-devops/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ export PATH
+ VIRTUAL_ENV_PROMPT=venv
+ export VIRTUAL_ENV_PROMPT
+ [ -n  ]
+ [ -z  ]
+ _OLD_VIRTUAL_PS1=$ 
+ PS1=(venv) $ 
+ export PS1
+ hash -r
+ pip install -r app/requirements.txt pytest
Requirement already satisfied: pytest in ./venv/lib/python3.14/site-packages (9.2.0)
Requirement already satisfied: flask in ./venv/lib/python3.14/site-packages (from -r app/requirements.txt (line 1)) (3.1.3)
Requirement already satisfied: iniconfig>=2 in ./venv/lib/python3.14/site-packages (from pytest) (2.3.1)
Requirement already satisfied: packaging>=24 in ./venv/lib/python3.14/site-packages (from pytest) (26.4)
Requirement already satisfied: pluggy<2,>=1.6 in ./venv/lib/python3.14/site-packages (from pytest) (1.7.0)
Requirement already satisfied: pygments>=2.15 in ./venv/lib/python3.14/site-packages (from pytest) (2.21.1)
Requirement already satisfied: blinker>=1.9.0 in ./venv/lib/python3.14/site-packages (from flask->-r app/requirements.txt (line 1)) (1.9.0)
Requirement already satisfied: click>=8.1.3 in ./venv/lib/python3.14/site-packages (from flask->-r app/requirements.txt (line 1)) (8.5.1)
Requirement already satisfied: itsdangerous>=2.2.0 in ./venv/lib/python3.14/site-packages (from flask->-r app/requirements.txt (line 1)) (2.2.0)
Requirement already satisfied: jinja2>=3.1.2 in ./venv/lib/python3.14/site-packages (from flask->-r app/requirements.txt (line 1)) (3.1.6)
Requirement already satisfied: markupsafe>=2.1.1 in ./venv/lib/python3.14/site-packages (from flask->-r app/requirements.txt (line 1)) (3.0.4)
Requirement already satisfied: werkzeug>=3.1.0 in ./venv/lib/python3.14/site-packages (from flask->-r app/requirements.txt (line 1)) (3.1.9)
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Test)
[Pipeline] sh
+ . venv/bin/activate
+ deactivate nondestructive
+ [ -n  ]
+ [ -n  ]
+ hash -r
+ [ -n  ]
+ unset VIRTUAL_ENV
+ unset VIRTUAL_ENV_PROMPT
+ [ ! nondestructive = nondestructive ]
+ uname
+ export VIRTUAL_ENV=/var/lib/jenkins/workspace/hello-devops/venv
+ _OLD_VIRTUAL_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ PATH=/var/lib/jenkins/workspace/hello-devops/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ export PATH
+ VIRTUAL_ENV_PROMPT=venv
+ export VIRTUAL_ENV_PROMPT
+ [ -n  ]
+ [ -z  ]
+ _OLD_VIRTUAL_PS1=$ 
+ PS1=(venv) $ 
+ export PS1
+ hash -r
+ cd app
+ pytest test_app.py
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: /var/lib/jenkins/workspace/hello-devops/app
collected 1 item

test_app.py .                                                            [100%]

============================== 1 passed in 0.08s ===============================
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Deploy)
[Pipeline] sh
+ pkill -f flask --app app run
+ . venv/bin/activate
+ deactivate nondestructive
+ [ -n  ]
+ [ -n  ]
+ hash -r
+ [ -n  ]
+ unset VIRTUAL_ENV
+ unset VIRTUAL_ENV_PROMPT
+ [ ! nondestructive = nondestructive ]
+ uname
+ export VIRTUAL_ENV=/var/lib/jenkins/workspace/hello-devops/venv
+ _OLD_VIRTUAL_PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ PATH=/var/lib/jenkins/workspace/hello-devops/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
+ export PATH
+ VIRTUAL_ENV_PROMPT=venv
+ export VIRTUAL_ENV_PROMPT
+ [ -n  ]
+ [ -z  ]
+ _OLD_VIRTUAL_PS1=$ 
+ PS1=(venv) $ 
+ export PS1
+ hash -r
+ cd app
+ DATA_DIR=/var/lib/jenkins/hello-data JENKINS_NODE_COOKIE=dontKillMe nohup flask --app app run --host 0.0.0.0 --port 5001
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Verify)
[Pipeline] sh
+ sleep 5
+ curl -f http://localhost:5001
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed

  0      0   0      0   0      0      0      0                              0
100     30 100     30   0      0  13309      0                              0
100     30 100     30   0      0  13140      0                              0
100     30 100     30   0      0  12958      0                              0
Hello from Jenkins! Visits: 3
+ echo Build number: 2
[Pipeline] archiveArtifacts
Archiving artifacts
[Pipeline] }
[Pipeline] // stage
[Pipeline] }
[Pipeline] // withEnv
[Pipeline] }
[Pipeline] // node
[Pipeline] End of Pipeline
Finished: SUCCESS

```
## changes
<img width="1916" height="1035" alt="image" src="https://github.com/user-attachments/assets/59f7631b-5b42-4895-b2bd-318012623a0a" />

<img width="1915" height="1041" alt="image" src="https://github.com/user-attachments/assets/bd85a838-4969-4c49-adab-e6e64b60b827" />
<img width="1917" height="1037" alt="image" src="https://github.com/user-attachments/assets/53518397-09f4-435e-90df-7e6a7da0ddfa" />
<img width="1917" height="1042" alt="image" src="https://github.com/user-attachments/assets/bd26e42f-6064-48fc-9c8b-2e6d7998510f" />


