import configparser

config=configparser.RawConfigParser()

config.read("C:\\demopytest_project\\configuration\\config.ini")


class readconfig():

    @staticmethod
    def geturl():
        Url = config.get('common info','Url')
        return Url

    @staticmethod
    def getusername():
        Username = config.get('common info','Username')
        return Username


    @staticmethod
    def getpassword():
        Password = config.get('common info','Password')
        return Password

    @staticmethod
    def FirstName():
        FirstName = config.get('common info','FirstName')
        return  FirstName

    @staticmethod
    def MiddleName():
        MiddleName = config.get('common info','MiddleName')
        return MiddleName


    @staticmethod
    def LastName():
      LastName = config.get('common info','LastName')
      return LastName
