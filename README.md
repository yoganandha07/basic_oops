# Python OOP Practice

A small project to learn Object-Oriented Programming in Python through simple Employee Management examples.

## Files

| File | Concepts |
|---|---|
| `basic_class.py` | Classes, objects, constructors, instance variables and methods |
| `basic_class_02.py` | Multiple classes, lists of objects and managing employees |
| `encapsulation.py` | Encapsulation, private attributes, getters and setters |

## Run

Make sure Python 3 is installed.

```bash
python basic_class.py
python basic_class_02.py
python encapsulation.py
```

## Docker

Build the image:

```bash
docker build -t basic-oops .
```

Run the container:

```bash
docker run --rm basic-oops
```

The current Dockerfile runs `encapsulation.py`.

## About

This repository is my hands-on OOP learning journey. I will keep adding examples as I learn new concepts, then bring them together into a larger Employee Management application.

**Language:** Python  
**Status:** Learning and practice