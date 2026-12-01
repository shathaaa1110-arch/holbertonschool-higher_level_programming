#!/usr/bin/python3
"""Find states using a bound parameter to prevent SQL injection."""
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
            "SELECT * FROM states WHERE name = BINARY %s ORDER BY id ASC",
            (sys.argv[4],)
        )
        for row in cursor.fetchall():
            print(row)
    finally:
        cursor.close()
        connection.close()
