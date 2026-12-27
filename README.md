# Cyber Pojects

My hands-on cybersecurity and ethical hacking projects.
Everything here is tested only on my own machines or in legal lab environments.

## Project 1: Port Scanner

A multithreaded TCP port scanner in Python.
It takes a target and a port range, finds open ports, and grabs banners from services that respond.

## Project 2: Paket sniffer

A packet sniffer in Python using Scapy.
It captures traffic on my own machine, filters web traffic on port 80, and prints the readable data inside each packet.
It shows why unencrypted HTTP is unsafe, and why HTTPS matters.

## Project 3: Hashing and Salting Demo

A Python demo using hashlib. It hashes a password with SHA-256, cracks a weak one with a small wordlist, then adds a random salt to show how salting defeats pre-made hash lists. Run only on my own test data.

## Project 4: Slow Hashing Demo

A Python demo comparing fast SHA-256 with slow PBKDF2. It times both on the same password and salt, showing why password storage should use slow hashing, since it makes each guess costly for an attacker. Run only on my own test data.

## Project 5: SQL Injection Demo

A Python demo using sqlite3 on my own machine. It shows how gluing user input into a SQL query lets an attacker bypass a login, then fixes it with parameterized queries. Run only on my own test data.
