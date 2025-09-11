#!/bin/bash

PORT=8501

# get killing

process_on_port=$(sudo ss -tulpn | grep -m 1 :$PORT | awk -F'=' '{print $2}' | awk -F',' '{print $1}' | tr -d [:space:])
if [ ! -z $process_on_port ]; then
    echo "get killing $process_on_port"
    sudo kill $process_on_port
else
    echo "no killing"
fi
