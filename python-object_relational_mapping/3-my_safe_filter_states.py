#!/usr/bin/python3
"""List matching states safely using a parameterized SQL query."""
import sys

import MySQLdb


if __name__ == "__main__":
    connection = MySQLdb.connect(
        host="localhost", port=3306, user=sys.argv[1],
        passwd=sys.argv[2], db=sys.argv[3], charset="utf8"
    )
    cursor = connection.cursor()
    cursor.execute(
        "SELECT id, name FROM states WHERE BINARY name = %s "
        "ORDER BY id ASC", (sys.argv[4],)
    )
    for row in cursor.fetchall():
        print(row)
    cursor.close()
    connection.close()
