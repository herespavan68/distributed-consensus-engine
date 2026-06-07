#!/bin/bash

echo "Stopping Leader"

docker stop distributed-consensus-engine-node5-1

sleep 5

echo "Leader Crash Injected"

docker start distributed-consensus-engine-node5-1

echo "Recovery Completed"