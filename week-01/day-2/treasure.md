##Q1

cammand: wc -l /etc/os-release
answer:13

cammand:grep "PRETTY_NAME=" /etc/os-release
answer:Ubuntu 24.04.4 LT

##Q2

cammand:ls /usr/bin | head -5
answer:
NF
X11
[
aa-enabled
aa-exec

##Q3

cammand:grep "mobina" /etc/passwd
answer:mobina:x:1000:1000:,,,:/home/mobina:/bin/bash
default shell: bin/bash

##Q4

cammand: ls -a ~ | wc -l
answer:18


##Q5

cammand: wc -c /etc/hosts
answer:427
