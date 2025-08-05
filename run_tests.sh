#!/bin/bash

#set python path to current directory
export PYTHONPATH=$(pwd)

#run pytest with detailed output and print statements
pytest -s -v