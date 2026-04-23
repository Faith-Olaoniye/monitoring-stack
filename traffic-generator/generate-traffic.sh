#!/bin/sh
echo "Traffic generator starting..."
sleep 10  # Wait for pay-api to be ready

while true; do
  curl -s http://pay-api:5000/ > /dev/null
  curl -s http://pay-api:5000/payment > /dev/null
  curl -s http://pay-api:5000/payment > /dev/null
  curl -s http://pay-api:5000/payment > /dev/null
  sleep 1
done
