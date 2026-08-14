import mysql.connector
import configparser


def get_connection():

    config = configparser.ConfigParser()

    config.read("config/config.ini")

    connection = mysql.connector.connect(
        host=config["DATABASE"]["host"],
        user=config["DATABASE"]["user"],
        password=config["DATABASE"]["password"],
        database=config["DATABASE"]["database"]
    )

    return connection