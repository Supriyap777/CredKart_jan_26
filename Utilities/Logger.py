import logging

class log_generator_class:
    @staticmethod #static method is a method which we can call without creating object
    def log_gen_method(): #this is method and it will return logger

        log_file = logging.FileHandler(".\\Logs\\CredKart.log") #log file
        log_format = logging.Formatter('%(asctime)s - %(levelname)s - %(funcName)s -%(lineno)d - %(message)s')
        # above is log format(from python document) here dash is separator we can take colon also
        log_file.setFormatter(log_format)# log file = log format (applying the format to log file)
        logger = logging.getLogger()# getLogger object
        logger.addHandler(log_file) #add new log every time in same log file
        logger.setLevel(logging.INFO) # Here set level
        return logger



"""
log levels:
1. debug
2. info
3. warning 
4. error
5. error

"""