#!/bin/bash

CLOUD_FUNCTIONS_DIR="services/cloud-functions"

if [ ! -d "$CLOUD_FUNCTIONS_DIR" ]; then
  echo "Error: Cloud functions directory '$CLOUD_FUNCTIONS_DIR' not found."
  exit 1
fi

echo "Running tests in $CLOUD_FUNCTIONS_DIR..."
TEST_FAILED=0

for SERVICE_DIR in "$CLOUD_FUNCTIONS_DIR"/*; do
  if [ -d "$SERVICE_DIR/tests" ]; then
    SERVICE_NAME=$(basename "$SERVICE_DIR")
    echo "Running tests for $SERVICE_NAME..."

    cd "$SERVICE_DIR"
    python -m pytest tests/ -v

    if [ $? -ne 0 ]; then
      echo "Tests for $SERVICE_NAME failed."
      TEST_FAILED=1
    else
      echo "Tests for $SERVICE_NAME passed."
    fi

    cd "$(git rev-parse --show-toplevel)"
  fi
done

if [ $TEST_FAILED -ne 0 ]; then
  echo "Some tests failed. Please fix the issues before pushing."
  exit 1
else
  echo "All tests passed."
fi

exit 0
