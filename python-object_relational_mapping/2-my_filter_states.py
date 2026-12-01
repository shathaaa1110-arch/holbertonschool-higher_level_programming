#!/usr/bin/python3
"""Demonstrate direct SQL formatting for the input-filter exercise."""
import sys
import MySQLdb


if __name__ == "__main__":
    connection = MySQLdb.connect(
        host="localhost", port=3306, user=sys.argv[1],
        passwd=sys.argv[2], db=sys.argv[3], charset="utf8"
    )
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT * FROM states WHERE name = BINARY '{}' "
            "ORDER BY id ASC".format(sys.argv[4])
        )
        for row in cursor.fetchall():
            print(row)
    finally:
        cursor.close()
        connection.close()
