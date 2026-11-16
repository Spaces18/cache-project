#!/bin/bash

set -euo pipefail


firewall-cmd --permanent --zone=public --add-port=5000/tcp

firewall-cmd --permanent --zone=public --add-rich-rule='rule port port="6379" protocol="tcp" reject'

firewall-cmd --reload
