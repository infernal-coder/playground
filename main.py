import sys
import os
import time


def main():
    print_hello()


def print_hello():
    print("hello, world!")
    time.sleep(1)
    added_hotfix()


def added_hotfix():
    print("hotfix")


if __name__ == "__main__":
    main()
