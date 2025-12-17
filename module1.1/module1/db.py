# -*- coding: utf-8 -*-
import json
from typing import Any


class ValidationError(Exception):
    pass


class Color:
    def __init__(self, r: int, g: int, b: int):
        if not all(0 <= x <= 255 for x in (r, g, b)):
            raise ValidationError("RGB values must be in range 0–255")
        self.r, self.g, self.b = r, g, b

    def to_tuple(self):
        return self.r, self.g, self.b


class ColorInterval:
    def __init__(self, c1: Color, c2: Color):
        self.start = c1
        self.end = c2


class Table:
    def __init__(self, name: str, schema: dict):
        self.name = name
        self.schema = schema   # {field: type}
        self.rows = []

    def validate(self, row: dict):
        for field, ftype in self.schema.items():
            if field not in row:
                raise ValidationError(f"Missing field: {field}")
            value = row[field]

            if ftype == "integer" and not isinstance(value, int):
                raise ValidationError(field)
            if ftype == "real" and not isinstance(value, float):
                raise ValidationError(field)
            if ftype == "char" and (not isinstance(value, str) or len(value) != 1):
                raise ValidationError(field)
            if ftype == "string" and not isinstance(value, str):
                raise ValidationError(field)
            if ftype == "color" and not isinstance(value, Color):
                raise ValidationError(field)
            if ftype == "colorInvl" and not isinstance(value, ColorInterval):
                raise ValidationError(field)

    def insert(self, row: dict):
        self.validate(row)
        self.rows.append(row)

    def sort_by(self, field: str):
        self.rows.sort(key=lambda r: r[field])


class Database:
    def __init__(self):
        self.tables = {}

    def create_table(self, name: str, schema: dict):
        if name in self.tables:
            raise ValidationError("Table exists")
        self.tables[name] = Table(name, schema)

    def drop_table(self, name: str):
        del self.tables[name]

    def save(self, filename: str):
        data = {}
        for tname, table in self.tables.items():
            data[tname] = {
                "schema": table.schema,
                "rows": table.rows
            }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, default=str, indent=2)

    def load(self, filename: str):
        with open(filename, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self.tables.clear()
        for name, content in raw.items():
            table = Table(name, content["schema"])
            table.rows = content["rows"]
            self.tables[name] = table
