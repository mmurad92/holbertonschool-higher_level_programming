#!/usr/bin/python3
def remove_char_at(str, n):
    new_text = str[:n] + str[n + 1:]
    return new_text
