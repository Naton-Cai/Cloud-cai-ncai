class Model():
    def select(self):
        """
        Gets all entries from the database
        :return: Tuple containing all rows of database
        """
        pass

    def insert(self, song, genre, performer, writer, date, lyrics, rating, url):
        """
        Inserts entry into database
        :param song: String
        :param genre: String
        :param Performer: String
        :param Writer: String
        :param Date: String
        :param lyrics: String
        :param rating: String
        :param URL: String
        :return: none
        :raises: Database errors on connection and insertion
        """
        pass

    def delete(self, song):
        """
        Deletes an entry from the database
        :param song: String
        :return: None
        """