#!/bin/bash
# Helper script to build and run the demo container locally
set -e
IMAGE_NAME=wizcode-demo:local


docker build -t $IMAGE_NAME .
# Run in detached mode, map port 5000 -> 5000, and mount a host directory for persistence
docker run --rm -p 5000:5000 --name wizcode-demo $IMAGE_NAME