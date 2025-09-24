# Build the image
docker build -t volume-demo .

# Run without a volume
docker run --name test1 volume-demo

# (After a few seconds, stop and remove the container)
docker stop test1 && docker rm test1

# Check data - it will be gone if you start a new container:
docker run --name test2 volume-demo  # /data is empty

# Create a volume
docker volume create mydata

# Run with the volume mounted
docker run --name test3 -v mydata:/data volume-demo

# Stop and remove container
docker stop test3 && docker rm test3

# Start a new container with same volume
docker run --name test4 -v mydata:/data volume-demo

# Inside the container, check /data/output.txt to see old entries persist
docker exec -it test4 cat /data/output.txt

4️⃣ README.md sample content
# Docker Volume Persistence Demo

This repo shows how to persist data across containers using Docker volumes.

## Steps

1. Build the image:

   ```bash
   docker build -t volume-demo .


Run without volume:

docker run --name test1 volume-demo


Stop and remove the container:

docker stop test1 && docker rm test1


Start a new container – old data is gone.

Run with a Docker volume:

docker volume create mydata
docker run --name test3 -v mydata:/data volume-demo


Stop and remove the container, then start a new one with the same volume:

docker stop test3 && docker rm test3
docker run --name test4 -v mydata:/data volume-demo


Verify persisted data:

docker exec -it test4 cat /data/output.txt