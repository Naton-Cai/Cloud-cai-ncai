"""
A simple guestbook flask app.
Data is stored in a SQLite database that looks something like the following:

+------------+------------------+------------+----------------+
| Name       | Email            | signed_on  | message        |
+============+==================+============+----------------+
| John Doe   | jdoe@example.com | 2012-05-28 | Hello world    |
+------------+------------------+------------+----------------+

This can be created with the following SQL (see bottom of this file):

    create table songlist (name text, email text, signed_on date, message);

"""
from datetime import date
from .Model import Model
import sqlite3
DB_FILE = 'entries.db'    # file for our Database

class model(Model):
    def __init__(self):
        # Make sure our database exists
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        try:
            cursor.execute("select count(rowid) from songlist")
        except sqlite3.OperationalError:
            cursor.execute("create table songlist (song, title, genre, performer, writer, date_released, lyrics, rating, url)")
        cursor.close()

    def select(self):
        """
        Gets all rows from the database
        Each row contains: song, title, genre, performer, writer, date_released, lyrics, rating, url
        :return: List of lists containing all rows of database
        """
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM songlist")
        return cursor.fetchall()

    def insert(self, song, title, genre, performer, writer, date, lyrics, rating, url):
        """
        Inserts entry into database
        :param Song: String
        :param title: String
        :param Performer: String
        :param Writer: String
        :param Date: String
        :param lyrics: String
        :param rating: String
        :param URL: String
        :return: True
        :raises: Database errors on connection and insertion
        """
        params = {'song': song, 'title': title, 'genre': genre, 'perfromer': performer, 'writer': writer, 'date': date, 'lyrics': lyrics, 'rating': rating, 'url': url}
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        cursor.execute("insert into guestbook (song, title, genre, performer, writer, date_released, lyrics, rating, url) VALUES (:song, :title, :genre, :performer, :writer, :date, :lyrics, :rating, :url)", params)

        connection.commit()
        cursor.close()
        return True 