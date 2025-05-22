#!/bin/bash

ENV_FILE=".env"
ENV_EXAMPLE_FILE=".env.example"
ENV_TEMP_FILE=".env.temp"

sed 's/^\([^=]*\)=.*/\1=/' .env > .env.temp

if ! cmp -s $ENV_EXAMPLE_FILE $ENV_TEMP_FILE; then
    mv $ENV_TEMP_FILE $ENV_EXAMPLE_FILE
    git add $ENV_EXAMPLE_FILE
    echo ".env.example updated successfully."
else
    rm $ENV_TEMP_FILE
fi