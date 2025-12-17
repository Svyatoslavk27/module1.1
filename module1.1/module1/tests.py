from module1.db import Database, ValidationError


def run_tests():
    db = Database()
    db.create_table("users", {"id": "integer", "name": "string"})

    try:
        db.tables["users"].insert({"id": 1, "name": "Alice"})
        print("Insert OK")
    except ValidationError:
        print("Insert FAILED")

    db.tables["users"].sort_by("id")
    print("Sort OK")


if __name__ == "__main__":
    run_tests()
